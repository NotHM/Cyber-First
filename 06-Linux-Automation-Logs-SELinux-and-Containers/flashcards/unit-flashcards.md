# Unit 06 Master Flashcard Deck (24 Cards) — Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 06` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | SELinux Enforcing vs Permissive vs Disabled | Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. | L2 Understand | `RHCSA` | SELinux |
| 2 | `restorecon -Rv /var/www/html` | Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!). | L3 Apply | `RHCSA` | SELinux |
| 3 | Why `mv` Breaks SELinux While `cp` Works | `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`). | L4 Analyze | `RHCSA` | SELinux |
| 4 | `setsebool -P httpd_can_network_connect on` | Toggles runtime SELinux boolean persistently (`-P`) without disabling Enforcing policy. | L3 Apply | `RHCSA` | SELinux |
| 5 | `semanage port -a -t http_port_t -p tcp 8443` | Permits `httpd_t` processes to bind custom TCP port 8443 under SELinux port labeling. | L3 Apply | `RHCSA` | SELinux |
| 6 | `firewall-cmd --permanent --add-service=https` | Writes rule to persistent firewalld zone config; requires `--reload` to take effect. | L3 Apply | `RHCSA` | Firewalld |
| 7 | Persistent `journald` Path | Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots. | L1 Remember | `RHCSA` | Logging |
| 8 | `chronyd` / `chronyc tracking` | Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. | L2 Understand | `RHCSA` | Time Sync |
| 9 | 5-Field `crontab` Order | `minute (0-59)  hour (0-23)  day-of-month (1-31)  month (1-12)  day-of-week (0-7)`. | L1 Remember | `Shell-Bash` | Scheduling |
| 10 | `at` vs `cron` vs `systemd.timer` | `at` runs one future job once; `cron` repeats on minute schedule; `systemd.timer` ties cleanly into systemd logs/deps. | L2 Understand | `RHCSA` | Scheduling |
| 11 | `tar -czf` vs `tar -xzf` vs `tar -tzf` | `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename. | L2 Understand | `Shell-Bash` | Compression |
| 12 | `rsync -avz` Advantage | Transfers only changed delta blocks incrementally over SSH while preserving attributes. | L2 Understand | `Shell-Bash` | File Transfer |
| 13 | `/etc/fstab` UUID Safety | Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly. | L2 Understand | `RHCSA` | Storage |
| 14 | `mount -a` Validation Before Reboot | Tests `/etc/fstab` immediately; catches typos before they drop the server into emergency boot mode. | L3 Apply | `RHCSA` | Storage |
| 15 | `autofs` Automounter Benefit | Mounts NFS exports on demand and unmounts idle shares automatically, preventing stale hang on boot. | L2 Understand | `RHCSA` | Storage |
| 16 | Stratis vs VDO | Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage. | L2 Understand | `RHCSA` | Storage |
| 17 | `tuned-adm active` | Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`). | L1 Remember | `RHCSA` | Performance |
| 18 | `rd.break` Boot Target Recovery | Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`. | L3 Apply | `RHCSA` | Boot Process |
| 19 | `touch /.autorelabel` Importance | Forces SELinux relabeling of `/etc/shadow` after resetting root password in `rd.break` rescue mode. | L4 Analyze | `RHCSA` | Boot Process |
| 20 | Kickstart (`ks.cfg`) Automation | Unattended declarative file automating RHEL partitions, packages, users, and post-install hardening. | L1 Remember | `RHCSA` | Provisioning |
| 21 | Rootless Containers (`podman`) | Runs OCI containers under unprivileged user namespaces without requiring a root daemon. | L2 Understand | `RHCSA` | Containers |
| 22 | Container Bind Mount `:Z` Option | Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`). | L3 Apply | `RHCSA` | Containers |
| 23 | `journalctl -u sshd -p err..alert` | Queries structured systemd logs filtered by service unit and severity priority. | L3 Apply | `RHCSA` | Logging |
| 24 | Swap Space Role | Dedicated partition/file backing anonymous inactive memory pages when physical RAM fills. | L1 Remember | `RHCSA` | Storage |
