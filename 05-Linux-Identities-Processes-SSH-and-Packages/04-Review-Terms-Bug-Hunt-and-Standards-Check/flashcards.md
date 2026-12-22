# Lesson 5.4 Flashcards — Unit 05 Review, Vocabulary Terms, Bug Hunt & RH124 Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `rpm -qf` vs `rpm -V` | `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files. | L3 Apply | `RHCSA` | Packages |
| `dnf module enable` | Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos. | L2 Understand | `RHCSA` | Packages |
| `apt` vs `dnf`/`yum` | `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora. | L1 Remember | `Shell-Bash` | Packages |
| `systemctl mask service` | Links unit to `/dev/null` preventing even manual or dependency startup (stronger than `disable`). | L2 Understand | `RHCSA` | Systemd |
| `ps aux` vs `top` / `htop` | `ps aux` captures an instant snapshot; `top`/`htop` monitor live CPU/RAM processes continuously. | L1 Remember | `Shell-Bash` | Monitoring |
| `df -h` vs `du -sh` | `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage. | L2 Understand | `Shell-Bash` | Monitoring |
| `free -m` Memory Output | Reports physical RAM, buffers/page-cache, `available` memory, and swap usage. | L1 Remember | `Shell-Bash` | Monitoring |
| `passwd -l` vs `passwd -u` | Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly. | L1 Remember | `RHCSA` | Identity |
