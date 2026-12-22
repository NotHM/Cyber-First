# Unit 04 Master Flashcard Deck (24 Cards) — Bash Scripting, Regular Expressions, Debugging & Security Hygiene

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 04` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | `#!/usr/bin/env bash` Advantage | Looks up `bash` on `$PATH` portably across Linux (`/bin/bash`) and macOS/BSD (`/usr/local/bin/bash`). | L2 Understand | `Shell-Bash` | Anatomy |
| 2 | `set -e` (errexit) | Aborts script immediately if an unguarded command returns a non-zero exit status. | L1 Remember | `Shell-Bash` | Error Handling |
| 3 | `set -u` (nounset) | Treats expanding an unset variable as an error instead of silently substituting empty string. | L1 Remember | `Shell-Bash` | Error Handling |
| 4 | `set -o pipefail` | Makes a pipeline fail if ANY stage fails, not just the rightmost command. | L2 Understand | `Shell-Bash` | Error Handling |
| 5 | `"$@"` vs `"$*"` | `"$@"` expands each positional argument separately preserving spaces; `"$*"` joins into one string. | L2 Understand | `Shell-Bash` | Arguments |
| 6 | `$#`, `$0`, `$?`, `$$` | `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID. | L1 Remember | `Shell-Bash` | Special Vars |
| 7 | `trap 'rm -rf "$TMP"' EXIT` | Registers guaranteed cleanup code running when a script exits normally or via error/signal. | L3 Apply | `Shell-Bash` | Error Handling |
| 8 | `bash -n script.sh` vs `bash -x` | `-n` validates syntax without running commands; `-x` prints trace of expanded commands live. | L2 Understand | `Shell-Bash` | Debugging |
| 9 | `shellcheck` Static Analyzer | Catches unquoted variables, SC2086 word splitting, dead code, and bashisms before runtime. | L1 Remember | `Shell-Bash` | Debugging |
| 10 | `[[ ... ]]` vs `[ ... ]` | `[[` is a Bash keyword preventing word splitting/globbing on vars and supporting `=~` regex. | L2 Understand | `Shell-Bash` | Conditionals |
| 11 | File Tests `-f`, `-d`, `-e`, `-r`, `-x` | `-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable. | L1 Remember | `Shell-Bash` | Operators |
| 12 | Numeric vs String Comparison in `[[` | `-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically. | L2 Understand | `Shell-Bash` | Operators |
| 13 | `local` Keyword Inside Functions | Scopes variables strictly to the function rather than mutating global state accidentally. | L2 Understand | `Shell-Bash` | Functions |
| 14 | Indexed vs Associative Array | `arr=(a b)` uses integer indices; `declare -A map` (Bash 4+) uses string keys. | L2 Understand | `Shell-Bash` | Data Types |
| 15 | Here Document `<<'EOF'` vs Here String `<<<` | Quoted `<<'EOF'` prevents variable expansion inside multi-line blocks; `<<< "$var"` feeds one string on stdin. | L2 Understand | `Shell-Bash` | Input/Output |
| 16 | BRE vs ERE Regex (`grep` vs `grep -E`) | ERE enables `+`, `?`, `|`, `()` without backslash escaping required in Basic Regex. | L2 Understand | `Shell-Bash` | Regex |
| 17 | Regex Anchors `^` and `$` | `^` anchors match start of string/line; `$` anchors end—prevents partial bypasses. | L2 Understand | `Shell-Bash` | Regex |
| 18 | `source script.sh` vs `./script.sh` | `source` runs in the CURRENT shell (modifying its vars/cwd); `./script.sh` runs in a subshell. | L2 Understand | `Shell-Bash` | Execution |
| 19 | `printf` vs `echo` | `printf` handles format strings deterministically without echo's inconsistent flag/escape quirks. | L2 Understand | `Shell-Bash` | Input/Output |
| 20 | CIA Triad Pillars | Confidentiality (privacy), Integrity (accuracy/untampered), Availability (uptime/access). | L1 Remember | `CompTIA-Sec+` | Security Core |
| 21 | Authentication vs Authorization vs Accounting | AuthN = who you are; AuthZ = what you can access; Accounting = logs of what you did. | L2 Understand | `CompTIA-ITF+` | Access Control |
| 22 | Password Length vs Complexity | Long passphrases (>=12-16 chars) resist brute-force better than short symbol substitutions. | L2 Understand | `CompTIA-Sec+` | Passwords |
| 23 | MFA Factor Categories | Something you know (PIN), something you have (FIDO2 key), something you are (biometric). | L1 Remember | `CompTIA-Sec+` | Authentication |
| 24 | `${VAR:?missing}` Parameter Expansion | Immediately aborts with error message if VAR is unset or empty—prevents dangerous `rm -rf /`. | L3 Apply | `Shell-Bash` | Safety |
