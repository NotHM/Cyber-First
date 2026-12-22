# Lesson 4.2 Flashcards — Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `$#`, `$0`, `$?`, `$$` | `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID. | L1 Remember | `Shell-Bash` | Special Vars |
| `trap 'rm -rf "$TMP"' EXIT` | Registers guaranteed cleanup code running when a script exits normally or via error/signal. | L3 Apply | `Shell-Bash` | Error Handling |
| `bash -n script.sh` vs `bash -x` | `-n` validates syntax without running commands; `-x` prints trace of expanded commands live. | L2 Understand | `Shell-Bash` | Debugging |
| `shellcheck` Static Analyzer | Catches unquoted variables, SC2086 word splitting, dead code, and bashisms before runtime. | L1 Remember | `Shell-Bash` | Debugging |
| `[[ ... ]]` vs `[ ... ]` | `[[` is a Bash keyword preventing word splitting/globbing on vars and supporting `=~` regex. | L2 Understand | `Shell-Bash` | Conditionals |
| File Tests `-f`, `-d`, `-e`, `-r`, `-x` | `-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable. | L1 Remember | `Shell-Bash` | Operators |
| Numeric vs String Comparison in `[[` | `-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically. | L2 Understand | `Shell-Bash` | Operators |
| `local` Keyword Inside Functions | Scopes variables strictly to the function rather than mutating global state accidentally. | L2 Understand | `Shell-Bash` | Functions |
