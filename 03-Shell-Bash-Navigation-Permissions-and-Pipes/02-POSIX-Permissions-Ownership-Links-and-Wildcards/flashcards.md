# Lesson 3.2 Flashcards — POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| 1xxx Sticky Bit (`/tmp` = 1777) | In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files. | L2 Understand | `RHCSA` | Special Bits |
| POSIX Precedence Trap (`0040`) | Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group. | L4 Analyze | `RHCSA` | Permissions |
| Hard Link vs Symbolic (Soft) Link | Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. | L2 Understand | `RHCSA` | File Systems |
| `> file 2>&1` vs `2>&1 > file` | Put `> file` FIRST so stdout redirects to file, then `2>&1` points stderr to stdout's target file. | L3 Apply | `Shell-Bash` | Redirection |
| Why `sort` Before `uniq`? | `uniq` only collapses ADJACENT duplicate lines; unsorted duplicates stay uncounted. | L2 Understand | `Shell-Bash` | Text Pipelines |
| Command Substitution `$(cmd)` | Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly. | L1 Remember | `Shell-Bash` | Substitution |
| Process Substitution `<(cmd)` | Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`). | L3 Apply | `Shell-Bash` | Substitution |
| `umask 027` Default File Mode | Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`. | L3 Apply | `RHCSA` | Permissions |
