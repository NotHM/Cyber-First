# Unit 05 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Linux Identities, Processes, Services, OpenSSH & Packages.

---

**1.** `[L4 · RHCSA]` Inspect `backdoor:x:0:0::/tmp:/bin/sh` in `/etc/passwd`. What critical finding triggers?

- **A.** Wrong home directory only
- **B.** Unauthorized UID 0 superuser account
- **C.** Valid service user
- **D.** Expired password

**2.** `[L3 · RHCSA]` What does `sshd -t` prevent when updating `/etc/ssh/sshd_config` remotely?

- **A.** Password expiry
- **B.** Daemon crash locking out remote SSH admins
- **C.** CPU overheating
- **D.** SELinux enforcement

**3.** `[L3 · Shell-Bash]` Trace `awk -F: '$7 !~ /(nologin|false)$/ {print $1}' /etc/passwd`.

- **A.** Prints accounts with interactive login shells
- **B.** Locks all accounts
- **C.** Prints UID 0 only
- **D.** Prints system daemon accounts only

**4.** `[L4 · RHCSA]` A developer runs `usermod -G docker alice`, and Alice loses her `wheel` sudo access! Why?

- **A.** docker bans wheel
- **B.** Missing `-a` flag replaced all supplementary groups with `docker`
- **C.** Alice expired
- **D.** chmod broke sudo

**5.** `[L4 · Shell-Bash]` A 2-core server shows load average `8.50, 7.90, 6.20` (`uptime`). Diagnose.

- **A.** Healthy idle load
- **B.** RAM leak fixed
- **C.** Heavy CPU/I/O saturation (~4x core count queueing)
- **D.** Disk 100% empty

**6.** `[L4 · CompTIA-Sec+]` Why does `audit_sshd_config` reject `MaxAuthTries 6` and `PasswordAuthentication yes`?

- **A.** Blocks systemd
- **B.** Uses wrong port
- **C.** Breaks Ed25519 keys
- **D.** Allows repeated password guessing over SSH

**7.** `[L3 · RHCSA]` Which command locks local account `intern01` immediately without deleting their audit files?

- **A.** userdel -r intern01
- **B.** kill -9 1
- **C.** usermod -L intern01
- **D.** rm -rf /home/intern01

**8.** `[L3 · RHCSA]` Compare `systemctl disable nginx` vs `systemctl mask nginx`.

- **A.** disable deletes binary
- **B.** mask uninstalls RPM
- **C.** Identical
- **D.** disable turns off autostart; mask `/dev/null` blocks manual start

**9.** `[L5 · CompTIA-Sec+]` A junior sysadmin copies `id_ed25519` (private key) onto a remote server's `authorized_keys`. Fix!

- **A.** Enable root SSH
- **B.** Delete private key from server, rotate keys, push ONLY `.pub`
- **C.** chmod 777 private key
- **D.** Keep private key there

**10.** `[L5 · RHCSA]` Why prefer `dnf update --security` or regular repo patching over downloading random `.rpm` binaries?

- **A.** Repos skip kernel fixes
- **B.** Repos verify GPG package signatures and resolve dependencies cleanly
- **C.** dnf disables SELinux
- **D.** Random RPMs are faster

**11.** `[L5 · CompTIA-Sec+]` What is wrong with assigning `ALL=(ALL) NOPASSWD: ALL` to every developer in `/etc/sudoers`?

- **A.** Syntax error in visudo
- **B.** Breaks SSH keys
- **C.** Violates least privilege and removes password re-auth if shell is hijacked
- **D.** Blocks `top`

**12.** `[L4 · RHCSA]` Diagnose why `ssh -i ~/.ssh/id_ed25519 ops@10.0.1.5` prompts for password after `chmod 777 ~/.ssh`.

- **A.** Port 22 closed
- **B.** Key algorithm invalid
- **C.** DNS failed
- **D.** Server ignores key because `~/.ssh` is world-writable (`StrictModes`)

**13.** `[L3 · RHCSA]` Recommend `nmcli` steps to switch DHCP NIC `eth0` to static `10.10.1.20/24` with GW `10.10.1.1`.

- **A.** rm /etc/hosts
- **B.** nmcli con mod eth0 ipv4.method manual ipv4.addresses 10.10.1.20/24
- **C.** ping 10.10.1.1
- **D.** ifconfig down

**14.** `[L5 · Roadmap-Cyber]` Critique running a noisy cryptominer detection check solely via `ps aux | grep` without verifying systemd.

- **A.** ps cannot show PIDs
- **B.** kill -9 deletes systemd
- **C.** systemd slows CPU
- **D.** Malware can respawn via a hidden systemd unit/timer seconds after `kill -9`

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L4 | `Cert: RHCSA` | Identity | Field 3 (UID=0) gives full root privileges regardless of name. |
| **Q2** | **B** | L3 | `Cert: RHCSA` | RH124 U10 | Tests config syntax before restarting sshd. |
| **Q3** | **A** | L3 | `Cert: Shell-Bash` | Text | Filters rows where column 7 does not end in nologin or false. |
| **Q4** | **B** | L4 | `Cert: RHCSA` | RH124 U6 | `usermod -G` overwrites supplementary groups unless `-aG` is used. |
| **Q5** | **C** | L4 | `Cert: Shell-Bash` | Monitoring | Load average exceeding physical core count indicates queued tasks. |
| **Q6** | **D** | L4 | `Cert: CompTIA-Sec+` | Hardening | SSH hardening demands key-only auth and low retry thresholds. |
| **Q7** | **C** | L3 | `Cert: RHCSA` | RH124 U6 | `usermod -L` (or `passwd -l`) locks credentials while preserving evidence/files. |
| **Q8** | **D** | L3 | `Cert: RHCSA` | RH124 U9 | Masking completely prevents accidental or socket-activated startup. |
| **Q9** | **B** | L5 | `Cert: CompTIA-Sec+` | Key Hygiene | Never upload private SSH keys to remote servers; only `.pub` belongs in authorized_keys. |
| **Q10** | **B** | L5 | `Cert: RHCSA` | RH124 U12 | Signed repositories prevent supply-chain tampering. |
| **Q11** | **C** | L5 | `Cert: CompTIA-Sec+` | Privilege | Any compromised user process gains silent passwordless root immediately. |
| **Q12** | **D** | L4 | `Cert: RHCSA` | RH124 U10 | OpenSSH refuses private/authorized keys inside overly permissive directories. |
| **Q13** | **B** | L3 | `Cert: RHCSA` | RH124 U11 | Persists NetworkManager settings cleanly across reboots. |
| **Q14** | **D** | L5 | `Cert: Roadmap-Cyber` | Incident Triage | Always inspect parent PID and systemd units before terminating persistent processes. |
