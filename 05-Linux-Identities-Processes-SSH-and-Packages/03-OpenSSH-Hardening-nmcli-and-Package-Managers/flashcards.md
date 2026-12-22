# Lesson 5.3 Flashcards — OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `sshd -t` Pre-Flight Check | Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session. | L2 Understand | `RHCSA` | OpenSSH |
| `ssh-keygen -t ed25519` | Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`). | L3 Apply | `RHCSA` | OpenSSH |
| `~/.ssh/authorized_keys` Mode | Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login. | L4 Analyze | `RHCSA` | OpenSSH |
| `nmcli con show` & `nmcli con mod` | Command-line NetworkManager client configuring persistent IP, DNS, and gateway connections. | L3 Apply | `RHCSA` | Networking |
| `/etc/hosts` vs DNS Resolution | Local `/etc/hosts` overrides or supplements DNS hostname-to-IP lookups before DNS queries. | L2 Understand | `RHCSA` | Networking |
| `rpm -qf` vs `rpm -V` | `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files. | L3 Apply | `RHCSA` | Packages |
| `dnf module enable` | Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos. | L2 Understand | `RHCSA` | Packages |
| `apt` vs `dnf`/`yum` | `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora. | L1 Remember | `Shell-Bash` | Packages |
