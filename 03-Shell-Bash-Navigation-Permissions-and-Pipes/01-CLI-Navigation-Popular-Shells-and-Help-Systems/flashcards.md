# Lesson 3.1 Flashcards — Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Standard File Descriptors 0, 1, 2 | 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). | L1 Remember | `Shell-Bash` | Streams |
| chmod rwx Numeric Values | r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. | L1 Remember | `Shell-Bash` | Permissions |
| Directory x (Execute) Bit Meaning | Allows traversing (`cd` into) a directory and accessing known filenames inside. | L2 Understand | `RHCSA` | Permissions |
| 4xxx setuid Bit | Executes binary with the file owner's Effective UID (e.g. `/usr/bin/passwd` = 4755, `rws`). | L2 Understand | `RHCSA` | Special Bits |
| 2xxx setgid on Directory | Mode `2770`: new files created inside automatically inherit the directory's group owner. | L2 Understand | `RHCSA` | Special Bits |
| 1xxx Sticky Bit (`/tmp` = 1777) | In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files. | L2 Understand | `RHCSA` | Special Bits |
| POSIX Precedence Trap (`0040`) | Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group. | L4 Analyze | `RHCSA` | Permissions |
| Hard Link vs Symbolic (Soft) Link | Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. | L2 Understand | `RHCSA` | File Systems |
