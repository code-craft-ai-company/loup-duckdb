"""E21 CSV and multi-file I/O: reader, sniffer, writer, COPY, EXPORT (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

CSV = 'src/execution/operator/csv_scanner/'
CSVH = 'src/include/duckdb/execution/operator/csv_scanner/'
MF = 'src/common/multi_file/'
MFH = 'src/include/duckdb/common/multi_file/'
TCSV = 'test/sql/copy/csv/'

EPIC = {
    "key": 'E21', "title": 'E21 CSV and multi-file I/O: reader, sniffer, writer, COPY, EXPORT',
    "start": '2027-08-16', "end": '2028-03-31',
    "segments": [
        {"key": 'E21.s1', "title": 'Loup design and CSV options', "items": [
            ('E21.1', 'Loup design: scanner templates, buffer ownership and the parallel CSV scan', T, 'p1',
             'Upstream: ' + CSVH + 'base_scanner.hpp, ' + CSVH + 'csv_casting.hpp, ' + MFH + 'multi_file_function.hpp. '
             'Loup: docs/design/csv-scanner.md. '
             'Decide how BaseScanner::Process<T> (one inner loop instantiated per result type: StringValueResult, '
             'ColumnCountResult, SkipResult) and CSVCast<OP,T> become Loup generics without losing the tight loop; '
             'how shared_ptr<CSVBuffer> and pinned buffer handles map onto Loup ownership; how MultiFileFunction<OP> '
             'and the BaseFileReader/MultiFileReaderInterface virtuals become Loup interfaces shared with E22 and '
             'E23; how the global CSV state and per-file locks map onto the E09 scheduler. '
             'Depends on: E03, E09.s1, E01. '
             'Done when: the note is reviewed, a prototype of the Process loop over one 32 MiB buffer runs on the '
             'libOS lane, and E22 and E23 owners sign off on the multi-file interfaces.'),
            ('E21.2', 'CSV reader options, CSVOption and state-machine options', F, 'p1',
             'Upstream: ' + CSV + 'util/csv_reader_options.cpp, ' + CSVH + 'csv_reader_options.hpp, '
             + CSVH + 'csv_option.hpp, ' + CSVH + 'state_machine_options.hpp. '
             'Loup: source/execution/operator/csv_scanner/util/csv_reader_options.loup. '
             'Every read and write option (delim/sep up to 4 bytes, quote, escape, comment, new_line, header, '
             'skip, null_padding, nullstr lists, dateformat/timestampformat, decimal_separator, thousands, '
             'strict_mode, max_line_size, buffer_size, encoding, compression, rejects_*, types/dtypes/columns, '
             'auto_type_candidates, force_not_null, all_varchar, normalize_names, parallel); the set-by-user flag '
             'of CSVOption that the sniffer respects; ToString() for error messages and the option texts of '
             'sniff_csv. Option error messages must match the reference. '
             'Depends on: E03, E02. '
             'Tests: ' + TCSV + 'test_sniff_csv_options.test, ' + TCSV + 'test_comment_option.test, '
             + TCSV + 'test_skip_header.test, ' + TCSV + 'csv_nullstr_list.test, ' + TCSV + 'test_force_not_null.test. '
             'Done when: the named files pass unchanged and every option round-trips through '
             'ToNamedParameters and plan serialization (E05) to the same values.'),
        ]},
        {"key": 'E21.s2', "title": 'Buffers, encodings and the state machine', "items": [
            ('E21.3', 'CSV buffers, buffer manager and file handle', F, 'p1',
             'Upstream: ' + CSV + 'buffer_manager/csv_buffer.cpp, ' + CSV + 'buffer_manager/csv_buffer_manager.cpp, '
             + CSV + 'buffer_manager/csv_file_handle.cpp, ' + CSVH + 'csv_buffer.hpp, ' + CSVH + 'csv_buffer_manager.hpp, '
             + CSVH + 'csv_file_handle.hpp. '
             'Loup: source/execution/operator/csv_scanner/buffer_manager/. '
             'Fixed-size buffers read ahead from the handle; buffers of seekable files are unpinned and re-read on '
             'demand, while piped and compressed input keeps them cached; the last-buffer flag, BOM skip and the '
             'buffer_size/max_line_size relation (a value may span two buffers but not three). '
             'Depends on: E01, E02, E13. '
             'Tests: ' + TCSV + 'test_skip_bom.test, ' + TCSV + 'test_long_line.test, ' + TCSV + 'test_linesize.test, '
             + TCSV + 'maximum_line_size.test_slow, ' + TCSV + 'csv_memory_management.test_slow, ' + TCSV + 'csv_null_byte.test. '
             'Done when: the named files pass unchanged and unit tests in tests/unit/csv/ cover values that cross '
             'a buffer boundary at every byte offset.'),
            ('E21.4', 'CSV encodings: utf-8, utf-16 and latin-1 decoders and the encoding registry', F, 'p1',
             'Upstream: ' + CSV + 'encode/csv_encoder.cpp, ' + CSVH + 'encode/csv_encoder.hpp, '
             'src/function/encoding_function.cpp, src/include/duckdb/function/encoding_function.hpp. '
             'Loup: source/execution/operator/csv_scanner/encode/csv_encoder.loup, source/function/encoding_function.loup. '
             'Decoding into a staging buffer with bytes carried between reads (a UTF-16 code unit or UTF-8 '
             'sequence split across reads), the encode-function registry on DBConfig that extensions extend, and '
             "the reference's error for an unknown encoding (listing the loaded ones). "
             'Depends on: E21.3, E24. '
             'Tests: ' + TCSV + 'test_encodings.test_slow, ' + TCSV + 'test_greek_utf8.test, '
             + TCSV + 'test_non_unicode_header.test, ' + TCSV + 'test_nfc.test, ' + TCSV + 'test_nfc_suite.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.5', 'CSV state machine and the state-machine cache', F, 'p1',
             'Upstream: ' + CSV + 'state_machine/csv_state_machine.cpp, ' + CSV + 'state_machine/csv_state_machine_cache.cpp, '
             + CSVH + 'csv_state_machine.hpp, ' + CSVH + 'csv_state_machine_cache.hpp, ' + CSVH + 'csv_state.hpp. '
             'Loup: source/execution/operator/csv_scanner/state_machine/. '
             'The 256-entry transition tables per state for every (delimiter, quote, escape, comment, newline, '
             'strict_mode, multi-byte delimiter) combination, built lazily and cached per database; the 64-bit '
             'skip masks that let the scanner jump over runs of ordinary bytes (ShiftAndReplicateBits); the '
             'RFC-4180 and relaxed quoting transitions (unquoted escapes, quotes inside values). '
             'Depends on: E21.2. '
             'Tests: ' + TCSV + 'unquoted_escape/, ' + TCSV + 'multidelimiter/, ' + TCSV + 'test_quoted_newline.test, '
             + TCSV + 'test_windows_newline.test, ' + TCSV + 'test_mixed_line_endings.test, ' + TCSV + 'relaxed_quotes.test, '
             + TCSV + 'test_comment_midline.test. '
             'Done when: the named files pass unchanged and a unit test compares every cached table with tables '
             'dumped from the reference build.'),
        ]},
        {"key": 'E21.s3', "title": 'Scanners', "items": [
            ('E21.6', 'Base scanner, boundaries, column-count and skip scanners', F, 'p1',
             'Upstream: ' + CSV + 'scanner/base_scanner.cpp, ' + CSVH + 'base_scanner.hpp, '
             + CSV + 'scanner/scanner_boundary.cpp, ' + CSVH + 'scanner_boundary.hpp, '
             + CSV + 'scanner/column_count_scanner.cpp, ' + CSVH + 'column_count_scanner.hpp, '
             + CSV + 'scanner/skip_scanner.cpp, ' + CSVH + 'skip_scanner.hpp. '
             'Loup: source/execution/operator/csv_scanner/scanner/. '
             'The generic Process loop over the state machine (per E21.1), CSVIterator/CSVBoundary with '
             'bytes-per-thread splitting, the column-count result the sniffer uses (most frequent column count, '
             'comment handling, empty lines), and the skip scanner for skip=N. '
             'Depends on: E21.5, E21.3. '
             'Tests: ' + TCSV + 'test_skip.test_slow, ' + TCSV + 'test_copy_many_empty_lines.test, '
             + TCSV + 'empty_first_line.test, ' + TCSV + 'test_column_inconsistencies.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.7', 'String value scanner, part 1: value and row assembly (StringValueResult)', F, 'p1',
             'Upstream: ' + CSV + 'scanner/string_value_scanner.cpp, ' + CSVH + 'string_value_scanner.hpp. '
             'Loup: source/execution/operator/csv_scanner/scanner/string_value_result.loup. '
             'Lines 1-1050 of the file: AddValueToVector (null strings, quoted nulls, allow_quoted_nulls, '
             'force_not_null), quoted and escaped values with escape removal, multi-byte delimiters, comments, '
             'empty lines, null_padding, too-many-columns, AddRow and the per-line error collection (LineError) '
             'with the exact row and byte positions the error messages print. One upstream file of 2,016 lines, '
             'split by function between this item and E21.8. '
             'Depends on: E21.6. '
             'Tests: ' + TCSV + 'test_allow_quoted_nulls_option.test, ' + TCSV + 'empty_string_quote.test, '
             + TCSV + 'test_empty_quote.test, ' + TCSV + 'csv_null_padding.test, ' + TCSV + 'null_padding_big.test, '
             + TCSV + 'test_extra_delimiters_rfc.test, ' + TCSV + 'test_quoted_later_escaped.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.8', 'String value scanner, part 2: flush, casting and buffer crossings (StringValueScanner)', F, 'p1',
             'Upstream: ' + CSVH + 'csv_casting.hpp, ' + CSVH + 'string_value_scanner.hpp. '
             'Loup: source/execution/operator/csv_scanner/scanner/string_value_scanner.loup. '
             'Lines 1050-2016 of the scanner file whose line count E21.7 carries: Flush casting each column into its typed vector (direct casts of csv_casting.hpp '
             'for numbers, dates and timestamps with user formats, decimal_separator, thousands; the ICU-loaded '
             'case for TIMESTAMPTZ), ProcessOverBufferValue for values that span buffers, ProcessExtraRow, '
             'SetStart (finding the first valid row of a thread boundary, TryRow), FinalizeChunkProcess and the '
             'validation line handed to the validator. '
             'Depends on: E21.7, E18. '
             'Tests: ' + TCSV + 'test_decimal.test, ' + TCSV + 'test_dateformat.test, ' + TCSV + 'test_time.test, '
             + TCSV + 'test_timestamp_offset.test, ' + TCSV + 'test_csv_mixed_casts.test, ' + TCSV + 'test_big_line.test_slow, '
             + TCSV + 'test_csv_no_trailing_newline.test. '
             'Done when: the named files pass unchanged.'),
        ]},
        {"key": 'E21.s4', "title": 'Sniffer', "items": [
            ('E21.9', 'Sniffer driver and dialect detection', F, 'p1',
             'Upstream: ' + CSV + 'sniffer/csv_sniffer.cpp, ' + CSV + 'sniffer/dialect_detection.cpp, '
             + CSVH + 'sniffer/csv_sniffer.hpp, ' + CSVH + 'sniffer/sniff_result.hpp. '
             'Loup: source/execution/operator/csv_scanner/sniffer/. '
             'Newline detection, the candidate search space (delimiters , | ; tab, quote/escape pairs, comments), '
             'scoring and tie-breaking of candidates over the sample, refinement over later chunks, '
             'MinimalSniff and AdaptiveSniff for later files of a glob, and matching sniffed options against '
             'user-set ones with the reference error texts. Candidate order decides ties, so it must be kept. '
             'Depends on: E21.6, E21.2. '
             'Tests: ' + TCSV + 'auto/, ' + TCSV + 'test_sniffer_tab_delimiter.test, ' + TCSV + 'test_quote_default.test, '
             + TCSV + 'test_sniffer_hang.test, ' + TCSV + 'csv_copy_sniffer.test, ' + TCSV + 'csv_windows_mixed_separators.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.10', 'Sniffer type detection, refinement and replacement', F, 'p1',
             'Upstream: ' + CSV + 'sniffer/type_detection.cpp, ' + CSV + 'sniffer/type_refinement.cpp, '
             + CSV + 'sniffer/type_replacement.cpp. '
             'Loup: source/execution/operator/csv_scanner/sniffer/. '
             'Candidate types in specificity order (BOOLEAN, BIGINT, DOUBLE, TIME, DATE, TIMESTAMP, VARCHAR and '
             'the user auto_type_candidates), date and timestamp format detection from separators and templates, '
             'leading-zero and exponent rules, refinement over the rest of the sample, and replacing types the '
             'user fixed. Inferred types must equal the reference for every file. '
             'Depends on: E21.9, E18. '
             'Tests: ' + TCSV + 'test_date_sniffer.test, ' + TCSV + 'test_double_sniffer.test, ' + TCSV + 'test_auto_date.test, '
             + TCSV + 'csv_decimal_separator.test, ' + TCSV + 'test_thousands_separator.test, ' + TCSV + 'leading_zeros_autodetect.test, '
             + TCSV + 'integer_exponent.test, ' + TCSV + 'plus_autodetect.test, ' + TCSV + 'csv_dtypes.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.11', 'Sniffer header detection, column names and set_columns', F, 'p1',
             'Upstream: ' + CSV + 'sniffer/header_detection.cpp, ' + CSV + 'sniffer/set_columns.cpp, '
             + CSVH + 'set_columns.hpp, ' + CSVH + 'header_value.hpp. '
             'Loup: source/execution/operator/csv_scanner/sniffer/. '
             'Header versus first-row decision, generated names (column0, column00 by width), whitespace trim, '
             'normalize_names with keyword categories from E05, deduplication of names (_1, _2), header with '
             'user columns, and the header sniffing error. '
             'Depends on: E21.10, E05. '
             'Tests: ' + TCSV + 'test_auto_detection_headers.test, ' + TCSV + 'test_empty_header.test, '
             + TCSV + 'test_headers_12089.test, ' + TCSV + 'column_names.test, ' + TCSV + 'csv_names.test, '
             + TCSV + 'test_header_only.test, ' + TCSV + 'test_big_header.test, ' + TCSV + 'test_csv_duplicate_columns.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.12', 'sniff_csv() table function', F, 'p1',
             'Upstream: src/function/table/sniff_csv.cpp. '
             'Loup: source/function/table/sniff_csv.loup. '
             'The columns of sniff_csv (Delimiter, Quote, Escape, NewLineDelimiter, Comment, SkipRows, HasHeader, '
             'Columns, DateFormat, TimestampFormat, UserArguments, Prompt) with the Prompt string formatted '
             'exactly as the reference builds it. '
             'Depends on: E21.11, E20. '
             'Tests: ' + TCSV + 'test_sniff_csv.test, ' + TCSV + 'test_sniff_csv_options.test. '
             'Done when: the named files pass unchanged and sniff_csv() equals the reference for every file in '
             'data/csv (209 entries, compared by a script in tools/).'),
        ]},
        {"key": 'E21.s5', "title": 'read_csv, parallel scan and errors', "items": [
            ('E21.13', 'read_csv, read_csv_auto and the CSV multi-file interface', F, 'p1',
             'Upstream: src/function/table/read_csv.cpp, src/include/duckdb/function/table/read_csv.hpp, '
             + CSV + 'table_function/csv_multi_file_info.cpp, ' + CSVH + 'csv_multi_file_info.hpp, '
             + CSV + 'table_function/csv_file_scanner.cpp, ' + CSVH + 'csv_file_scanner.hpp, '
             + CSV + 'scanner/csv_schema.cpp, ' + CSVH + 'csv_schema.hpp. '
             'Loup: source/function/table/read_csv.loup, source/execution/operator/csv_scanner/table_function/. '
             'Named parameters, the replacement scan for .csv/.tsv/.csv.gz paths, bind with schema discovery '
             'across files (first file sniffed fully, later files matched with CSVSchema.SchemasMatch), '
             'projection pushdown, cardinality and progress, serialization of the bind data, COPY FROM bind. '
             'Depends on: E21.12, E21.17, E21.18, E20. '
             'Tests: ' + TCSV + 'test_read_csv.test, ' + TCSV + 'read_csv_variable.test, ' + TCSV + 'read_csv_subquery.test, '
             + TCSV + 'test_replacement_scan_alias.test, ' + TCSV + 'test_csv_projection_pushdown.test, ' + TCSV + 'struct.test, '
             + TCSV + 'test_mismatch_schemas.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.14', 'Parallel CSV scan: global state, thread boundaries and the validator', F, 'p1',
             'Upstream: ' + CSV + 'table_function/global_csv_state.cpp, ' + CSVH + 'global_csv_state.hpp, '
             + CSV + 'util/csv_validator.cpp, ' + CSVH + 'csv_validator.hpp. '
             'Loup: source/execution/operator/csv_scanner/table_function/global_csv_state.loup. '
             'Handing out scanners per boundary across files, finishing files, and validating at the end that '
             'every thread started exactly where the previous one ended (otherwise the reference error asking '
             'for parallel=false); single-threaded fallback for quoted newlines. '
             'Depends on: E21.13, E09.s1. '
             'Tests: ' + TCSV + 'parallel/, ' + TCSV + 'test_parallel_nullpadding.test, ' + TCSV + 'test_validator.test, '
             + TCSV + 'copy_disable_parallelism.test, ' + TCSV + 'test_limit_spinlock.test_slow. '
             'Done when: the named files pass unchanged and the port of test/parallel_csv/test_parallel_csv.cpp '
             '(tests/unit/csv/parallel_csv.loup: every file of data/csv read with 1 and N threads gives the same '
             'result) passes.'),
            ('E21.15', 'CSV error handler and error messages', F, 'p1',
             'Upstream: ' + CSV + 'util/csv_error.cpp, ' + CSVH + 'csv_error.hpp. '
             'Loup: source/execution/operator/csv_scanner/util/csv_error.loup. '
             'Every CSVError kind (cast, too many/few columns, unterminated quotes, invalid unicode, line too '
             'long, sniffing, header sniffing, null padding) with the reference texts, including the original '
             'line, the parser options dump and the line number, which in parallel scans is computed from lines '
             'per boundary once earlier boundaries are done; ignore_errors. '
             'Depends on: E21.8, E02. '
             'Tests: ' + TCSV + 'csv_error_message.test, ' + TCSV + 'test_errors.test_slow, ' + TCSV + 'test_ignore_errors.test, '
             + TCSV + 'test_ignore_errors_end_of_chunk.test, ' + TCSV + 'inconsistent_cells_error.test, ' + TCSV + 'csv_line_too_long.test, '
             + TCSV + 'test_cast_error.test_slow, ' + TCSV + 'test_csv_error_message_type.test, ' + TCSV + 'test_missing_row.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.16', 'Rejects tables: store_rejects, reject_errors and reject_scans', F, 'p1',
             'Upstream: src/execution/operator/persistent/csv_rejects_table.cpp, '
             'src/include/duckdb/execution/operator/persistent/csv_rejects_table.hpp. '
             'Loup: source/execution/operator/persistent/csv_rejects_table.loup. '
             'Temporary rejects tables created on first use, user-named tables, rejects_limit, the columns and '
             'enum values of both tables, scan and file ids that increase per query. '
             'Depends on: E21.15, E06, E16. '
             'Tests: ' + TCSV + 'rejects/. '
             'Done when: the named directory passes unchanged.'),
        ]},
        {"key": 'E21.s6', "title": 'Multi-file framework, globbing and hive partitions', "items": [
            ('E21.17', 'MultiFileFunction: the generic multi-file table function and reader states', F, 'p1',
             'Upstream: ' + MF + 'multi_file_function.cpp, ' + MFH + 'multi_file_function.hpp, ' + MFH + 'multi_file_states.hpp, '
             + MFH + 'multi_file_data.hpp, ' + MF + 'base_file_reader.cpp, ' + MFH + 'base_file_reader.hpp. '
             'Loup: source/common/multi_file/. '
             'The table function shared by CSV, JSON and Parquet (bind, COPY FROM bind, init global/local, scan, '
             'statistics, progress, cardinality, partition data, virtual columns, dynamic to_string), file '
             'opening ahead of the scan under the parallel lock, waiting on a file another thread opens, and the '
             'BaseFileReader interface (per E21.1). '
             'Depends on: E21.1, E09.s1, E20. '
             'Tests: ' + TCSV + 'test_csv_projection_pushdown_glob.test, ' + TCSV + 'csv_limit_copy.test. '
             'Done when: the named files pass unchanged with CSV; E22 and E23 build on it unchanged.'),
            ('E21.18', 'Multi-file reader: bind, options, virtual columns and union_by_name', F, 'p1',
             'Upstream: ' + MF + 'multi_file_reader.cpp, ' + MFH + 'multi_file_reader.hpp, ' + MFH + 'multi_file_options.hpp, '
             + MF + 'union_by_name.cpp, ' + MFH + 'union_by_name.hpp. '
             'Loup: source/common/multi_file/multi_file_reader.loup. '
             'Options filename, file_row_number, hive_partitioning, hive_types, hive_types_autocast, '
             'union_by_name; virtual columns filename/file_index/file_row_number; union type combination '
             '(maximum logical type per column, ordered by first appearance); reader pruning; the extended '
             'error that names the file and column on a cast failure. '
             'Depends on: E21.17. '
             'Tests: ' + TCSV + 'test_union_by_name.test, ' + TCSV + 'test_union_by_name_types.test, '
             + TCSV + 'union_by_name_many_files.test_slow, ' + TCSV + 'recursive_csv_union_by_name.test, '
             + TCSV + 'test_filename_filter.test, ' + TCSV + 'csv_hive_filename_union.test, ' + TCSV + 'csv_dtypes_union_by_name.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.19', 'Multi-file column mapper: schema evolution, nested mapping and filter casts', F, 'p1',
             'Upstream: ' + MF + 'multi_file_column_mapper.cpp, ' + MFH + 'multi_file_column_mapper.hpp. '
             'Loup: source/common/multi_file/multi_file_column_mapper.loup. '
             'Mapping global columns to each file by name or field id, recursively through STRUCT, LIST and MAP '
             '(defaults for missing fields, invalid map key defaults), cast expressions for type differences, '
             'constant columns (hive values, missing columns) evaluated against filters to skip whole files, and '
             'pushing filters through casts only where the cast preserves order. '
             'Depends on: E21.18, E07, E08. '
             'Tests: ' + TCSV + 'test_glob_reorder_null.test, ' + TCSV + 'test_glob_reorder_lineitem.test, '
             + TCSV + 'test_null_padding_union.test, test/parquet/test_parquet_schema.test. '
             'Done when: the named files pass unchanged and unit tests in tests/unit/multi_file/ cover each '
             'nested mapping case.'),
            ('E21.20', 'File lists and globbing', F, 'p1',
             'Upstream: ' + MF + 'multi_file_list.cpp, ' + MFH + 'multi_file_list.hpp, '
             'src/include/duckdb/common/enums/file_glob_options.hpp. '
             'Loup: source/common/multi_file/multi_file_list.loup. '
             'Simple, lazy and glob file lists (expanded on demand, sorted as the reference sorts them), '
             'filter pushdown on file lists, directory and ** globs through the E01 file system, the home '
             'directory, empty-glob errors, and http(s)/s3 paths failing with the reference error for a missing '
             'httpfs (out of scope, D1). '
             'Depends on: E21.17, E01. '
             'Tests: ' + TCSV + 'glob/, ' + TCSV + 'auto_glob_directory.test, ' + TCSV + 'csv_glob_fallback.test, '
             + TCSV + 'recursive_read_csv.test, ' + TCSV + 'csv_home_directory.test, ' + TCSV + 'unicode_filename.test, '
             + TCSV + 'test_glob_type.test. '
             'Done when: the named files pass unchanged.'),
            ('E21.21', 'Hive partitioning: path parsing, typing, filter pushdown and partition keys', F, 'p1',
             'Upstream: src/common/hive_partitioning.cpp, src/include/duckdb/common/hive_partitioning.hpp. '
             'Loup: source/common/hive_partitioning.loup. '
             'Parsing key=value path segments (escaping, NULL as __HIVE_DEFAULT_PARTITION__), auto-detection '
             'of partitioning and of hive types, pruning file lists by filters on partition columns, and the '
             'HivePartitionedColumnData that computes partition keys for PARTITION_BY writes. '
             'Depends on: E21.20, E04. '
             'Tests: ' + TCSV + 'csv_hive.test, test/sql/copy/partitioned/hive_filter_pushdown.test, '
             'test/sql/copy/partitioned/hive_partitioned_auto_detect.test_slow, '
             'test/sql/copy/partitioned/hive_partition_case_insensitive_column.test, '
             'test/sql/copy/partitioned/hive_partition_join_pushdown.test, test/sql/copy/hive_types.test_slow. '
             'Done when: the named files pass unchanged.'),
        ]},
        {"key": 'E21.s7', "title": 'COPY, CSV writer and EXPORT', "items": [
            ('E21.22', 'COPY statement binding, copy-function framework and COPY ... (FORMAT blob)', F, 'p1',
             'Upstream: src/function/copy_function.cpp, src/include/duckdb/function/copy_function.hpp, '
             'src/function/copy_blob.cpp, src/execution/physical_plan/plan_copy_to_file.cpp, '
             'src/include/duckdb/common/enums/copy_option_mode.hpp, '
             'src/include/duckdb/common/enums/copy_overwrite_mode.hpp. Loup: '
             'source/function/copy_function.loup. COPY table/query TO and COPY table FROM, format from the '
             'option or the file extension (with the reference error for known-but-not-loaded formats), option '
             'lists and validation per function, '
             'PARTITION_BY/PER_THREAD_OUTPUT/FILE_SIZE_BYTES/USE_TMP_FILE/OVERWRITE/APPEND/RETURN_FILES/RETURN_STATS '
             'binding, choosing the batched or plain copy operator, and the blob copy format. Depends on: E07, '
             'E05, E06. Tests: test/sql/copy/csv/test_copy.test, test/sql/copy/csv/test_copy_default.test, '
             'test/sql/copy/csv/copy_expression.test, test/sql/copy/csv/csv_external_access.test, '
             'test/sql/copy/copy_blob.test, test/sql/copy/format_uuid.test. Done when: the named files pass '
             'unchanged.'),
            ('E21.23', 'CSV writer and the write_csv copy function', F, 'p1',
             'Upstream: src/common/csv_writer.cpp, src/include/duckdb/common/csv_writer.hpp, src/function/table/copy_csv.cpp. '
             'Loup: source/common/csv_writer.loup, source/function/table/copy_csv.loup. '
             'Quoting rules (RequiresQuotes against delimiter, quote, newline, null string; force_quote '
             'columns and *), escape doubling, header, prefix/suffix, new_line, dateformat/timestampformat '
             'casts before writing, per-thread buffers flushed in order, batch prepare/flush, file rotation '
             'hooks, compression by extension. Output byte-identical to the reference. '
             'Depends on: E21.22, E21.2, E18. '
             'Tests: ' + TCSV + 'test_force_quote.test, ' + TCSV + 'test_export_force_quotes.test, ' + TCSV + 'test_prefix_suffix.test, '
             + TCSV + 'write_header_default.test, ' + TCSV + 'tsv_copy.test, ' + TCSV + 'csv_roundtrip_single_null.test, '
             + TCSV + 'test_copy_null.test, ' + TCSV + 'test_export_not_null.test, ' + TCSV + 'test_csv_timestamp_tz.test. '
             'Done when: the named files pass unchanged and a COPY of every TPC-H SF0.1 table is byte-identical '
             'to the reference output.'),
            ('E21.24', 'COPY TO file: partitioned, per-thread and rotated output (PhysicalCopyToFile)', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_copy_to_file.cpp, '
             'src/include/duckdb/execution/operator/persistent/physical_copy_to_file.hpp, '
             'src/common/filename_pattern.cpp, src/include/duckdb/common/filename_pattern.hpp. '
             'Loup: source/execution/operator/persistent/physical_copy_to_file.loup, source/common/filename_pattern.loup. '
             'PARTITION_BY into hive directories (write_partition_columns, partition size limits), '
             'PER_THREAD_OUTPUT, FILE_SIZE_BYTES rotation, FILENAME_PATTERN with {i} and {uuid} (legacy '
             'serialization kept), OVERWRITE/OVERWRITE_OR_IGNORE/APPEND checks on directories, write to a '
             'tmp file and rename, RETURN_FILES and RETURN_STATS result rows. '
             'Depends on: E21.22, E21.21, E09. '
             'Tests: test/sql/copy/partitioned/hive_partitioned_write.test, test/sql/copy/partitioned/hive_partition_append.test, '
             'test/sql/copy/partitioned/hive_partition_escape.test, test/sql/copy/partitioned/hive_partitioning_overwrite.test, '
             'test/sql/copy/partitioned/skip_partition_column_writes.test, test/sql/copy/file_size_bytes.test, '
             'test/sql/copy/per_thread_output.test, test/sql/copy/return_files.test, test/sql/copy/return_stats.test, '
             'test/sql/copy/tmp_file.test, ' + TCSV + 'copy_to_overwrite.test, ' + TCSV + 'overwrite/. '
             'Done when: the named files pass unchanged.'),
            ('E21.25', 'Order-preserving batched COPY (PhysicalBatchCopyToFile)', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_batch_copy_to_file.cpp, '
             'src/include/duckdb/execution/operator/persistent/physical_batch_copy_to_file.hpp. '
             'Loup: source/execution/operator/persistent/physical_batch_copy_to_file.loup. '
             'Collecting batches by batch index, repartitioning them to the function\'s desired batch size, '
             'preparing batches in parallel tasks and flushing them in order under the memory limit, with file '
             'rotation for row_groups_per_file and FILE_SIZE_BYTES. '
             'Depends on: E21.24, E09. '
             'Tests: ' + TCSV + 'batched_write/, test/sql/copy/row_groups_per_file.test, test/sql/copy/file_size_bytes_large.test_slow. '
             'Done when: the named files pass unchanged and output row order equals the source order.'),
            ('E21.26', 'EXPORT DATABASE and IMPORT DATABASE', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_export.cpp, '
             'src/include/duckdb/execution/operator/persistent/physical_export.hpp, '
             'src/execution/physical_plan/plan_export.cpp. Loup: '
             'source/execution/operator/persistent/physical_export.loup. Tables ordered by foreign-key '
             'dependencies, sanitized file names, schema.sql in the naive catalog order (schemas, types, '
             'sequences, tables, views, macros, indexes) and load.sql with the COPY statements written exactly '
             'as the reference writes them; IMPORT DATABASE runs both through the import_database pragma of '
             'E20. Depends on: E21.22, E06, E20, E07. Tests: test/sql/export/. Done when: test/sql/export (22, '
             'with test/sql/export/parquet once E23 is in) passes unchanged and schema.sql/load.sql are '
             'byte-identical to the reference for the same database.'),
            ('E21.27', 'COPY FROM DATABASE', F, 'p2',
             'Upstream: src/execution/operator/persistent/physical_copy_database.cpp, '
             'src/include/duckdb/execution/operator/persistent/physical_copy_database.hpp, '
             'src/execution/physical_plan/plan_copy_database.cpp. Loup: '
             'source/planner/binder/statement/bind_copy_database.loup. COPY FROM DATABASE a TO b (SCHEMA) and '
             '(DATA): create the catalog entries in dependency order, then INSERT ... SELECT per table, with '
             'the errors for copying into the same or a read-only database. Depends on: E21.26, E13, E07. '
             'Tests: test/sql/copy_database/. Done when: test/sql/copy_database (11) passes unchanged.'),
            ('E21.28', 'Compressed CSV input and output (gzip, zstd)', F, 'p2',
             'Loup: source/execution/operator/csv_scanner/buffer_manager/csv_file_handle.loup. '
             'compression auto/gzip/zstd/none, detection from .gz/.zst extensions and magic bytes, '
             'multi-member gzip and BGZF, no seeking (so buffers are kept) and progress from compressed bytes; '
             'COPY TO with compression or a .gz/.zst file name. gzip goes through the compressed file system of '
             'E02; the zstd file system is registered by the Parquet extension (extension/parquet/zstd_file_system.cpp, '
             'E23), as in the reference, both over the codecs of E29. Depends on ask A3. '
             'Depends on: E02, E23, E29, E21.3. '
             'Tests: ' + TCSV + 'csv_write_gz.test_slow, ' + TCSV + 'csv_write_zstd.test_slow, ' + TCSV + 'test_copy_gzip.test, '
             + TCSV + 'test_lineitem_gz.test, ' + TCSV + 'test_bgzf_read.test, ' + TCSV + 'zstd_fs.test, ' + TCSV + 'zstd_crash.test, '
             + TCSV + 'test_compression_flag.test, ' + TCSV + 'test_big_compressed.test_slow, ' + TCSV + 'test_partition_compression.test, '
             'test/sql/copy/partitioned/hive_partition_compression.test. '
             'Done when: the named files pass unchanged and gzip/zstd output decompresses with the reference.'),
        ]},
        {"key": 'E21.s8', "title": 'Tests, sweeps and measurement', "items": [
            ('E21.29', 'Unit tests for the CSV reader and multi-file framework', T, 'p1',
             'Loup: tests/unit/csv/, tests/unit/multi_file/. '
             'Unit tests where sqllogictest cannot reach: state-machine tables against reference dumps, values '
             'split across buffers at every offset, encoder carry-over bytes, boundary SetStart on adversarial '
             'quoting, column mapper cases, filename patterns, hive path parsing; the port of '
             'test/parallel_csv/test_parallel_csv.cpp. '
             'Depends on: E00. '
             'Tests: test/parallel_csv/test_parallel_csv.cpp. '
             'Done when: `loup test --strict tests/unit/csv tests/unit/multi_file` passes in CI.'),
            ('E21.30', 'test/sql/copy/csv passes unchanged', T, 'p1',
             'Run the whole CSV directory (299 files: 195 at the top and auto, afl, code_cov, duck_fuzz, glob, '
             'multidelimiter, overwrite, parallel, pollock, rejects, unquoted_escape, batched_write) including '
             'test_imdb.test (third_party/imdb, E35) and the TPC-H CSV tests. '
             'Depends on: E21.s2, E21.s3, E21.s4, E21.s5, E21.s6, E26. '
             'Tests: ' + TCSV + ', ' + TCSV + 'afl/, ' + TCSV + 'code_cov/, ' + TCSV + 'duck_fuzz/, ' + TCSV + 'pollock/, '
             + TCSV + 'test_imdb.test, ' + TCSV + 'tpch_csv_sf01.test_slow, third_party/imdb/. '
             'Done when: every file in test/sql/copy/csv that the reference passes also passes under the Loup '
             'runner, with the scoreboard (E35) at 299 of 299.'),
            ('E21.31', 'test/sql/copy (outside csv and parquet), export and copy_database pass unchanged', T, 'p1',
             'The 17 top-level files of test/sql/copy, test/sql/copy/partitioned (16), test/sql/export (22, its '
             'parquet subdirectory once E23 is in) and test/sql/copy_database (11). test/sql/copy/parquet is '
             'swept by E23 and test/sql/copy/encryption by E13/E33. '
             'Depends on: E21.s6, E21.s7, E23. '
             'Tests: test/sql/copy/partitioned/, test/sql/copy/*.test, test/sql/copy/*.test_slow, '
             'test/sql/export/, test/sql/copy_database/. '
             'Done when: the scoreboard (E35) shows every file in these directories passing.'),
            ('E21.32', 'CSV and COPY performance against the reference', T, 'p2',
             'Run the CSV benchmarks under tools/bench (E35) on the same machine and thread count as reference '
             'DuckDB v1.5.6; profile and fix the scanner inner loop, casting and the writer until the target is '
             'met. Benchmarks: benchmark/csv/*.benchmark (read, sniffer, sniffer_quotes, projection_pushdown, '
             'null_padding, multiple_small_files, glob_reorder, ignore_errors), '
             'benchmark/tpch/csv/read_lineitem_csv.benchmark, benchmark/tpch/csv/write_lineitem_csv.benchmark, '
             'benchmark/tpch/csv/lineitem_csv_gzip.benchmark, benchmark/tpch/partition/partition_pushdown_csv.benchmark. '
             'Depends on: E21.30, E35. '
             'Done when: each named benchmark runs within 2x of the reference, and read_lineitem_csv within 1.5x.'),
            ('E21.33', 'Native leak and memory check of long CSV and COPY runs', T, 'p2',
             'Under tools/leakcheck (E35): read_csv over 1,000 files in a loop, rejects tables, COPY TO with '
             'PARTITION_BY and file rotation, and EXPORT/IMPORT DATABASE of TPC-H SF1, each for 30 minutes. '
             'Depends on: E35, E21.30. '
             'Done when: no leaks are reported and resident memory stays flat after warm-up.'),
            ('E21.34', 'If ask A8 is declined: gzip and zstd for CSV from source/lib', T, 'p3',
             'Loup: source/lib/miniz/, source/lib/zstd/. '
             'Wire the source/lib codecs written by the E29 and E14 fallbacks into the compressed file system '
             'used by the CSV handle and the CSV writer; nothing CSV-specific changes. '
             'Depends on: E29, E14. '
             'Done when: E21.28 passes on them.'),
        ]},
    ],
}
