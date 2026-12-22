# Chapter 6: Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** RH124 (U13, U15) + RH134 (U2–14) -> RHCSA EX200 · shell-bash.pdf Task Scheduling & Compression

## Opening Case & Architecture

An engineer moves a custom HTML directory from `/home/dev/site` to `/var/www/html`, opens port 443, and still hits `403 Forbidden`—then reboots the server and discovers `journalctl` wiped every trace of what happened! Today you conquer `cron`/timers, `journald`/NTP forensics, storage/NFS, boot recovery, SELinux contexts, `firewalld`, and rootless containers.

:::meme
**Clown Makeup Meme — SELinux Edition**  
- *Broken Approach:* Running `setenforce 0` permanently in production because SELinux blocked a mislabeled file.  
- *Engineering Standard:* Checking `audit.log` AVC denials, fixing labels with `restorecon -Rv /var/www/html` or `semanage fcontext`, and keeping `Enforcing` ON.
:::

## Lessons Overview

- **6.1 — Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`:** Schedule 5-field cron jobs and systemd timers, archive/sync files securely (`tar`/`scp`/`rsync`), and tune workloads via `tuned-adm`.
- **6.2 — Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair:** Configure persistent journald + chrony NTP sync, partition/swap/Stratis/VDO/NFS mounts, and recover failed boots/fstab/root passwords.
- **6.3 — SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers:** Manage SELinux modes/contexts/booleans/port labels, enforce `firewalld` zones, automate installs with Kickstart, and deploy rootless Podman containers.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Write the command that restores default SELinux contexts recursively on `/var/www/html`: `____________________`.
2. Which directory must exist (with `Storage=auto`) to make `systemd-journald` logs survive across reboots? (`________________`)
3. Write a 5-field `crontab` expression running at `02:15` every Monday through Friday (`______________`).
4. **Trace/Refactor:** Given `tar -czf backup.tar.gz /etc/ssh`, explain every flag (`-c`, `-z`, `-f`) and write the exact matching extraction + inspection (`-tzf`) commands.
5. **Proof/Rationale:** Write a 2-column explanation proving why SELinux **Mandatory Access Control (MAC)** blocks a compromised Nginx worker from reading `/etc/shadow` even if POSIX permissions were accidentally misconfigured.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Disabling SELinux Permanently (`setenforce 0`):** `echo 'SELINUX=disabled' > /etc/selinux/config` — Disabling SELinux strips Mandatory Access Control across the whole kernel; fix labels (`restorecon`) or booleans (`setsebool -P`) while staying `Enforcing`.
2. **Tier 2 — Forgetting `--permanent` in `firewall-cmd`:** `firewall-cmd --zone=public --add-service=https  # works now, vanishes after reboot!` — Runtime rules disappear on reboot unless you add `--permanent` and run `firewall-cmd --reload`.
3. **Tier 3 — Unsynchronized Clocks & Volatile Journald Breaking Forensics:** `chronyd stopped + no /var/log/journal directory` — Reboots erase volatile `/run/log/journal` logs and skewed clocks scramble SIEM incident timelines across servers.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `SELinux Enforcing vs Permissive vs Disabled` | Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. | `RHCSA` |
| ``restorecon -Rv /var/www/html`` | Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!). | `RHCSA` |
| `Why `mv` Breaks SELinux While `cp` Works` | `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`). | `RHCSA` |
| ``setsebool -P httpd_can_network_connect on`` | Toggles runtime SELinux boolean persistently (`-P`) without disabling Enforcing policy. | `RHCSA` |
| ``semanage port -a -t http_port_t -p tcp 8443`` | Permits `httpd_t` processes to bind custom TCP port 8443 under SELinux port labeling. | `RHCSA` |
| ``firewall-cmd --permanent --add-service=https`` | Writes rule to persistent firewalld zone config; requires `--reload` to take effect. | `RHCSA` |
| `Persistent `journald` Path` | Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots. | `RHCSA` |
| ``chronyd` / `chronyc tracking`` | Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. | `RHCSA` |
| `5-Field `crontab` Order` | `minute (0-59)  hour (0-23)  day-of-month (1-31)  month (1-12)  day-of-week (0-7)`. | `Shell-Bash` |
| ``at` vs `cron` vs `systemd.timer`` | `at` runs one future job once; `cron` repeats on minute schedule; `systemd.timer` ties cleanly into systemd logs/deps. | `RHCSA` |
| ``tar -czf` vs `tar -xzf` vs `tar -tzf`` | `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename. | `Shell-Bash` |
| ``rsync -avz` Advantage` | Transfers only changed delta blocks incrementally over SSH while preserving attributes. | `Shell-Bash` |
| ``/etc/fstab` UUID Safety` | Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly. | `RHCSA` |
| ``mount -a` Validation Before Reboot` | Tests `/etc/fstab` immediately; catches typos before they drop the server into emergency boot mode. | `RHCSA` |
| ``autofs` Automounter Benefit` | Mounts NFS exports on demand and unmounts idle shares automatically, preventing stale hang on boot. | `RHCSA` |
| `Stratis vs VDO` | Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage. | `RHCSA` |
| ``tuned-adm active`` | Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`). | `RHCSA` |
| ``rd.break` Boot Target Recovery` | Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`. | `RHCSA` |
| ``touch /.autorelabel` Importance` | Forces SELinux relabeling of `/etc/shadow` after resetting root password in `rd.break` rescue mode. | `RHCSA` |
| `Kickstart (`ks.cfg`) Automation` | Unattended declarative file automating RHEL partitions, packages, users, and post-install hardening. | `RHCSA` |
| `Rootless Containers (`podman`)` | Runs OCI containers under unprivileged user namespaces without requiring a root daemon. | `RHCSA` |
| `Container Bind Mount `:Z` Option` | Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`). | `RHCSA` |
| ``journalctl -u sshd -p err..alert`` | Queries structured systemd logs filtered by service unit and severity priority. | `RHCSA` |
| `Swap Space Role` | Dedicated partition/file backing anonymous inactive memory pages when physical RAM fills. | `RHCSA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 06 Chapter](../../../06-Linux-Automation-Logs-SELinux-and-Containers/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-06/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 06 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Write the command that restores default SELinux contexts recursively on `/var/www/html`: `____________________`.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Disabling SELinux Permanently (`setenforce 0`)` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `A` (L1, `RHCSA`) — Enforcing enforces MAC policy.
- **Q2:** `A` (L1, `RHCSA`) — getenforce prints Enforcing, Permissive, or Disabled.
- **Q3:** `B` (L1, `RHCSA`) — `-Z` shows SELinux contexts.
- **Q4:** `B` (L1, `RHCSA`) — firewalld manages dynamic firewall zones.
- **Q5:** `B` (L1, `RHCSA`) — /etc/fstab defines boot mounts.
- Full 50-question key: `06-Linux-Automation-Logs-SELinux-and-Containers/quizzes/unit-test-50-answer-key.md`.
:::
