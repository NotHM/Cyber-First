# Unit 06 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Linux Automation, Logging, Storage, SELinux, Firewalld & Containers.

---

**1.** `[L1 · RHCSA]` Which command repairs SELinux file labels recursively to policy defaults?

- **A.** iptables -F
- **B.** setenforce 0
- **C.** chmod -R 755
- **D.** restorecon -Rv

**2.** `[L1 · RHCSA]` Where are persistent `systemd-journald` binary logs stored across reboots?

- **A.** /tmp/journal
- **B.** /var/log/journal
- **C.** /proc/journal
- **D.** /etc/journal

**3.** `[L1 · RHCSA]` Which daemon keeps Linux server clocks synchronized via NTP?

- **A.** httpd
- **B.** sshd
- **C.** cupsd
- **D.** chronyd

**4.** `[L1 · Shell-Bash]` Which `tar` flag compresses/decompresses archives using gzip?

- **A.** -J
- **B.** -z
- **C.** -j
- **D.** -t

**5.** `[L2 · RHCSA]` What does `firewall-cmd --reload` do after adding a `--permanent` port?

- **A.** Applies saved permanent configuration into active runtime rules
- **B.** Erases all rules
- **C.** Reboots host
- **D.** Disables SELinux

**6.** `[L2 · RHCSA]` Which command tests `/etc/fstab` entries immediately without rebooting?

- **A.** blkid
- **B.** lsblk
- **C.** fsck -y
- **D.** mount -a

**7.** `[L1 · Shell-Bash]` Which tool schedules a ONE-TIME shell command at a future timestamp?

- **A.** cron
- **B.** at
- **C.** tar
- **D.** nice

**8.** `[L1 · Shell-Bash]` In `15 2 * * 1-5`, which field holds `1-5` (Mon-Fri)?

- **A.** Hour
- **B.** Day of Month
- **C.** Day of Week
- **D.** Minute

**9.** `[L2 · RHCSA]` Why run Podman containers rootless instead of as UID 0?

- **A.** Skips storage
- **B.** Container escapes land in unprivileged user namespace instead of host root
- **C.** Runs faster only
- **D.** Disables TCP

**10.** `[L1 · RHCSA]` Which SELinux mode logs AVC policy denials WITHOUT blocking operations?

- **A.** Enforcing
- **B.** Disabled
- **C.** Targeted
- **D.** Permissive

**11.** `[L2 · RHCSA]` What happens to volatile `/run/log/journal` logs when a server restarts?

- **A.** Copied to /etc
- **B.** Uploaded to cloud
- **C.** Cleared completely from RAM
- **D.** Encrypted by swap

**12.** `[L2 · Shell-Bash]` Which command transfers only changed file blocks incrementally over SSH?

- **A.** chmod
- **B.** rsync -avz
- **C.** tar -cf
- **D.** cp

**13.** `[L1 · RHCSA]` Which file defines unattended automated RHEL installation partitions and packages?

- **A.** sshd_config
- **B.** Kickstart (`ks.cfg`)
- **C.** fstab
- **D.** crontab

**14.** `[L1 · RHCSA]` What is the purpose of `tuned-adm` on RHEL servers?

- **A.** Edits cron
- **B.** Scans ports
- **C.** Applies holistic kernel/CPU/I/O performance tuning profiles
- **D.** Monitors Wi-Fi

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: RHCSA` | RH134 U6 | restorecon restores official default SELinux contexts. |
| **Q2** | **B** | L1 | `Cert: RHCSA` | RH134 U3 | Creating /var/log/journal switches journald from volatile /run to disk. |
| **Q3** | **D** | L1 | `Cert: RHCSA` | RH134 U3 | chronyd implements Network Time Protocol sync on RHEL. |
| **Q4** | **B** | L1 | `Cert: Shell-Bash` | Compression | -z=gzip, -j=bzip2, -J=xz. |
| **Q5** | **A** | L2 | `Cert: RHCSA` | RH134 U11 | Reload activates permanent firewalld changes without dropping existing connections. |
| **Q6** | **D** | L2 | `Cert: RHCSA` | RH134 U7 | mount -a verifies mount syntax and targets immediately. |
| **Q7** | **B** | L1 | `Cert: Shell-Bash` | Scheduling | `at` schedules single-shot future jobs; `cron` repeats. |
| **Q8** | **C** | L1 | `Cert: Shell-Bash` | Scheduling | Field order: min, hour, dom, mon, dow. |
| **Q9** | **B** | L2 | `Cert: RHCSA` | RH134 U13 | Rootless containers shrink host privilege escalation risk dramatically. |
| **Q10** | **D** | L1 | `Cert: RHCSA` | RH134 U6 | Permissive aids troubleshooting without silently leaving policy permanently off. |
| **Q11** | **C** | L2 | `Cert: RHCSA` | RH134 U3 | /run lives in tmpfs RAM and vanishes on reboot. |
| **Q12** | **B** | L2 | `Cert: Shell-Bash` | File Transfer | rsync delta sync saves bandwidth over SSH. |
| **Q13** | **B** | L1 | `Cert: RHCSA` | RH134 U12 | Kickstart automates reproducible RHEL provisioning. |
| **Q14** | **C** | L1 | `Cert: RHCSA` | RH134 U5 | tuned manages dynamic system performance profiles. |
