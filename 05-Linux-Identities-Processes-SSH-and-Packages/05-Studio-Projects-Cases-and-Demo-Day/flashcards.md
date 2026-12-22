# Lesson 5.5 Flashcards — Applied Cases (case1–case4) & Linux Bastion Verifier Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `df -h` vs `du -sh` | `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage. | L2 Understand | `Shell-Bash` | Monitoring |
| `free -m` Memory Output | Reports physical RAM, buffers/page-cache, `available` memory, and swap usage. | L1 Remember | `Shell-Bash` | Monitoring |
| `passwd -l` vs `passwd -u` | Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly. | L1 Remember | `RHCSA` | Identity |
| `PermitRootLogin no` | Blocks direct network logins as `root`, forcing operators through named `sudo` accounts for full audit logs. | L2 Understand | `CompTIA-Sec+` | OpenSSH |
| `/etc/passwd` vs `/etc/shadow` | `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only. | L1 Remember | `RHCSA` | Identity |
| UID 0 Meaning | User ID 0 always represents the Linux superuser (root) regardless of username string. | L2 Understand | `RHCSA` | Identity |
| `/sbin/nologin` Shell | Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. | L2 Understand | `RHCSA` | Identity |
| `visudo` Safety Benefit | Validates `/etc/sudoers` syntax before saving so a typo never breaks administrative `sudo` access. | L2 Understand | `RHCSA` | Privilege |
