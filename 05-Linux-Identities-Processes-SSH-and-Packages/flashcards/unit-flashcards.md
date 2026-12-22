# Unit 05 Master Flashcard Deck (24 Cards) — Linux Identities, Processes, Services, OpenSSH & Packages

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 05` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | `/etc/passwd` vs `/etc/shadow` | `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only. | L1 Remember | `RHCSA` | Identity |
| 2 | UID 0 Meaning | User ID 0 always represents the Linux superuser (root) regardless of username string. | L2 Understand | `RHCSA` | Identity |
| 3 | `/sbin/nologin` Shell | Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. | L2 Understand | `RHCSA` | Identity |
| 4 | `visudo` Safety Benefit | Validates `/etc/sudoers` syntax before saving so a typo never breaks administrative `sudo` access. | L2 Understand | `RHCSA` | Privilege |
| 5 | `chage -M 90 -E ... user` | Configures password expiration policy (max age, warning days, lock date) for local Linux users. | L3 Apply | `RHCSA` | Passwords |
| 6 | `usermod -aG wheel alice` | Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups. | L3 Apply | `RHCSA` | Groups |
| 7 | `SIGTERM (15)` vs `SIGKILL (9)` | `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel. | L2 Understand | `RHCSA` | Processes |
| 8 | Job Control: `&`, `jobs`, `fg`, `bg`, `nohup` | `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout. | L2 Understand | `Shell-Bash` | Job Control |
| 9 | Load Average (`uptime`) | Three numbers (1, 5, 15 min) measuring average runnable + uninterruptible processes waiting for CPU/I/O. | L2 Understand | `Shell-Bash` | Monitoring |
| 10 | `systemctl enable --now sshd` | Enables `sshd.service` at boot AND starts it immediately in one command. | L3 Apply | `RHCSA` | Systemd |
| 11 | `sshd -t` Pre-Flight Check | Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session. | L2 Understand | `RHCSA` | OpenSSH |
| 12 | `ssh-keygen -t ed25519` | Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`). | L3 Apply | `RHCSA` | OpenSSH |
| 13 | `~/.ssh/authorized_keys` Mode | Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login. | L4 Analyze | `RHCSA` | OpenSSH |
| 14 | `nmcli con show` & `nmcli con mod` | Command-line NetworkManager client configuring persistent IP, DNS, and gateway connections. | L3 Apply | `RHCSA` | Networking |
| 15 | `/etc/hosts` vs DNS Resolution | Local `/etc/hosts` overrides or supplements DNS hostname-to-IP lookups before DNS queries. | L2 Understand | `RHCSA` | Networking |
| 16 | `rpm -qf` vs `rpm -V` | `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files. | L3 Apply | `RHCSA` | Packages |
| 17 | `dnf module enable` | Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos. | L2 Understand | `RHCSA` | Packages |
| 18 | `apt` vs `dnf`/`yum` | `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora. | L1 Remember | `Shell-Bash` | Packages |
| 19 | `systemctl mask service` | Links unit to `/dev/null` preventing even manual or dependency startup (stronger than `disable`). | L2 Understand | `RHCSA` | Systemd |
| 20 | `ps aux` vs `top` / `htop` | `ps aux` captures an instant snapshot; `top`/`htop` monitor live CPU/RAM processes continuously. | L1 Remember | `Shell-Bash` | Monitoring |
| 21 | `df -h` vs `du -sh` | `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage. | L2 Understand | `Shell-Bash` | Monitoring |
| 22 | `free -m` Memory Output | Reports physical RAM, buffers/page-cache, `available` memory, and swap usage. | L1 Remember | `Shell-Bash` | Monitoring |
| 23 | `passwd -l` vs `passwd -u` | Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly. | L1 Remember | `RHCSA` | Identity |
| 24 | `PermitRootLogin no` | Blocks direct network logins as `root`, forcing operators through named `sudo` accounts for full audit logs. | L2 Understand | `CompTIA-Sec+` | OpenSSH |
