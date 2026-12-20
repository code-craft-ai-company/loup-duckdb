"""E31 ICU replacement: time zones, TIMESTAMPTZ, collations (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

ICU = 'extension/icu/third_party/icu/'

EPIC = {
    "key": 'E31', "title": 'E31 ICU replacement: time zones, TIMESTAMPTZ, collations',
    "start": '2027-08-02', "end": '2028-03-31',
    "segments": [
        {"key": 'E31.s1', "title": 'Design, ICU data and the resource reader', "items": [
            ('E31.1', 'Design: what replaces ICU, and the behaviours that must carry over', T, 'p1',
             'Upstream: extension/icu/scripts/makedata.sh, extension/icu/scripts/inline-data.py, extension/icu/filters.json, '
             'extension/icu/include/icu-helpers.hpp. '
             'Loup: source/lib/icu/, source/extension/icu/. '
             'A design note. The ICU library (437k lines) is not ported; only the ICU classes the extension calls '
             'are written in Loup under source/lib/icu: Calendar and its subclasses, TimeZone/OlsonTimeZone, '
             'Collator with precompiled tailorings, Locale, and a resource-bundle reader. The data is not taken '
             'from IANA or CLDR sources but from the exact file DuckDB ships: makedata.sh builds ICU 66.1 code '
             'with ICU 77.1 collation data and tzdata 2026d (icu-data icunew/2026d/44, zoneinfo64 format), filtered '
             'by filters.json, inlined into stubdata.cpp. Behaviours to carry over: ICU fields are milliseconds '
             '(DuckDB adds the micros), lenient set/add with ICU\'s skipped and repeated wall-time resolution, '
             'proleptic Gregorian through ucal_setGregorianChange(U_DATE_MIN) in icu-datefunc.cpp but NOT in '
             'icu-table-range.cpp (range() over TIMESTAMPTZ before 1582-10-15 uses ICU\'s Julian switch), ISO week '
             'settings set per call in icu-datepart.cpp and icu-datesub.cpp, and the default time zone from the '
             'host (TZ, /etc/localtime; UTC on Helios unless configured). '
             'Depends on: E01, E03. '
             'Done when: the note is reviewed and each later item cites the ICU sources it ports.'),
            ('E31.2', 'ICU data file embedded (generated data tables)', T, 'p1',
             'Upstream: extension/icu/third_party/icu/stubdata/stubdata.cpp. '
             'Loup: source/lib/icu/data/icudt66l.loup, tools/gen/icu. '
             'Data tables, generated: a tools/gen script reads the byte array of stubdata.cpp (the 4,026,016-byte '
             'icudt66l.dat with 189 items: zoneinfo64.res, metaZones.res, timezoneTypes.res, windowsZones.res, '
             'supplementalData.res, keyTypeData.res, likelySubtags.res and 170 collation items including the root '
             'ucadata) and emits a Loup byte constant plus its table of contents. Updating tzdata later means '
             'rerunning makedata.sh upstream-style and this script (procedure in E31.17). '
             'Depends on: E31.1. '
             'Done when: the embedded bytes hash equal to the upstream array and the TOC lists the same 189 items.'),
            ('E31.3', 'ICU common data, resource bundles and locales', F, 'p1',
             'Upstream: ' + ICU + 'common/udata.cpp, ' + ICU + 'common/ucmndata.cpp, ' + ICU + 'common/uresdata.cpp, '
             + ICU + 'common/uresbund.cpp, ' + ICU + 'common/resource.cpp, ' + ICU + 'common/locid.cpp, '
             + ICU + 'common/uloc.cpp, ' + ICU + 'common/uloc_tag.cpp, ' + ICU + 'common/loclikely.cpp. '
             'Loup: source/lib/icu/data.loup, source/lib/icu/resource.loup, source/lib/icu/locale.loup. '
             'Item lookup in the common-data TOC, the resource bundle format (tables, arrays, UTF-16 strings, '
             'int vectors, binaries, aliases, the parent/root fallback chain), and the subset of Locale used: '
             'language_COUNTRY ids, @calendar= keywords, BCP 47 tags with -u- extensions such as '
             'und-u-ks-level1-kc-true, isBogus. '
             'Depends on: E31.2. '
             'Done when: unit tests read every resource the later items need and equal an ICU dump.'),
        ]},
        {"key": 'E31.s2', "title": 'Time zones and calendars', "items": [
            ('E31.4', 'Time zone database: OlsonTimeZone over zoneinfo64', F, 'p1',
             'Upstream: ' + ICU + 'i18n/olsontz.cpp, ' + ICU + 'i18n/timezone.cpp, ' + ICU + 'i18n/simpletz.cpp, '
             + ICU + 'i18n/basictz.cpp, ' + ICU + 'i18n/zonemeta.cpp, ' + ICU + 'i18n/tzrule.cpp, '
             + ICU + 'i18n/tztrans.cpp, ' + ICU + 'common/putil.cpp. '
             'Loup: source/lib/icu/timezone.loup, source/lib/icu/olsontz.loup. '
             'Zones and links from zoneinfo64.res (pre-32-bit, 32-bit and post-32-bit transitions, type offsets, '
             'the final SimpleTimeZone rule for future dates), createTimeZone with custom GMT+hh:mm ids and '
             'Etc/Unknown, createEnumeration in ICU order, getEquivalentID (the pg_timezone_names abbrev column '
             'picks the shortest equivalent id), getCanonicalID, getOffset(date, local, raw, dst), and host zone '
             'detection through the platform layer (E01) instead of putil.cpp. '
             'Depends on: E31.3. '
             'Tests: test/sql/timezone/test_icu_timezone.test. '
             'Done when: offsets of every zone at every hour from 1900 to 2100 equal the reference (E31.16).'),
            ('E31.5', 'Gregorian calendar engine and the extension\'s calendar bridge', F, 'p1',
             'Upstream: ' + ICU + 'i18n/calendar.cpp, ' + ICU + 'i18n/gregocal.cpp, ' + ICU + 'i18n/gregoimp.cpp, '
             + ICU + 'i18n/ucal.cpp, extension/icu/icu-datefunc.cpp, extension/icu/include/icu-datefunc.hpp, '
             'extension/icu/include/tz_calendar.hpp. '
             'Loup: source/lib/icu/calendar.loup, source/lib/icu/gregocal.loup, source/extension/icu/icu_datefunc.loup. '
             'Field computation from milliseconds with the zone offset, setTime/getTime, set/add/roll in lenient '
             'mode, first day of week and minimal days, skipped and repeated wall-time handling, the Gregorian '
             'change date; ICUDateFunc::BindData (TimeZone and Calendar settings, InitCalendar), SetTime, '
             'GetField, SubtractField and the TZCalendar wrapper. '
             'Depends on: E31.4. '
             'Tests: test/sql/timezone/icu_calendar_operations.test. '
             'Done when: field extraction for every day from year -10000 to 10000 in five zones equals the '
             'reference (E31.16).'),
            ('E31.6', 'Non-Gregorian calendars', F, 'p3',
             'Upstream: ' + ICU + 'i18n/japancal.cpp, ' + ICU + 'i18n/erarules.cpp, ' + ICU + 'i18n/buddhcal.cpp, '
             + ICU + 'i18n/taiwncal.cpp, ' + ICU + 'i18n/persncal.cpp, ' + ICU + 'i18n/islamcal.cpp, '
             + ICU + 'i18n/hebrwcal.cpp, ' + ICU + 'i18n/chnsecal.cpp, ' + ICU + 'i18n/dangical.cpp, '
             + ICU + 'i18n/astro.cpp, ' + ICU + 'i18n/indiancal.cpp, ' + ICU + 'i18n/cecal.cpp, '
             + ICU + 'i18n/coptccal.cpp, ' + ICU + 'i18n/ethpccal.cpp. '
             'Loup: source/lib/icu/calendars/. '
             'The calendars the Calendar setting accepts and icu_calendar_names() lists (japanese with eras from '
             'supplementalData, buddhist, roc, persian, the islamic variants including umalqura, hebrew, '
             'chinese and dangi on the astronomical code, indian, coptic, ethiopic, iso8601), and '
             'TZCalendar::SupportsIntervals for calendars with 13 months. '
             'Depends on: E31.5. '
             'Tests: test/sql/timezone/test_icu_calendar.test. '
             'Done when: test_icu_calendar.test passes unchanged.'),
        ]},
        {"key": 'E31.s3', "title": 'TIMESTAMPTZ functions of the icu extension', "items": [
            ('E31.7', 'Time zone conversion, casts and current time', F, 'p1',
             'Upstream: extension/icu/icu-timezone.cpp, extension/icu/include/icu-timezone.hpp, '
             'extension/icu/icu-makedate.cpp, extension/icu/include/icu-makedate.hpp, extension/icu/include/icu-casts.hpp, '
             'extension/icu/icu-current.cpp, extension/icu/include/icu-current.hpp. '
             'Loup: source/extension/icu/icu_timezone.loup, source/extension/icu/icu_makedate.loup. '
             'pg_timezone_names(), timezone()/AT TIME ZONE in both directions, current_localtimestamp and '
             'current_localtime, the TIMESTAMP and TIMESTAMPTZ casts (and their disabling setting with the '
             'reference error), TIMESTAMPTZ to DATE and TIME_TZ, make_timestamptz, get_current_time and '
             'current_date/today in the session zone. '
             'Depends on: E31.5. '
             'Tests: test/sql/timezone/test_icu_casts.test, test/sql/timezone/disable_timestamptz_casts.test, '
             'test/sql/types/timestamp/test_timestamp_to_tz_cast.test, test/sql/types/timestamp/timestamp_timezone_cast.test, '
             'test/sql/types/timestamp/utc_offset.test, test/sql/function/timetz/test_icu_cast.test, '
             'test/sql/function/timestamp/test_icu_makedate.test, test/sql/function/timestamp/current_timestamp.test, '
             'test/sql/function/timestamp/current_time.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E31.8', 'date_part, extract and the struct form over TIMESTAMPTZ', F, 'p1',
             'Upstream: extension/icu/icu-datepart.cpp, extension/icu/include/icu-datepart.hpp. '
             'Loup: source/extension/icu/icu_datepart.loup. '
             'Every part (era to microsecond, ISO week and year with Monday/4-day settings, julian, epoch, '
             'timezone, timezone_hour/minute), the multi-part struct variant with its serialized bind data, '
             'last_day, dayname and monthname. '
             'Depends on: E31.5. '
             'Tests: test/sql/function/timestamp/test_icu_datepart.test. '
             'Done when: the test passes unchanged.'),
            ('E31.9', 'date_trunc and time_bucket over TIMESTAMPTZ', F, 'p1',
             'Upstream: extension/icu/icu-datetrunc.cpp, extension/icu/include/icu-datetrunc.hpp, '
             'extension/icu/icu-timebucket.cpp, extension/icu/include/icu-timebucket.hpp. '
             'Loup: source/extension/icu/icu_datetrunc.loup, source/extension/icu/icu_timebucket.loup. '
             'Truncation in local time across DST changes; time_bucket with width in micros, days or months, '
             'origin and offset arguments, the default origins, and a time zone argument. '
             'Depends on: E31.5. '
             'Tests: test/sql/function/timestamp/test_icu_datetrunc.test, '
             'test/sql/function/timestamp/test_icu_time_bucket_timestamptz.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E31.10', 'Interval arithmetic, age and date_diff over TIMESTAMPTZ', F, 'p1',
             'Upstream: extension/icu/icu-dateadd.cpp, extension/icu/include/icu-dateadd.hpp, '
             'extension/icu/icu-datesub.cpp, extension/icu/include/icu-datesub.hpp. '
             'Loup: source/extension/icu/icu_dateadd.loup, source/extension/icu/icu_datesub.loup. '
             'TIMESTAMPTZ plus and minus INTERVAL (months and days in local calendar time, micros on the instant), '
             'timestamp subtraction and age() in calendar terms, date_diff and date_sub by part. '
             'Depends on: E31.5. '
             'Tests: test/sql/function/timestamp/test_icu_dateadd.test, test/sql/function/timestamp/test_icu_datesub.test, '
             'test/sql/function/timestamp/test_icu_age.test, test/sql/function/timestamp/test_icu_datediff.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E31.11', 'range and generate_series over TIMESTAMPTZ', F, 'p1',
             'Upstream: extension/icu/icu-list-range.cpp, extension/icu/include/icu-list-range.hpp, '
             'extension/icu/icu-table-range.cpp, extension/icu/include/icu-table-range.hpp. '
             'Loup: source/extension/icu/icu_range.loup. '
             'List and table forms, steps of months, days and micros in the session calendar, inclusive and '
             'exclusive ends, infinities and the errors; the table form keeps ICU\'s Julian switch (E31.1). '
             'Depends on: E31.10. '
             'Tests: test/sql/table_function/icu_range_timestamptz.test, test/sql/table_function/range_function_lateral.test, '
             'test/sql/table_function/range_non_foldable.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E31.12', 'strftime and strptime with time zones; VARCHAR casts', F, 'p1',
             'Upstream: extension/icu/icu-strptime.cpp, extension/icu/include/icu-strptime.hpp. '
             'Loup: source/extension/icu/icu_strptime.loup. '
             'strptime/try_strptime returning TIMESTAMPTZ when a format has %z or %Z (zone names resolved through '
             'E31.4, offsets clearing the TZ for each row), strftime of TIMESTAMPTZ in the session zone, the '
             'VARCHAR to TIMESTAMPTZ and TIME_TZ casts and TIMESTAMPTZ to VARCHAR with the +HH[:MM[:SS]] offset; '
             'on top of the core StrpTimeFormat/StrfTimeFormat (E18). '
             'Depends on: E31.7, E18. '
             'Tests: test/sql/function/timestamp/test_icu_strftime.test, test/sql/function/timestamp/test_icu_strptime.test. '
             'Done when: the listed tests pass unchanged.'),
        ]},
        {"key": 'E31.s4', "title": 'Collations and the extension', "items": [
            ('E31.13', 'Collation data: root, tailorings and settings', F, 'p2',
             'Upstream: ' + ICU + 'i18n/collationdatareader.cpp, ' + ICU + 'i18n/collationtailoring.cpp, '
             + ICU + 'i18n/collationroot.cpp, ' + ICU + 'i18n/collationdata.cpp, ' + ICU + 'i18n/collationrootelements.cpp, '
             + ICU + 'i18n/collationsettings.cpp, ' + ICU + 'i18n/ucol_res.cpp, ' + ICU + 'i18n/coll.cpp. '
             'Loup: source/lib/icu/collation/data.loup. '
             'Load the precompiled root and per-locale tailoring binaries from the embedded data (no rule '
             'builder is needed: genrb compiled the tailorings), apply settings from locale keywords (strength, '
             'case level, alternate handling), Collator::createInstance by locale with fallback, '
             'getAvailableLocales in ICU order. '
             'Depends on: E31.3. '
             'Done when: every available locale loads and its settings equal an ICU dump.'),
            ('E31.14', 'Collation elements and ICU sort keys', F, 'p2',
             'Upstream: ' + ICU + 'i18n/collationiterator.cpp, ' + ICU + 'i18n/utf16collationiterator.cpp, '
             + ICU + 'i18n/collationfcd.cpp, ' + ICU + 'i18n/collationkeys.cpp, ' + ICU + 'i18n/collation.cpp, '
             + ICU + 'i18n/rulebasedcollator.cpp, ' + ICU + 'common/normalizer2impl.cpp, ' + ICU + 'common/norm2_nfc_data.h. '
             'Loup: source/lib/icu/collation/iterator.loup, source/lib/icu/collation/sortkey.loup. '
             'Collation element iteration with contractions, expansions, implicit weights and FCD checks (the '
             'NFC data is compiled into ICU, not in the data file), and getSortKey: primary compression, '
             'secondary/tertiary/case/quaternary levels, exactly ICU\'s bytes, because icu_sort_key and every '
             'COLLATE ordering expose them. '
             'Depends on: E31.13, E30. '
             'Tests: test/sql/collate/test_icu_collate.test. '
             'Done when: sort keys of a corpus in every collation equal the reference (E31.16).'),
            ('E31.15', 'icu extension: registration, settings, collations and calendar names', F, 'p1',
             'Upstream: extension/icu/icu_extension.cpp, extension/icu/include/icu_extension.hpp. '
             'Loup: source/extension/icu/icu_extension.loup. '
             'LoadInternal: one icu_collate_<locale> collation per available locale (language or '
             'language_COUNTRY), icu_noaccent with tag und-u-ks-level1-kc-true, icu_sort_key, the hex sort key '
             'output and the serialized bind data (language, country, tag); the TimeZone and Calendar options '
             'with host defaults and their set callbacks (GetNormalizedTimeZone mapping UTC+NN to Etc/GMT-N, the '
             'case-insensitive retry and the "did you mean" candidates error); icu_calendar_names(); static '
             'registration (D7) so `require icu` is satisfied. '
             'Depends on: E31.4, E31.14, E24. '
             'Tests: test/sql/settings/settings_icu.test, test/sql/collate/icu_collation_propagation.test, '
             'test/sql/collate/test_collate_and_grouping_sets.test, test/sql/collate/test_icu_extensive.test_slow. '
             'Done when: the listed tests pass unchanged.'),
        ]},
        {"key": 'E31.s5', "title": 'Conformance, data updates, performance and leaks', "items": [
            ('E31.16', 'tests/unit/icu: exhaustive comparison with the reference', T, 'p1',
             'Loup: tests/unit/icu. '
             'Through SQL on both builds (E00 oracle): offsets and DST flags of every zone hourly 1900-2100, '
             'date parts of every day in five zones over a wide year range, icu_sort_key of a multilingual '
             'corpus in every collation, and each non-Gregorian calendar over 200 years. '
             'Depends on: E31.s3, E31.s4. '
             'Done when: zero differences.'),
            ('E31.17', 'Every `require icu` file passes unchanged; tzdata update procedure', T, 'p1',
             'Loup: tests/harness, tools/gen/icu. '
             'The 63 files that `require icu` (test/sql/function/timestamp, test/sql/timezone, '
             'test/sql/types/timestamp, test/sql/collate, test/sql/table_function, test/sql/copy/csv, '
             'test/optimizer, test/fuzzer, test/issues and others); and a written, tested procedure to move to a '
             'new tzdata release the way upstream does (makedata.sh with a new icunew directory, then E31.2). '
             'Depends on: E31.16. '
             'Tests: test/sql/timezone, test/sql/function/timestamp/test_last_modified.test, '
             'test/sql/types/timestamp/infinity_cast_coverage.test, test/sql/function/timetz/timetz_group_by.test. '
             'Done when: all 63 files pass unchanged and the update procedure has been run once on a test copy.'),
            ('E31.18', 'TIMESTAMPTZ performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'ICU extraction benchmarks against the reference, plus date_trunc and AT TIME ZONE over 100M '
             'rows; a leak check (E35) of calendar cloning per thread and per query. '
             'Depends on: E31.17, E35. '
             'Tests: benchmark/micro/date/extract_multiple_icu.benchmark, benchmark/micro/date/extract_struct_icu.benchmark. '
             'Done when: within 1.5x of the reference and zero leaked bytes.'),
        ]},
    ],
}
