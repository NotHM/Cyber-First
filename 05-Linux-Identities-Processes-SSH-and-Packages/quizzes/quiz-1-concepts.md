# Unit 05 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Linux Identities, Processes, Services, OpenSSH & Packages.

---

**1.** `[L1 · RHCSA]` Which file stores salted Linux password hashes accessible only to root?

- **A.** /etc/passwd
- **B.** /etc/shadow
- **C.** /etc/group
- **D.** /etc/skel

**2.** `[L1 · RHCSA]` Which command adds user `ops` to `wheel` without overwriting existing groups?

- **A.** chown wheel ops
- **B.** usermod -G wheel ops
- **C.** groupadd ops
- **D.** usermod -aG wheel ops

**3.** `[L1 · RHCSA]` Which SSH algorithm is preferred over legacy RSA-1024 for new keypairs?

- **A.** Ed25519
- **B.** DSA
- **C.** RC4
- **D.** DES

**4.** `[L1 · RHCSA]` Which command enables AND immediately starts `nginx.service` under systemd?

- **A.** systemctl start nginx
- **B.** systemctl mask nginx
- **C.** systemctl enable --now nginx
- **D.** systemctl reload nginx

**5.** `[L2 · RHCSA]` Why should `/etc/sudoers` ALWAYS be edited using `visudo`?

- **A.** Runs syntax checks before saving to prevent lockout
- **B.** Encrypts /etc/sudoers
- **C.** Deletes root password
- **D.** Restarts sshd

**6.** `[L1 · RHCSA]` Which signal requests graceful process shutdown before resorting to SIGKILL (-9)?

- **A.** SIGSTOP (19)
- **B.** SIGINT (2)
- **C.** SIGHUP (1)
- **D.** SIGTERM (15)

**7.** `[L1 · RHCSA]` Which NetworkManager CLI tool configures persistent NIC IPs on RHEL?

- **A.** nmcli
- **B.** tracert
- **C.** ipconfig
- **D.** arp

**8.** `[L1 · Shell-Bash]` What does `df -h` measure?

- **A.** CPU clock speed
- **B.** Directory line counts
- **C.** Open TCP sockets
- **D.** Mounted filesystem disk usage and free space

**9.** `[L1 · RHCSA]` Which shell blocks interactive SSH/console logins for service accounts?

- **A.** /bin/zsh
- **B.** /bin/bash
- **C.** /bin/sh
- **D.** /sbin/nologin

**10.** `[L2 · CompTIA-Sec+]` Why disable direct `PermitRootLogin` in OpenSSH?

- **A.** Increases SSH speed
- **B.** Forces named user attribution via sudo and stops brute-force on 'root'
- **C.** Breaks SCP
- **D.** Disables port 22

**11.** `[L2 · Shell-Bash]` Which command keeps a background script running after you close your SSH terminal?

- **A.** fg
- **B.** nohup cmd &
- **C.** kill -9
- **D.** exit

**12.** `[L1 · RHCSA]` Which package tool installs RPM packages and resolves repository dependencies on RHEL?

- **A.** dpkg
- **B.** brew
- **C.** apt-get
- **D.** dnf

**13.** `[L1 · RHCSA]` What permission mode must `~/.ssh/authorized_keys` have for strict SSH key login?

- **A.** 0644
- **B.** 0600
- **C.** 0444
- **D.** 0777

**14.** `[L2 · RHCSA]` Which command checks installed RPM file integrity against package checksums?

- **A.** uptime
- **B.** systemctl status
- **C.** dnf list pkg
- **D.** rpm -V pkg

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: RHCSA` | RH124 U6 | /etc/shadow isolates password hashes from general users. |
| **Q2** | **D** | L1 | `Cert: RHCSA` | RH124 U6 | Always include `-a` (append) with `-G`. |
| **Q3** | **A** | L1 | `Cert: RHCSA` | RH124 U10 | Ed25519 delivers strong security with tiny fast keys. |
| **Q4** | **C** | L1 | `Cert: RHCSA` | RH124 U9 | `enable --now` activates both boot persistence and runtime. |
| **Q5** | **A** | L2 | `Cert: RHCSA` | RH124 U6 | visudo locks the file and prevents broken sudo syntax. |
| **Q6** | **D** | L1 | `Cert: RHCSA` | RH124 U8 | Signal 15 lets daemons flush logs and release ports cleanly. |
| **Q7** | **A** | L1 | `Cert: RHCSA` | RH124 U11 | nmcli manages NetworkManager profiles persistently. |
| **Q8** | **D** | L1 | `Cert: Shell-Bash` | Monitoring | df reports filesystem-level free space. |
| **Q9** | **D** | L1 | `Cert: RHCSA` | RH124 U6 | /sbin/nologin exits cleanly for daemon accounts. |
| **Q10** | **B** | L2 | `Cert: CompTIA-Sec+` | Hardening | Audits tie every privileged action to a specific operator. |
| **Q11** | **B** | L2 | `Cert: Shell-Bash` | Processes | nohup ignores SIGHUP signals when a session disconnects. |
| **Q12** | **D** | L1 | `Cert: RHCSA` | RH124 U12 | dnf (successor to yum) manages RPM repositories. |
| **Q13** | **B** | L1 | `Cert: RHCSA` | RH124 U10 | StrictModes requires user-only write/read (`0600`). |
| **Q14** | **D** | L2 | `Cert: RHCSA` | RH124 U12 | rpm -V verifies size, mode, and digest of packaged files. |
