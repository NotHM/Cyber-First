# Lesson 6.5 Flashcards — Applied Cases (case1–case4) & RHCSA Remediation Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Rootless Containers (`podman`) | Runs OCI containers under unprivileged user namespaces without requiring a root daemon. | L2 Understand | `RHCSA` | Containers |
| Container Bind Mount `:Z` Option | Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`). | L3 Apply | `RHCSA` | Containers |
| `journalctl -u sshd -p err..alert` | Queries structured systemd logs filtered by service unit and severity priority. | L3 Apply | `RHCSA` | Logging |
| Swap Space Role | Dedicated partition/file backing anonymous inactive memory pages when physical RAM fills. | L1 Remember | `RHCSA` | Storage |
| SELinux Enforcing vs Permissive vs Disabled | Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. | L2 Understand | `RHCSA` | SELinux |
| `restorecon -Rv /var/www/html` | Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!). | L3 Apply | `RHCSA` | SELinux |
| Why `mv` Breaks SELinux While `cp` Works | `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`). | L4 Analyze | `RHCSA` | SELinux |
| `setsebool -P httpd_can_network_connect on` | Toggles runtime SELinux boolean persistently (`-P`) without disabling Enforcing policy. | L3 Apply | `RHCSA` | SELinux |
