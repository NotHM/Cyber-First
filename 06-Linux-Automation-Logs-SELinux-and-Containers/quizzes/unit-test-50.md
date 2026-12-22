# Unit 06 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · RHCSA]` Which SELinux mode actively blocks policy violations and logs AVC denials?

- **A.** Enforcing
- **B.** Permissive
- **C.** Passive
- **D.** Disabled

**2.** `[L1 · RHCSA]` Which command views current SELinux enforcement status?

- **A.** getenforce
- **B.** setenforce
- **C.** systemctl
- **D.** chmod

**3.** `[L1 · RHCSA]` Which command views SELinux security labels on files?

- **A.** df -h
- **B.** ls -Z
- **C.** ls -i
- **D.** ps -ef

**4.** `[L1 · RHCSA]` Which firewall management tool is default on modern Red Hat Enterprise Linux?

- **A.** ufw
- **B.** firewalld (`firewall-cmd`)
- **C.** ipfw
- **D.** Windows Defender

**5.** `[L1 · RHCSA]` Which file configures persistent filesystem mounts at Linux boot?

- **A.** /etc/hosts
- **B.** /etc/fstab
- **C.** /etc/exports
- **D.** /etc/passwd

**6.** `[L1 · Shell-Bash]` Which command edits the current user's repeating cron schedule?

- **A.** atq
- **B.** tar -cf
- **C.** crontab -e
- **D.** systemctl list

**7.** `[L1 · RHCSA]` Which command displays systemd journal log entries?

- **A.** dmesg only
- **B.** top
- **C.** syslogd
- **D.** journalctl

**8.** `[L1 · RHCSA]` Which daemon synchronizes system clocks over NTP on RHEL?

- **A.** autofs
- **B.** chronyd
- **C.** tuned
- **D.** ntpd-legacy

**9.** `[L1 · RHCSA]` Which container CLI manages rootless OCI containers natively on RHEL?

- **A.** podman
- **B.** fdisk
- **C.** VirtualBox
- **D.** chronyc

**10.** `[L1 · RHCSA]` Which protocol shares Linux directories across a network for mounting?

- **A.** DNS
- **B.** NFS (Network File System)
- **C.** ICMP
- **D.** SMB/HTTP

**11.** `[L2 · RHCSA]` Contrast Discretionary Access Control (`chmod`) vs Mandatory Access Control (`SELinux`).

- **A.** DAC trusts file owners; MAC enforces kernel SELinux labels globally
- **B.** DAC works only on Windows
- **C.** Identical
- **D.** MAC is weaker than chmod

**12.** `[L2 · RHCSA]` Why do SELinux `httpd_t` processes fail to read `user_home_t` files even with `chmod 644`?

- **A.** HTTP blocks TCP
- **B.** SELinux type enforcement blocks mismatched domain-to-file-type transitions
- **C.** chmod 644 hides files
- **D.** Journald deletes labels

**13.** `[L2 · Shell-Bash]` Contrast `tar -czf` and `tar -cJf`.

- **A.** `-J` deletes originals
- **B.** Both use zip
- **C.** `-z` uses gzip compression; `-J` uses higher-ratio xz compression
- **D.** Identical

**14.** `[L2 · RHCSA]` How do `systemd` timers improve over classic `cron`?

- **A.** Cron cannot run scripts
- **B.** Timers skip permissions
- **C.** Integrates journald logs, unit ordering, and `Persistent=true` runs
- **D.** Timers lack schedules

**15.** `[L2 · RHCSA]` Why configure persistent `/var/log/journal` before troubleshooting intermittent crashes?

- **A.** Replaces backups
- **B.** Journald encrypts RAM
- **C.** Saves CPU
- **D.** Volatile logs in `/run` disappear on crash/reboot, hiding root cause

**16.** `[L2 · RHCSA]` Explain why VDO (Virtual Data Optimizer) saves storage space.

- **A.** Performs inline zero-block elimination, deduplication, and compression
- **B.** Formats FAT32
- **C.** Stripes RAID 0
- **D.** Deletes old users

**17.** `[L2 · Shell-Bash]` Contrast `at` and `cron` scheduling.

- **A.** at repeats hourly
- **B.** cron runs once
- **C.** `at` runs once at a scheduled time; `cron` runs on recurring cycles
- **D.** Identical

**18.** `[L2 · RHCSA]` Why use `autofs` instead of static `/etc/fstab` entries for optional user NFS home shares?

- **A.** Bypasses network security
- **B.** Mounts shares dynamically on use without hanging offline reboots
- **C.** Increases RAM
- **D.** Formats ext4

**19.** `[L2 · RHCSA]` Explain what Kickstart (`ks.cfg`) + Cockpit VM installs enable for server fleets.

- **A.** Replaces Linux kernel
- **B.** Manual click installs
- **C.** Reproducible zero-touch hardened provisioning across dozens of hosts
- **D.** Disables firewalls

**20.** `[L2 · RHCSA]` Why must `/etc/fstab` NFS mounts or non-critical volumes avoid hanging emergency boot?

- **A.** Remove swap
- **B.** Set chmod 777
- **C.** Disable systemd
- **D.** Add `nofail`/`_netdev` or use `autofs` so missing shares won't stall

**21.** `[L3 · Shell-Bash]` Which cron line executes `/usr/local/bin/audit.sh` every day at `03:30`?

- **A.** 30 3 * * *
- **B.** 3 30 * * *
- **C.** * * 30 3 *
- **D.** 30 * 3 * *

**22.** `[L3 · RHCSA]` Which command opens HTTPS (`443/tcp`) permanently in `public` zone and reloads firewalld?

- **A.** ufw disable
- **B.** firewall-cmd --permanent --add-service=https && firewall-cmd --reload
- **C.** iptables -A INPUT -j ACCEPT
- **D.** setenforce 0

**23.** `[L3 · RHCSA]` Which command allows Apache (`httpd`) to initiate outbound DB network connections under SELinux?

- **A.** setsebool -P httpd_can_network_connect on
- **B.** chmod 777 /var/www
- **C.** setenforce 0
- **D.** restorecon /etc

**24.** `[L3 · RHCSA]` Which `journalctl` query shows `sshd` errors from the last 2 hours?

- **A.** journalctl -u sshd -p err --since '2 hours ago'
- **B.** cat /var/log/journal
- **C.** tail -n 1 /etc/passwd
- **D.** ls -la /var/log

**25.** `[L3 · RHCSA]` Which command lists active block devices, partitions, and mountpoints cleanly?

- **A.** chronyc
- **B.** free -m
- **C.** uptime
- **D.** lsblk -f

**26.** `[L3 · Shell-Bash]` Which command creates a gzipped tar archive `/tmp/etc_ssh.tgz` of `/etc/ssh`?

- **A.** tar -czf /tmp/etc_ssh.tgz /etc/ssh
- **B.** zip -d /etc/ssh
- **C.** tar -xzf /tmp/etc_ssh.tgz
- **D.** rm -rf /etc/ssh

**27.** `[L3 · RHCSA]` Which command checks current `chrony` NTP synchronization sources?

- **A.** date -s 1999
- **B.** ping ntp
- **C.** chronyc sources -v
- **D.** timedatectl off

**28.** `[L3 · RHCSA]` Which command switches a running RHEL system temporarily to `multi-user.target` (no GUI)?

- **A.** systemctl enable sshd
- **B.** systemctl isolate multi-user.target
- **C.** reboot
- **D.** startx

**29.** `[L3 · Shell-Bash]` In `validate_cron_expression`, why is `*/15 * * * *` valid?

- **A.** Step 15 exceeds 12
- **B.** Missing month
- **C.** Runs every 15 minutes (`0, 15, 30, 45`) cleanly inside 0..59
- **D.** Syntax error

**30.** `[L3 · RHCSA]` Which command enables persistent `systemd` management of a rootless container?

- **A.** loginctl enable-linger $USER
- **B.** chmod 4777 podman
- **C.** kill -9 1
- **D.** setenforce 0

**31.** `[L4 · RHCSA]` A file copied via `cp` works in `/var/www/html`, while a file moved via `mv` gets blocked by SELinux. Why?

- **A.** mv encrypts files
- **B.** mv changes owner to root
- **C.** `mv` retains old `user_home_t` label; `cp` inherits target dir type
- **D.** cp disables SELinux

**32.** `[L4 · RHCSA]` `audit.log` shows `AVC denied {read} comm=httpd scontext=httpd_t tcontext=shadow_t`. Interpret!

- **A.** Firewall blocked DNS
- **B.** Disable SELinux immediately
- **C.** Web server needs chmod 777
- **D.** Web worker tried reading `/etc/shadow` and SELinux blocked access!

**33.** `[L4 · RHCSA]` A server boots to maintenance mode complaining `Timed out waiting for device /dev/disk/by-uuid/...`. Diagnose!

- **A.** SSH key expired
- **B.** Firewall blocked port 80
- **C.** UUID in `/etc/fstab` doesn't match `blkid` or disk failed
- **D.** Cron job crashed

**34.** `[L4 · Shell-Bash]` A cron job at 2 AM fails `command not found` for a custom binary working interactively. Why?

- **A.** Cron forbids Bash
- **B.** SELinux blocks cron
- **C.** NTP drifted
- **D.** Cron uses minimal `PATH=/usr/bin:/bin`, ignoring `.bashrc`

**35.** `[L4 · Roadmap-Cyber]` Why does `detect_ntp_and_auth_anomalies` flag decreasing timestamps `102 -> 99` as high risk?

- **A.** Normal DST change
- **B.** Disk full
- **C.** Python float bug
- **D.** Signals NTP failure or adversarial log timestamp manipulation

**36.** `[L4 · RHCSA]` An admin removes a service from firewalld with `--remove-service=http` WITHOUT `--permanent`. Reboot happens. Risk?

- **A.** Port 80 re-opens on reboot because `--permanent` still permits it!
- **B.** SSH deletes
- **C.** SELinux disables
- **D.** Cron stops

**37.** `[L4 · RHCSA]` Why did changing `Root` password via `rd.break` lock all normal SSH logins after reboot?

- **A.** Forgot firewalld
- **B.** Cron stopped
- **C.** Forgot `touch /.autorelabel` leaving `/etc/shadow` mislabeled
- **D.** Swap deleted

**38.** `[L4 · Shell-Bash]` Analyze `0 0 31 2 * /bin/backup.sh`. When will this cron job execute?

- **A.** Every midnight
- **B.** Never (February has no 31st day!)
- **C.** Every February 28
- **D.** Every Sunday

**39.** `[L4 · CompTIA-Sec+]` A container mounts `-v /etc:/host_etc:rw` inside an untrusted web container. Severity?

- **A.** Low risk
- **B.** Safe if rootless
- **C.** CRITICAL: exposes host `/etc/shadow` and configs to container breakout
- **D.** Safe with cron

**40.** `[L4 · RHCSA]` Why verify `firewall-cmd --list-all` after every change rather than trusting memory?

- **A.** Tunes CPU
- **B.** Rotates SSH keys
- **C.** Clears journald
- **D.** Audits active zone, interfaces, open ports, and rich firewall rules

**41.** `[L5 · RHCSA]` Architect a resilient, auditable RHEL web host stack from boot to container.

- **A.** Disable SELinux + open firewall + run Docker as root + volatile logs
- **B.** Use Telnet + cron in `/tmp`
- **C.** Skip backups
- **D.** Secure Boot, chrony, persistent journald, Enforcing, firewalld, `:Z`

**42.** `[L5 · CompTIA-Sec+]` Defend keeping SELinux `Enforcing` even when troubleshooting unfamiliar custom web apps.

- **A.** Always set `SELINUX=disabled`
- **B.** Delete audit.log
- **C.** Inspect `ausearch -m AVC` and fix labels/booleans cleanly
- **D.** Run web app as root

**43.** `[L5 · RHCSA]` Evaluate moving legacy cron tar scripts into `systemd` services + timers with `OnCalendar=`.

- **A.** Systemd cannot run Bash
- **B.** Adds journald logging, cgroup limits, ordering, and `Persistent=true`
- **C.** Cron is always newer
- **D.** Timers lack permissions

**44.** `[L5 · CompTIA-Sec+]` A company wants remote syslog forwarding (`rsyslog` over TLS) + `chronyd` across 200 servers. Justify.

- **A.** Disables firewalls
- **B.** Remote logs stop local tampering; synced NTP aligns IR timelines
- **C.** Replaces SSH
- **D.** Saves disk only

**45.** `[L5 · RHCSA]` Select the safest rootless backup pattern for nightly `/srv/app` syncs to a backup server.

- **A.** FTP anonymous upload
- **B.** Root SSH password inside crontab
- **C.** World-readable NFS export
- **D.** Least-priv user + restricted Ed25519 key + SSH rsync timer

**46.** `[L5 · RHCSA]` Why test emergency boot/fstab recovery in a VM sandbox BEFORE touching production storage?

- **A.** Bad `fstab` or GRUB stalls servers; offline drills build confidence
- **B.** Disables RAID
- **C.** Saves 5 MB RAM
- **D.** Auto-fixes typos

**47.** `[L5 · Roadmap-Cyber]` Compare running 4 microservices in rootless Podman containers vs 1 shared root VM with `chmod 777`.

- **A.** Shared root VM is safer
- **B.** Containers replace kernel
- **C.** 777 prevents leaks
- **D.** Rootless containers isolate namespaces and SELinux MCS labels

**48.** `[L5 · CompTIA-Sec+]` Critique storing unencrypted swap partitions on a workstation with BitLocker/LUKS root.

- **A.** Encrypted swap fails Linux
- **B.** RAM never hits swap
- **C.** Unencrypted swap can spill RAM keys/passwords to disk blocks
- **D.** Swap stores only fonts

**49.** `[L5 · RHCSA]` Which evidence proves an RHCSA web server survived our remediation audit (`evaluate_rhcsa_remediation`)?

- **A.** Volatile journal
- **B.** Enforcing + only 443/tcp + persistent journald + chrony + rootless
- **C.** Permissive mode
- **D.** Port 23 open

**50.** `[L5 · Roadmap-Cyber]` Synthesize why Unit 05 + Unit 06 prepare you directly for enterprise SecOps in Semesters 3–4.

- **A.** Linux isn't used in cloud
- **B.** Linux IAM, systemd, SSH, SELinux & logs expose persistence clearly
- **C.** Networking replaces OS
- **D.** Only Windows matters
