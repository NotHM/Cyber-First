# Lesson 5.2 Flashcards — Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `usermod -aG wheel alice` | Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups. | L3 Apply | `RHCSA` | Groups |
| `SIGTERM (15)` vs `SIGKILL (9)` | `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel. | L2 Understand | `RHCSA` | Processes |
| Job Control: `&`, `jobs`, `fg`, `bg`, `nohup` | `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout. | L2 Understand | `Shell-Bash` | Job Control |
| Load Average (`uptime`) | Three numbers (1, 5, 15 min) measuring average runnable + uninterruptible processes waiting for CPU/I/O. | L2 Understand | `Shell-Bash` | Monitoring |
| `systemctl enable --now sshd` | Enables `sshd.service` at boot AND starts it immediately in one command. | L3 Apply | `RHCSA` | Systemd |
| `sshd -t` Pre-Flight Check | Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session. | L2 Understand | `RHCSA` | OpenSSH |
| `ssh-keygen -t ed25519` | Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`). | L3 Apply | `RHCSA` | OpenSSH |
| `~/.ssh/authorized_keys` Mode | Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login. | L4 Analyze | `RHCSA` | OpenSSH |
