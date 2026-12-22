# Unit 06 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Linux Automation, Logging, Storage, SELinux, Firewalld & Containers.

---

**1.** `[L3 · Shell-Bash]` Validate `15 2 * * 1-5` vs `65 2 * * *`. Which passes `validate_cron_expression` and why?

- **A.** Second passes
- **B.** Both pass
- **C.** First passes; second fails because minute 65 > 59
- **D.** Both fail

**2.** `[L4 · RHCSA]` An engineer moves `/home/dev/index.html` via `mv` to `/var/www/html` and Nginx returns 403 Forbidden. Root cause & fix?

- **A.** Run `setenforce 0`
- **B.** SELinux kept `user_home_t`; fix with `restorecon -Rv /var/www/html`
- **C.** Reboot
- **D.** chmod 777 /var/www

**3.** `[L4 · RHCSA]` `firewall-cmd --add-port=8080/tcp` worked Friday, then vanished after Sunday reboot! Why?

- **A.** NTP drifted
- **B.** SELinux deleted port
- **C.** Swap ran out
- **D.** Omitted `--permanent` flag

**4.** `[L4 · RHCSA]` Why must you run `touch /.autorelabel` before exiting `rd.break` after resetting root's password?

- **A.** Updates GRUB
- **B.** Clears journald
- **C.** Editing `/etc/shadow` drops its `shadow_t` SELinux context cleanly
- **D.** Formats swap

**5.** `[L4 · RHCSA]` Nginx fails to bind TCP port `8443` under SELinux Enforcing even after `firewall-cmd --add-port=8443/tcp`. Next step?

- **A.** chmod 777 /etc
- **B.** Disable firewalld
- **C.** Uninstall Nginx
- **D.** semanage port -a -t http_port_t -p tcp 8443

**6.** `[L3 · Roadmap-Cyber]` In `detect_ntp_and_auth_anomalies`, rows show timestamps `100, 102, 99`. What defect triggers?

- **A.** ntp_skew_detected=True
- **B.** brute_force_ips
- **C.** Disk failure
- **D.** Zero errors

**7.** `[L4 · RHCSA]` Host dir `/srv/data` (`chmod 755`) gets Permission denied in rootless Podman. Fix?

- **A.** Set `SELINUX=disabled`
- **B.** Delete firewall
- **C.** Run container as root
- **D.** Append `:Z` (`-v /srv/data:/data:Z`) to relabel container SELinux

**8.** `[L4 · RHCSA]` A server fails to boot and drops to emergency shell after editing `/etc/fstab` with `/dev/sdb1`. Best fix?

- **A.** Delete `/etc/fstab`
- **B.** Disable NTP
- **C.** Format disk
- **D.** Use persistent `UUID=` from `blkid` in fstab, test with `mount -a`

**9.** `[L3 · RHCSA]` Why does `audit_selinux_and_firewall('Permissive', ..., ['443/tcp'], '443/tcp')` fail?

- **A.** Wrong file context
- **B.** Port 443 closed
- **C.** Cron broken
- **D.** Permissive logs without enforcing Mandatory Access Control containment

**10.** `[L3 · Shell-Bash]` What does `tar -tzf logs.tar.gz | wc -l` output?

- **A.** Counts CPU cores
- **B.** Compresses twice
- **C.** Archive entry count without extracting files to disk
- **D.** Deletes archive

**11.** `[L5 · Shell-Bash]` Evaluate replacing `scp` of a 50 GB backup directory with `rsync -avz --delete` over SSH.

- **A.** Disables SSH encryption
- **B.** Deletes source files
- **C.** Copies only changed byte deltas and preserves permissions rapidly
- **D.** Breaks symlinks

**12.** `[L5 · CompTIA-Sec+]` Defend why disabling SELinux to 'get an app running fast' violates Defense in Depth.

- **A.** Leaves kernel unprotected if an exposed web/network daemon suffers RCE
- **B.** Fixes firewalld
- **C.** Makes disks faster
- **D.** Required by cron

**13.** `[L5 · CompTIA-Sec+]` Which forensic failure occurs if a multi-server fleet ignores `chronyd` NTP synchronization?

- **A.** Filesystems corrupt
- **B.** Cross-host firewall, SSH, and DB forensic timestamps won't align
- **C.** RAM shrinks
- **D.** Cron runs twice

**14.** `[L5 · RHCSA]` Recommend how a team should package and mount shared NFSv4 exports on RHEL clients reliably.

- **A.** Use FTP
- **B.** Copy manually
- **C.** Use `autofs` maps with NFSv4 to mount on demand cleanly
- **D.** Hard-mount NFS in fstab without `_netdev`

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L3 | `Cert: Shell-Bash` | Scheduling | Cron minute valid range is strictly 0..59. |
| **Q2** | **B** | L4 | `Cert: RHCSA` | RH134 U6 | Moving files preserves old SELinux contexts; `restorecon` reapplies web directory policy. |
| **Q3** | **D** | L4 | `Cert: RHCSA` | RH134 U11 | Runtime-only firewall rules do not survive reboots. |
| **Q4** | **C** | L4 | `Cert: RHCSA` | RH134 U10 | Without relabeling, SELinux Enforcing blocks `sshd`/`login` reading unlabeled `/etc/shadow`. |
| **Q5** | **D** | L4 | `Cert: RHCSA` | RH134 U11 | Both firewalld AND SELinux port types must permit non-standard service ports. |
| **Q6** | **A** | L3 | `Cert: Roadmap-Cyber` | Forensics | Non-monotonic clock jumps break forensic event ordering. |
| **Q7** | **D** | L4 | `Cert: RHCSA` | RH134 U13 | `:Z` relabels host directories with `container_file_t` cleanly. |
| **Q8** | **D** | L4 | `Cert: RHCSA` | RH134 U10 | Device names shift across reboots; UUIDs stay invariant. |
| **Q9** | **D** | L3 | `Cert: RHCSA` | Domain: Lab | Production baseline mandates SELinux `Enforcing`. |
| **Q10** | **C** | L3 | `Cert: Shell-Bash` | Archiving | `-t` safely lists contents before extraction. |
| **Q11** | **C** | L5 | `Cert: Shell-Bash` | Ops | Incremental delta transfers cut nightly backup windows dramatically. |
| **Q12** | **A** | L5 | `Cert: CompTIA-Sec+` | MAC | SELinux confines exploited daemons (`httpd_t`) from reading secrets or pivoting. |
| **Q13** | **B** | L5 | `Cert: CompTIA-Sec+` | Forensics | Accurate UTC timestamps are mandatory for timeline reconstruction. |
| **Q14** | **C** | L5 | `Cert: RHCSA` | RH134 U9 | autofs prevents boot deadlocks when remote NAS hosts reboot. |
