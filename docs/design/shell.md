# The shell

`build/duckdb` is DuckDB's command-line shell: `source/shell/main.lphc` calls `runShell` of
`source/shell/shell.loup`. It ports `tools/shell` of upstream (E25). Its output has to be that of upstream's shell byte
for byte; the reference is the `duckdb` that `tools/fetch-upstream.sh` builds.

## Modules

| module | upstream | what it does |
| --- | --- | --- |
| `shell.loup` | `RunShell`, `main` | options, the first commands, the order of the start |
| `shell_command_line_option.loup` | `shell_command_line_option.cpp` | the options (generated table and what each does) |
| `shell_metadata_command.loup` | `shell_metadata_command.cpp`, `ProcessInput` | the loop over the input, the dot commands |
| `shell_command_table.loup` | the table of the dot commands | names, usage and help |
| `shell_query.loup` | `ExecuteSQL`, `RenderQuery` | runs statements and shows errors |
| `shell_renderer.loup` | `shell_renderer.cpp` | one class for each output mode |
| `shell_render_table_metadata.loup` | `shell_render_table_metadata.cpp` | the boxes of `.tables` and `DESCRIBE` |
| `shell_state.loup` | `ShellState` | everything the user can set, the output and the connection |
| `shell_file.loup`, `shell_output.loup` | `FILE *`, `popen`, the pager | files, commands and pipes |
| `shell_prompt.loup`, `shell_prompt_text.loup` | `shell_prompt.cpp` | parsing and filling in a prompt |
| `shell_progress_bar.loup` | `shell_progress_bar.cpp` | the bar while a query runs |
| `highlight_colors.loup`, `shell_highlight.loup` | `shell_highlight.cpp` | colours |
| `linenoise/` | `linenoise/` | the line editor |

## Decisions

- **No global state.** Upstream has one `ShellState` that everything finds through `ShellState::Get()`, and the line
  editor keeps its settings, its history and the keys that wait in statics. Here the state is made in `runShell` and
  passed on; the terminal, the history and the colours are fields of it.
- **Ctrl+C.** Loup has no signal handlers. `holdInterrupts` blocks SIGINT and gives a descriptor (`signalfd`), and a
  thread that reads it interrupts the query. The third interrupt of one statement ends the shell with exit code 1, as
  upstream's handler does. The thread is only made when the input is a terminal: a script that is stopped with Ctrl+C
  ends as any program does.
- **One engine thread.** `SET threads` works, but the shell starts with one until the runtime is safe with more
  (ask A14).
- **The memory limit** is 80 % of the memory of the machine. The limits of control groups and of SLURM are not read yet.
- **The pager.** While it runs SIGPIPE is blocked, and a write that nobody reads interrupts the query.
- **Results** are kept as a whole before they are shown. Upstream streams them for the modes that need no widths; the
  rows that are shown are the same.
- **The line editor** keeps the line as a text and builds a new one for each change; a key is one byte, so the text can
  end within a character. Each refresh is one write.

## Quirks that are kept

- `.output off` is an error (`cannot write to "off"`); after `.output` upstream takes the output for a terminal.
- `.maxwidth` without a number prints "current max rows"; `.pager` prints its last line behind the one before.
- `-cmd ".exit"` ends nothing: the options after it still count.
- The errors have colour codes even if the output is no terminal.
- A completion that is too wide for the screen is shown as nothing.

## Not ported

Windows (`shell_windows.cpp`), readline and editline in place of linenoise, the log of a debug build of linenoise, and
`.log`, which upstream accepts and never writes to.
