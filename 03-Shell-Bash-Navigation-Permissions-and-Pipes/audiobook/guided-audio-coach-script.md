# Unit 03 Interactive Active-Recall Coach

Prompt 1: Think carefully about Standard File Descriptors 0, 1, 2. Take four seconds to state your answer aloud. [PAUSE 4s] Check: 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). [PAUSE 2s]

Prompt 2: Think carefully about chmod rwx Numeric Values. Take four seconds to state your answer aloud. [PAUSE 4s] Check: r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. [PAUSE 2s]

Prompt 3: Think carefully about Directory x (Execute) Bit Meaning. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Allows traversing (cd into) a directory and accessing known filenames inside. [PAUSE 2s]

Prompt 4: Think carefully about 4xxx setuid Bit. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Executes binary with the file owner's Effective UID (e.g. /usr/bin/passwd = 4755, rws). [PAUSE 2s]

Prompt 5: Think carefully about 2xxx setgid on Directory. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Mode 2770: new files created inside automatically inherit the directory's group owner. [PAUSE 2s]

Prompt 6: Think carefully about 1xxx Sticky Bit (/tmp = 1777). Take four seconds to state your answer aloud. [PAUSE 4s] Check: In shared writable directories (drwxrwxrwt), only file owner, dir owner, or root can delete/rename files. [PAUSE 2s]

Prompt 7: Think carefully about POSIX Precedence Trap (0040). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Linux matches Owner -> Group -> Other in order and STOPS; owner with 0 gets denied even if in group. [PAUSE 2s]

Prompt 8: Think carefully about Hard Link vs Symbolic (Soft) Link. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. [PAUSE 2s]
