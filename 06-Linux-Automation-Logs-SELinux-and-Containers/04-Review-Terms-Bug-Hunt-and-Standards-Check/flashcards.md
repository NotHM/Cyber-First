# Lesson 6.4 Flashcards — Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Stratis vs VDO | Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage. | L2 Understand | `RHCSA` | Storage |
| `tuned-adm active` | Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`). | L1 Remember | `RHCSA` | Performance |
| `rd.break` Boot Target Recovery | Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`. | L3 Apply | `RHCSA` | Boot Process |
| `touch /.autorelabel` Importance | Forces SELinux relabeling of `/etc/shadow` after resetting root password in `rd.break` rescue mode. | L4 Analyze | `RHCSA` | Boot Process |
| Kickstart (`ks.cfg`) Automation | Unattended declarative file automating RHEL partitions, packages, users, and post-install hardening. | L1 Remember | `RHCSA` | Provisioning |
| Rootless Containers (`podman`) | Runs OCI containers under unprivileged user namespaces without requiring a root daemon. | L2 Understand | `RHCSA` | Containers |
| Container Bind Mount `:Z` Option | Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`). | L3 Apply | `RHCSA` | Containers |
| `journalctl -u sshd -p err..alert` | Queries structured systemd logs filtered by service unit and severity priority. | L3 Apply | `RHCSA` | Logging |
