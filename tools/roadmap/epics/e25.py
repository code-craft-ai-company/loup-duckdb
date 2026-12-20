"""E25 Command-line shell (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E25', "title": 'E25 Command-line shell',
    "start": '2027-11-01', "end": '2028-04-28',
    "segments": [
        {"key": 'E25.s1', "title": 'Loup design, input loop and startup', "items": [
            ('E25.1', 'Design: ShellState, terminal and process access on the platform layer', T, 'p1',
             'Upstream: tools/shell/include/shell_state.hpp, tools/shell/shell_windows.cpp. '
             'Loup: source/shell/shell_state.loup. '
             'A design note: ShellState is one large mutable object reached from callbacks (linenoise completion, the '
             'progress bar, the SIGINT handler through ShellState::Get). Decide its Loup ownership, and map every OS '
             'use onto source/platform (E01): stdin/stdout/stderr and isatty, binary versus text mode, SIGINT (first '
             'Ctrl-C interrupts the running query through ClientContext::Interrupt, a second one exits), popen for '
             '`.output |cmd`, `.once -e`, the pager and `.shell`/`.system`, $EDITOR for `.edit`, HOME for '
             '~/.duckdbrc and ~/.duckdb_history, getenv for the getenv() SQL function. The Windows code page '
             'conversion in tools/shell/shell_windows.cpp is dropped (no Windows target). '
             'Depends on: E01, E24. '
             'Done when: the note is reviewed and every platform call it needs is listed in the E01 interface and '
             'the E34 Helios capability matrix.'),
            ('E25.2', 'Input loop, statement completeness and execution', F, 'p1',
             'Upstream: tools/shell/shell.cpp. '
             'Loup: source/shell/shell.loup. '
             'The core of tools/shell/shell.cpp: local_getline and OneInputLine, SQLIsComplete (semicolons inside '
             'quotes, dollar-quoted strings and comments do not end a statement), ProcessInput and RunOneSqlLine, '
             'ExecuteSQL and ExecuteStatement (how PRAGMA, SHOW, CALL, EXPLAIN and EXECUTE results are displayed), '
             'bail-on-error per input mode, echo, `.changes`, the timer, interrupt handling and PrintDatabaseError '
             '(error text and the caret line must match). '
             'Depends on: E25.1, E24. '
             'Tests: tools/shell/tests/test_shell_basics.py, tools/shell/tests/test_read_from_stdin.py, '
             'tools/shell/tests/test_errors.py, tools/shell/tests/test_warning.py, tools/shell/tests/test_explain.py. '
             'Done when: the listed pytest files pass with --shell-binary pointed at the Loup build.'),
            ('E25.3', 'Command-line options, startup, duckdb.rc and the shell extension', F, 'p1',
             'Upstream: tools/shell/shell_command_line_option.cpp, tools/shell/shell_extension.cpp, '
             'tools/shell/include/shell_extension.hpp, tools/shell/rc/duckdb.rc. '
             'Loup: source/shell/shell_command_line_option.loup, source/shell/main.loup, '
             'source/shell/shell_extension.loup. '
             'Also RunShell and main from tools/shell/shell.cpp (charged to E25.2): option parsing in two passes (options that must precede '
             'opening the database, then the rest), -c, -s, -cmd, -init/-no-init, -bail, -batch/-interactive, '
             '-readonly, -unsigned, -unredacted, -storage-version, the output mode flags, -version and -help (usage '
             'text identical), OpenDB, ProcessDuckDBRC (~/.duckdbrc), Initialize and DetectDarkLightMode; the '
             'ShellExtension that registers getenv(). '
             'Depends on: E25.2. '
             'Tests: tools/shell/tests/test_command_line_arguments.py, tools/shell/tests/test_open.py, '
             'tools/shell/tests/test_backwards_compatibility.py, tools/shell/tests/test_temp_directory.py, '
             'tools/shell/tests/test_get_env.py. '
             'Done when: the listed pytest files pass and `duckdb -help` output is byte-identical.'),
        ]},
        {"key": 'E25.s2', "title": 'Dot commands', "items": [
            ('E25.4', 'Dot command table, dispatch, help and session settings', F, 'p1',
             'Upstream: tools/shell/shell_metadata_command.cpp. '
             'Loup: source/shell/shell_metadata_command.loup. '
             'The MetadataCommand table (about 70 commands with their argument counts and help text), '
             'DoMetaCommand prefix matching, PrintHelp (byte-identical, to stdout), GetMetadataCompletions, and the '
             'simple commands: .bail .binary .changes .columns .rows .decimal_sep .thousand_sep '
             '.large_number_rendering .echo .exit/.quit .headers .last .log .maxrows .maxwidth .nullvalue .print '
             '.progress_bar .prompt .separator .show .startup_text .timer .version .width .safe_mode .read_line_version; '
             '.highlight_* and .display_colors call E25.15; .ui_command fails as in a build without the ui extension. '
             'Depends on: E25.2. '
             'Tests: tools/shell/tests/test_last_result.py, tools/shell/tests/test_safe_mode.py, '
             'tools/shell/tests/test_meta_transaction.py, tools/shell/tests/test_profiling.py, '
             'tools/shell/tests/test_logging.py. '
             'Done when: the listed pytest files and the dot command cases of test_shell_basics.py pass.'),
            ('E25.5', 'Catalog commands: .tables, .schema, .indexes, .databases and .dump', F, 'p1',
             'Upstream: tools/shell/shell_helpers.cpp. '
             'Loup: source/shell/shell_catalog_commands.loup, source/shell/shell_helpers.loup. '
             'From tools/shell/shell.cpp (charged to E25.2): DisplaySchemas, DisplayTables (the duckdb_tables()/duckdb_columns() queries and the multi-column '
             'layout), DisplayEntries, ShowDatabases, RunTableDumpQuery and RunSchemaDumpQuery for .dump (BEGIN '
             'TRANSACTION/COMMIT framing, INSERT formatting, quoting of identifiers), and the sqlite-style '
             'StringGlob/StringLike patterns of tools/shell/shell_helpers.cpp used by the pattern arguments. '
             'Depends on: E25.4, E20. '
             'Tests: tools/shell/tests/test_dump.py, tools/shell/tests/test_shell_basics.py. '
             'Done when: test_dump.py passes and .dump output reloads into the reference shell unchanged.'),
            ('E25.6', 'I/O commands: .open, .read, .import, .output, .once, .excel, .mode, .cd, .shell', F, 'p1',
             'Loup: source/shell/shell_io_commands.loup. '
             'From tools/shell/shell.cpp (charged to E25.2): OpenDatabase (flags such as --readonly and --new), ReadFromFile, ImportData (csv and ascii modes, '
             'header skipping, the target table created when missing), SetOutputFile with pipes and temp files '
             '(NewTempFile/ClearTempFile), SetOutputMode with its table-name argument, ChangeDirectory and '
             'RunShellCommand. '
             'Depends on: E25.4, E21. '
             'Tests: tools/shell/tests/test_import.py, tools/shell/tests/test_import_export_database.py, '
             'tools/shell/tests/test_open.py. '
             'Done when: the listed pytest files pass.'),
        ]},
        {"key": 'E25.s3', "title": 'Output rendering', "items": [
            ('E25.7', 'Row renderers: list, csv, tabs, html, tcl, ascii, quote, json, jsonlines, insert, line, pretty', F, 'p1',
             'Upstream: tools/shell/shell_renderer.cpp. '
             'Loup: source/shell/shell_renderer.loup. '
             'ShellRenderer, RowRenderer and the Mode*Renderer classes of tools/shell/shell_renderer.cpp up to the '
             'duckbox section: escaping rules per mode (html entities, tcl and csv quoting, json Infinity and NaN, '
             'insert statements with the table name), header handling, null value and separators. The C++ class '
             'hierarchy becomes a Loup interface with one implementation per mode. '
             'Depends on: E25.2, E32. '
             'Tests: tools/shell/tests/test_rendering_mode_regression.py, tools/shell/tests/test_shell_rendering.py. '
             'Done when: both pytest files pass.'),
            ('E25.8', 'Duckbox, column and describe renderers and table metadata rendering', F, 'p1',
             'Upstream: tools/shell/shell_render_table_metadata.cpp, tools/shell/include/shell_renderer.hpp. '
             'Loup: source/shell/shell_duckbox.loup, source/shell/shell_render_table_metadata.loup. '
             'From tools/shell/shell_renderer.cpp (charged to E25.7): ColumnRenderer, ModeDuckBoxRenderer (streaming, maxrows/maxwidth truncation, readable large numbers, '
             'thousand and decimal separators), ModeDescribeRenderer, and ShellTableRenderInfo for the DESCRIBE and '
             '.schema table views. Display widths come from grapheme clusters and East Asian width (E30); the box '
             'drawing itself is src/common/box_renderer.cpp (E02). '
             'Depends on: E25.7, E02, E30. '
             'Tests: tools/shell/tests/test_duckbox_streaming.py, tools/shell/tests/test_large_value_rendering.py, '
             'tools/shell/tests/test_table_metadata_rendering.py, tools/shell/tests/test_schema_metadata_rendering.py, '
             'tools/shell/tests/test_readable_numbers.py. '
             'Done when: the listed pytest files pass.'),
            ('E25.9', 'Pager', F, 'p2',
             'Loup: source/shell/shell_pager.loup. '
             'From tools/shell/shell.cpp (charged to E25.2) and the .pager command of '
             'tools/shell/shell_metadata_command.cpp (charged to E25.4): SetupPager, GetSystemPager (DUCKDB_PAGER, PAGER, the default `less -SR`), ShouldUsePager by line count '
             'and terminal height, StartPagerDisplay/FinishPagerDisplay and the .pager command; output goes through '
             'a pipe to the pager process (platform process spawn, E01). '
             'Depends on: E25.8, E01. '
             'Tests: tools/shell/tests/test_pager.py. '
             'Done when: test_pager.py passes.'),
        ]},
        {"key": 'E25.s4', "title": 'Interactive editing (replaces linenoise)', "items": [
            ('E25.10', 'Terminal: raw mode, size, escape sequences and colour detection', F, 'p1',
             'Upstream: tools/shell/linenoise/terminal.cpp, tools/shell/linenoise/include/terminal.hpp, '
             'tools/shell/linenoise/include/linenoise.hpp, tools/shell/linenoise/include/shortcuts.hpp. '
             'Loup: source/shell/linenoise/terminal.loup. '
             'Enable/disable raw mode with restore on exit, unsupported terminals (dumb, cons25, emacs), terminal '
             'size by ioctl with the cursor-position fallback, ReadEscapeSequence for arrows, Home/End, Delete and '
             'modifier keys, mouse tracking, the OSC 11 background colour query used for dark/light detection, and '
             'the no-tty fallback (EditNoTTY); also the Linenoise state class and key codes declared in linenoise.hpp '
             'and shortcuts.hpp. Terminal control goes through a platform tty interface (E01). '
             'Depends on: E25.1, E01. '
             'Done when: the tests/unit/shell terminal tests of E25.18 pass on a pseudo-terminal.'),
            ('E25.11', 'Line editor: buffer, cursor and key bindings', F, 'p1',
             'Upstream: tools/shell/linenoise/linenoise.cpp. '
             'Loup: source/shell/linenoise/linenoise.loup. '
             'The Edit loop: insert, UTF-8 aware cursor moves (E30), word '
             'moves and deletes, row up/down in multi-line mode, swap, capitalize, kill to start/end, buffered key '
             'presses for paste, terminal resize, and the shortcut table printed by GetShellShortcuts. '
             'Depends on: E25.10, E30. '
             'Done when: the key-sequence tests of E25.18 pass.'),
            ('E25.12', 'Line editor: reverse search, tab completion and external editor', F, 'p2',
             'Upstream: tools/shell/linenoise/linenoise-c.cpp, tools/shell/linenoise/include/linenoise.h. '
             'Loup: source/shell/linenoise/search.loup, source/shell/linenoise/api.loup. '
             'From tools/shell/linenoise/linenoise.cpp (charged to E25.11): StartSearch/PerformSearch/AcceptSearch (Ctrl-R incremental history search), TabComplete and '
             'CompleteLine (cycling through completions with their rendering), EditFileWithEditor and '
             'EditBufferWithEditor (`.edit` and Ctrl-X Ctrl-E through $EDITOR and a temporary file), and the '
             'linenoise() entry points the shell calls (linenoise-c.cpp). '
             'Depends on: E25.11, E25.14. '
             'Done when: the search and completion tests of E25.18 pass.'),
            ('E25.13', 'Edit buffer rendering and error highlighting', F, 'p1',
             'Upstream: tools/shell/linenoise/rendering.cpp, tools/shell/linenoise/highlighting.cpp, '
             'tools/shell/linenoise/include/highlighting.hpp. '
             'Loup: source/shell/linenoise/rendering.loup, source/shell/linenoise/highlighting.loup. '
             'RefreshSingleLine/RefreshMultiLine/RefreshSearch with minimal redraw, Tokenize (SQL tokens from the '
             'parser tokenizer, E05, plus dot-command tokens), AddErrorHighlighting (unclosed quotes and brackets), '
             'completion hints rendered after the cursor. '
             'Depends on: E25.11, E05. '
             'Done when: rendering snapshot tests of E25.18 match the reference byte for byte.'),
            ('E25.14', 'History', F, 'p1',
             'Upstream: tools/shell/linenoise/history.cpp, tools/shell/linenoise/include/history.hpp. '
             'Loup: source/shell/linenoise/history.loup. '
             'In-memory history with max length, de-duplication of the last entry, multi-line entries, and the '
             '~/.duckdb_history file format (load and save must stay readable by the reference shell, including '
             'invalid UTF-8 handling). '
             'Depends on: E25.11. '
             'Done when: a history file written by either shell loads in the other with the same entries.'),
            ('E25.15', 'Syntax highlighting and colours', F, 'p2',
             'Upstream: tools/shell/shell_highlight.cpp, tools/shell/include/shell_highlight.hpp. '
             'Loup: source/shell/shell_highlight.loup. '
             'Highlight elements and colour names (including extended 256-colour codes and the colour groups of '
             '.display_colors), keyword/constant/comment/error colours, result and error highlighting, dark and '
             'light modes, TerminalCode/ResetTerminalCode escape strings. '
             'Depends on: E25.2, E25.10. '
             'Tests: tools/shell/tests/test_highlighting.py. '
             'Done when: test_highlighting.py passes.'),
            ('E25.16', 'Prompts and the shell progress bar', F, 'p2',
             'Upstream: tools/shell/shell_prompt.cpp, tools/shell/include/shell_prompt.hpp, '
             'tools/shell/shell_progress_bar.cpp, tools/shell/include/shell_progress_bar.hpp. '
             'Loup: source/shell/shell_prompt.loup, source/shell/shell_progress_bar.loup. '
             'Prompt parsing with literal, colour, setting and SQL components (a component that runs a query on '
             'the connection for every prompt), continuation prompts; ShellProgressBar components and the '
             'progress bar display that replaces the default one (E02). '
             'Depends on: E25.15, E24. '
             'Tests: tools/shell/tests/test_prompt.py. '
             'Done when: test_prompt.py passes.'),
            ('E25.17', 'Autocomplete in the shell', F, 'p2',
             'Loup: source/shell/shell_completion.loup. '
             'From tools/shell/shell.cpp (charged to E25.2): linenoise_completion: SQL completions from sql_auto_complete (the autocomplete extension, E05) and '
             'dot-command and file-name completions from GetMetadataCompletions. '
             'Depends on: E25.12, E05. '
             'Tests: tools/shell/tests/test_autocomplete.py. '
             'Done when: test_autocomplete.py passes.'),
        ]},
        {"key": 'E25.s5', "title": 'Tests, performance and leaks', "items": [
            ('E25.18', 'tests/unit/shell: line editor tests on a pseudo-terminal', T, 'p2',
             'Loup: tests/unit/shell. '
             'The upstream pytest suite runs the shell with --batch and never reaches linenoise. Add scripted '
             'key-sequence tests on a pseudo-terminal: editing, multi-line, history search, completion cycling, '
             'resize, bracket error highlighting, with screen snapshots recorded from the reference shell. '
             'Depends on: E25.s4. '
             'Done when: the tests pass on the host and their snapshots equal the reference output.'),
            ('E25.19', 'tools/shell/tests passes unchanged against the Loup binary', T, 'p1',
             'Loup: tests/harness/shell. '
             'Run `pytest tools/shell/tests --shell-binary build/duckdb` (tools/shell/tests/conftest.py) from the '
             'upstream tree; the 30 test files, of which test_http_logging.py is skipped upstream. '
             'Depends on: E25.s1, E25.s2, E25.s3, E25.15, E25.16, E25.17. '
             'Tests: tools/shell/tests/. '
             'Done when: every test that passes with the reference binary passes with the Loup one, recorded in '
             'tests/compat.'),
            ('E25.22', 'tests/shell: the shell tests in Loup, for Helios', T, 'p2',
             'Upstream: tools/shell/tests/. Loup: tests/shell/. The upstream shell tests are pytest files and '
             'Helios has no Python (D12), so each of the 30 files is ported to a Loup test that runs the shell '
             'binary with the same input and checks the same output; expected outputs that the pytest computes '
             'from the reference are taken from the recording (E00.49). Depends on: E25.19, E00.49. Done when: '
             'every test that passes in E25.19 has a Loup counterpart that passes on the host against the same '
             'binary.'),
            ('E25.20', 'Shell performance against the reference', T, 'p3',
             'Loup: tests/compat/perf. '
             'Measure start-up time, duckbox rendering of 1M rows with .maxrows -1 to a file, `.mode csv` export and '
             '`.import` of TPC-H SF1 lineitem, against the reference shell on the same machine. '
             'Depends on: E25.19, E26. '
             'Done when: each is within 1.5x of the reference and recorded.'),
            ('E25.21', 'Native leak check of a long shell session', T, 'p2',
             'Loup: tools/leakcheck. '
             'Under tools/leakcheck (E35): feed 100,000 statements through stdin with mode switches, .output '
             'redirection, .import and errors in between, and an interactive session driven on a pseudo-terminal. '
             'Depends on: E25.19, E35. '
             'Done when: zero leaked bytes and no resident-memory growth across iterations.'),
        ]},
    ],
}
