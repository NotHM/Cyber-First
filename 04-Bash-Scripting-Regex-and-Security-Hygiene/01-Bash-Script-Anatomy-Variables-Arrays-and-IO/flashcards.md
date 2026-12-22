# Lesson 4.1 Flashcards — Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `#!/usr/bin/env bash` Advantage | Looks up `bash` on `$PATH` portably across Linux (`/bin/bash`) and macOS/BSD (`/usr/local/bin/bash`). | L2 Understand | `Shell-Bash` | Anatomy |
| `set -e` (errexit) | Aborts script immediately if an unguarded command returns a non-zero exit status. | L1 Remember | `Shell-Bash` | Error Handling |
| `set -u` (nounset) | Treats expanding an unset variable as an error instead of silently substituting empty string. | L1 Remember | `Shell-Bash` | Error Handling |
| `set -o pipefail` | Makes a pipeline fail if ANY stage fails, not just the rightmost command. | L2 Understand | `Shell-Bash` | Error Handling |
| `"$@"` vs `"$*"` | `"$@"` expands each positional argument separately preserving spaces; `"$*"` joins into one string. | L2 Understand | `Shell-Bash` | Arguments |
| `$#`, `$0`, `$?`, `$$` | `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID. | L1 Remember | `Shell-Bash` | Special Vars |
| `trap 'rm -rf "$TMP"' EXIT` | Registers guaranteed cleanup code running when a script exits normally or via error/signal. | L3 Apply | `Shell-Bash` | Error Handling |
| `bash -n script.sh` vs `bash -x` | `-n` validates syntax without running commands; `-x` prints trace of expanded commands live. | L2 Understand | `Shell-Bash` | Debugging |
