# Unit 03 Master Flashcard Deck (24 Cards) — Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 03` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Standard File Descriptors 0, 1, 2 | 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). | L1 Remember | `Shell-Bash` | Streams |
| 2 | chmod rwx Numeric Values | r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. | L1 Remember | `Shell-Bash` | Permissions |
| 3 | Directory x (Execute) Bit Meaning | Allows traversing (`cd` into) a directory and accessing known filenames inside. | L2 Understand | `RHCSA` | Permissions |
| 4 | 4xxx setuid Bit | Executes binary with the file owner's Effective UID (e.g. `/usr/bin/passwd` = 4755, `rws`). | L2 Understand | `RHCSA` | Special Bits |
| 5 | 2xxx setgid on Directory | Mode `2770`: new files created inside automatically inherit the directory's group owner. | L2 Understand | `RHCSA` | Special Bits |
| 6 | 1xxx Sticky Bit (`/tmp` = 1777) | In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files. | L2 Understand | `RHCSA` | Special Bits |
| 7 | POSIX Precedence Trap (`0040`) | Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group. | L4 Analyze | `RHCSA` | Permissions |
| 8 | Hard Link vs Symbolic (Soft) Link | Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. | L2 Understand | `RHCSA` | File Systems |
| 9 | `> file 2>&1` vs `2>&1 > file` | Put `> file` FIRST so stdout redirects to file, then `2>&1` points stderr to stdout's target file. | L3 Apply | `Shell-Bash` | Redirection |
| 10 | Why `sort` Before `uniq`? | `uniq` only collapses ADJACENT duplicate lines; unsorted duplicates stay uncounted. | L2 Understand | `Shell-Bash` | Text Pipelines |
| 11 | Command Substitution `$(cmd)` | Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly. | L1 Remember | `Shell-Bash` | Substitution |
| 12 | Process Substitution `<(cmd)` | Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`). | L3 Apply | `Shell-Bash` | Substitution |
| 13 | `umask 027` Default File Mode | Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`. | L3 Apply | `RHCSA` | Permissions |
| 14 | `find /var/log -type f -perm -0002` | Locates regular files that are world-writable (potential tampering risk). | L3 Apply | `Shell-Bash` | Search |
| 15 | `cut` vs `awk` Column Extraction | `cut -d:` splits single-char delimiters; `awk` splits variable whitespace and supports conditions. | L2 Understand | `Shell-Bash` | Text Transform |
| 16 | `tr '[:lower:]' '[:upper:]'` | Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin. | L1 Remember | `Shell-Bash` | Text Transform |
| 17 | `sed 's/old/new/g'` | Stream editor replacing regex patterns across lines without opening an interactive editor. | L2 Understand | `Shell-Bash` | Text Transform |
| 18 | Wildcard `*` vs `?` vs `[...]` vs `{a,b}` | `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists. | L1 Remember | `Shell-Bash` | Wildcards |
| 19 | FHS `/etc`, `/var/log`, `/bin`, `/tmp` | `/etc` configs, `/var/log` logs, `/bin`/`/usr/bin` binaries, `/tmp` sticky temporary space. | L1 Remember | `RHCSA` | Filesystem Hierarchy |
| 20 | `man 5 passwd` Section Number | Section 1 = user commands; Section 5 = config file formats; Section 8 = sysadmin commands. | L2 Understand | `RHCSA` | Help Systems |
| 21 | `chown alice:secops file` | Changes both owning user (`alice`) and owning group (`secops`) simultaneously. | L1 Remember | `Shell-Bash` | Ownership |
| 22 | `head -n 20` vs `tail -n 20 -f` | `head` prints top lines; `tail -f` continuously follows live appended log lines. | L1 Remember | `Shell-Bash` | View & Search |
| 23 | `less` Navigation & Search | Paged file viewer supporting `/pattern` forward search, `n` next match, and `q` quit. | L1 Remember | `Shell-Bash` | View & Search |
| 24 | Dash vs Bash vs Zsh vs PowerShell | `dash` is fast minimal POSIX `/bin/sh`; `bash` adds arrays/[[ ]]; `zsh` default macOS shell; PowerShell passes objects. | L2 Understand | `Shell-Bash` | Popular Shells |
