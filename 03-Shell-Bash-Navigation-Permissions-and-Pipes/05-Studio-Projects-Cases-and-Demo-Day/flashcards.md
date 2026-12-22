# Lesson 3.5 Flashcards — Applied Cases (case1–case4) & POSIX Permission Auditor Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `chown alice:secops file` | Changes both owning user (`alice`) and owning group (`secops`) simultaneously. | L1 Remember | `Shell-Bash` | Ownership |
| `head -n 20` vs `tail -n 20 -f` | `head` prints top lines; `tail -f` continuously follows live appended log lines. | L1 Remember | `Shell-Bash` | View & Search |
| `less` Navigation & Search | Paged file viewer supporting `/pattern` forward search, `n` next match, and `q` quit. | L1 Remember | `Shell-Bash` | View & Search |
| Dash vs Bash vs Zsh vs PowerShell | `dash` is fast minimal POSIX `/bin/sh`; `bash` adds arrays/[[ ]]; `zsh` default macOS shell; PowerShell passes objects. | L2 Understand | `Shell-Bash` | Popular Shells |
| Standard File Descriptors 0, 1, 2 | 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). | L1 Remember | `Shell-Bash` | Streams |
| chmod rwx Numeric Values | r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. | L1 Remember | `Shell-Bash` | Permissions |
| Directory x (Execute) Bit Meaning | Allows traversing (`cd` into) a directory and accessing known filenames inside. | L2 Understand | `RHCSA` | Permissions |
| 4xxx setuid Bit | Executes binary with the file owner's Effective UID (e.g. `/usr/bin/passwd` = 4755, `rws`). | L2 Understand | `RHCSA` | Special Bits |
