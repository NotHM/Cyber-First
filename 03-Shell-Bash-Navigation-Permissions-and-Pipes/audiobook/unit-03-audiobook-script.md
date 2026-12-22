# Cyber-First Audio Episode 03: Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First, Episode Three. Tonight, the terminal stops being scary and becomes your fastest forensic flashlight. When production breaks at two in the morning, nobody waits for a sluggish graphical file browser. In Linux, everything—files, directories, even keyboards and screens—behaves like streams and inodes. Every command starts with three numbered channels: zero for input, one for normal output, and two for errors. When you redirect output to a file, remember left-to-right order: send output to your log file first, then tie channel two into channel one, or your errors still spill across the screen. [PAUSE 2s] Next, lock down POSIX permissions without guessing. Read is four, write is two, execute or directory entry is one. But watch the classic precedence trap: Linux checks owner permissions first, then group, then others, and stops at the very first match. A file owned by Alice with mode zero-zero-four-zero locks Alice out cold while letting her teammates read! Add the fourth leading digit—four for setuid, two for setgid group inheritance, and one for the sticky bit on shared drop folders—and pair grep, awk, sort, and uniq into lightning pipelines that rank attacker IPs in seconds. [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: Standard File Descriptors 0, 1, 2. 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). [PAUSE 2s]

Next concept: chmod rwx Numeric Values. r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. [PAUSE 2s]

Next concept: Directory x (Execute) Bit Meaning. Allows traversing (cd into) a directory and accessing known filenames inside. [PAUSE 2s]

Next concept: 4xxx setuid Bit. Executes binary with the file owner's Effective UID (e.g. /usr/bin/passwd = 4755, rws). [PAUSE 2s]

Next concept: 2xxx setgid on Directory. Mode 2770: new files created inside automatically inherit the directory's group owner. [PAUSE 2s]

Next concept: 1xxx Sticky Bit (/tmp = 1777). In shared writable directories (drwxrwxrwt), only file owner, dir owner, or root can delete/rename files. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 03. [PAUSE 4s] You are ready to build and verify!
