# Lesson 3.3 Flashcards — Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Command Substitution `$(cmd)` | Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly. | L1 Remember | `Shell-Bash` | Substitution |
| Process Substitution `<(cmd)` | Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`). | L3 Apply | `Shell-Bash` | Substitution |
| `umask 027` Default File Mode | Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`. | L3 Apply | `RHCSA` | Permissions |
| `find /var/log -type f -perm -0002` | Locates regular files that are world-writable (potential tampering risk). | L3 Apply | `Shell-Bash` | Search |
| `cut` vs `awk` Column Extraction | `cut -d:` splits single-char delimiters; `awk` splits variable whitespace and supports conditions. | L2 Understand | `Shell-Bash` | Text Transform |
| `tr '[:lower:]' '[:upper:]'` | Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin. | L1 Remember | `Shell-Bash` | Text Transform |
| `sed 's/old/new/g'` | Stream editor replacing regex patterns across lines without opening an interactive editor. | L2 Understand | `Shell-Bash` | Text Transform |
| Wildcard `*` vs `?` vs `[...]` vs `{a,b}` | `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists. | L1 Remember | `Shell-Bash` | Wildcards |
