# Lesson 6.2 Flashcards — Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `firewall-cmd --permanent --add-service=https` | Writes rule to persistent firewalld zone config; requires `--reload` to take effect. | L3 Apply | `RHCSA` | Firewalld |
| Persistent `journald` Path | Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots. | L1 Remember | `RHCSA` | Logging |
| `chronyd` / `chronyc tracking` | Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. | L2 Understand | `RHCSA` | Time Sync |
| 5-Field `crontab` Order | `minute (0-59)  hour (0-23)  day-of-month (1-31)  month (1-12)  day-of-week (0-7)`. | L1 Remember | `Shell-Bash` | Scheduling |
| `at` vs `cron` vs `systemd.timer` | `at` runs one future job once; `cron` repeats on minute schedule; `systemd.timer` ties cleanly into systemd logs/deps. | L2 Understand | `RHCSA` | Scheduling |
| `tar -czf` vs `tar -xzf` vs `tar -tzf` | `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename. | L2 Understand | `Shell-Bash` | Compression |
| `rsync -avz` Advantage | Transfers only changed delta blocks incrementally over SSH while preserving attributes. | L2 Understand | `Shell-Bash` | File Transfer |
| `/etc/fstab` UUID Safety | Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly. | L2 Understand | `RHCSA` | Storage |
