# Lesson 6.3 Flashcards — SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `tar -czf` vs `tar -xzf` vs `tar -tzf` | `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename. | L2 Understand | `Shell-Bash` | Compression |
| `rsync -avz` Advantage | Transfers only changed delta blocks incrementally over SSH while preserving attributes. | L2 Understand | `Shell-Bash` | File Transfer |
| `/etc/fstab` UUID Safety | Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly. | L2 Understand | `RHCSA` | Storage |
| `mount -a` Validation Before Reboot | Tests `/etc/fstab` immediately; catches typos before they drop the server into emergency boot mode. | L3 Apply | `RHCSA` | Storage |
| `autofs` Automounter Benefit | Mounts NFS exports on demand and unmounts idle shares automatically, preventing stale hang on boot. | L2 Understand | `RHCSA` | Storage |
| Stratis vs VDO | Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage. | L2 Understand | `RHCSA` | Storage |
| `tuned-adm active` | Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`). | L1 Remember | `RHCSA` | Performance |
| `rd.break` Boot Target Recovery | Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`. | L3 Apply | `RHCSA` | Boot Process |
