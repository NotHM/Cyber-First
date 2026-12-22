# Lesson 6.1 Flashcards — Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| SELinux Enforcing vs Permissive vs Disabled | Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. | L2 Understand | `RHCSA` | SELinux |
| `restorecon -Rv /var/www/html` | Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!). | L3 Apply | `RHCSA` | SELinux |
| Why `mv` Breaks SELinux While `cp` Works | `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`). | L4 Analyze | `RHCSA` | SELinux |
| `setsebool -P httpd_can_network_connect on` | Toggles runtime SELinux boolean persistently (`-P`) without disabling Enforcing policy. | L3 Apply | `RHCSA` | SELinux |
| `semanage port -a -t http_port_t -p tcp 8443` | Permits `httpd_t` processes to bind custom TCP port 8443 under SELinux port labeling. | L3 Apply | `RHCSA` | SELinux |
| `firewall-cmd --permanent --add-service=https` | Writes rule to persistent firewalld zone config; requires `--reload` to take effect. | L3 Apply | `RHCSA` | Firewalld |
| Persistent `journald` Path | Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots. | L1 Remember | `RHCSA` | Logging |
| `chronyd` / `chronyc tracking` | Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. | L2 Understand | `RHCSA` | Time Sync |
