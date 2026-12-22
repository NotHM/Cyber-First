# Lesson 3.4 Flashcards — Unit 03 Review, Vocabulary Terms, Bug Hunt & Standards Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `tr '[:lower:]' '[:upper:]'` | Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin. | L1 Remember | `Shell-Bash` | Text Transform |
| `sed 's/old/new/g'` | Stream editor replacing regex patterns across lines without opening an interactive editor. | L2 Understand | `Shell-Bash` | Text Transform |
| Wildcard `*` vs `?` vs `[...]` vs `{a,b}` | `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists. | L1 Remember | `Shell-Bash` | Wildcards |
| FHS `/etc`, `/var/log`, `/bin`, `/tmp` | `/etc` configs, `/var/log` logs, `/bin`/`/usr/bin` binaries, `/tmp` sticky temporary space. | L1 Remember | `RHCSA` | Filesystem Hierarchy |
| `man 5 passwd` Section Number | Section 1 = user commands; Section 5 = config file formats; Section 8 = sysadmin commands. | L2 Understand | `RHCSA` | Help Systems |
| `chown alice:secops file` | Changes both owning user (`alice`) and owning group (`secops`) simultaneously. | L1 Remember | `Shell-Bash` | Ownership |
| `head -n 20` vs `tail -n 20 -f` | `head` prints top lines; `tail -f` continuously follows live appended log lines. | L1 Remember | `Shell-Bash` | View & Search |
| `less` Navigation & Search | Paged file viewer supporting `/pattern` forward search, `n` next match, and `q` quit. | L1 Remember | `Shell-Bash` | View & Search |
