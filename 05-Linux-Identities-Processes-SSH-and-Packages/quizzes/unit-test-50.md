# Unit 05 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · RHCSA]` What command creates a new local Linux user account with a home directory?

- **A.** chmod
- **B.** usermod -L
- **C.** groupdel
- **D.** useradd -m

**2.** `[L1 · RHCSA]` Which column in `/etc/passwd` stores the numeric User ID (UID)?

- **A.** Field 3
- **B.** Field 7
- **C.** Field 1
- **D.** Field 5

**3.** `[L1 · RHCSA]` Which command elevates a single authorized command to root privileges while logging the user?

- **A.** whoami
- **B.** sudo
- **C.** login
- **D.** su

**4.** `[L1 · Shell-Bash]` Which command inspects live updating CPU and memory usage by process?

- **A.** pwd
- **B.** mkdir
- **C.** top
- **D.** ln

**5.** `[L1 · RHCSA]` What PID does the `systemd` init process hold on modern RHEL/Linux?

- **A.** 0
- **B.** 22
- **C.** 1
- **D.** 1000

**6.** `[L1 · RHCSA]` Which TCP port does OpenSSH listen on by default?

- **A.** 21
- **B.** 443
- **C.** 22
- **D.** 23

**7.** `[L1 · RHCSA]` Which command generates a new SSH public/private keypair?

- **A.** ssh-keygen
- **B.** sshd
- **C.** ssh-copy-id
- **D.** scp

**8.** `[L1 · Shell-Bash]` Which command displays RAM and swap totals in megabytes?

- **A.** uname -a
- **B.** du -sh
- **C.** df -h
- **D.** free -m

**9.** `[L1 · RHCSA]` Which directory holds user public SSH keys authorized for login?

- **A.** ~/.ssh/authorized_keys
- **B.** /tmp/ssh
- **C.** /etc/ssh/public
- **D.** /var/ssh/keys

**10.** `[L1 · RHCSA]` Which RHEL command installs software packages from configured repos?

- **A.** systemctl start
- **B.** apt install
- **C.** tar -xzf
- **D.** dnf install

**11.** `[L2 · RHCSA]` Contrast `su -` and `sudo` in multi-admin server operations.

- **A.** sudo disables root
- **B.** su logs more detail
- **C.** `su -` shares root password; `sudo` uses own password + logs cmds
- **D.** Both require zero password

**12.** `[L2 · RHCSA]` Why are hashed passwords kept in `/etc/shadow` instead of `/etc/passwd`?

- **A.** Hashes are too long for `/etc/passwd`
- **B.** Shadow runs faster
- **C.** `/etc/passwd` is read-only
- **D.** Tools need `/etc/passwd` UID map while hiding hashes in `/etc/shadow`

**13.** `[L2 · RHCSA]` Contrast `systemctl reload sshd` and `systemctl restart sshd`.

- **A.** Identical
- **B.** reload reads config keeping active sessions; restart kills process
- **C.** reload reboots Linux
- **D.** restart skips config

**14.** `[L2 · RHCSA]` How does `kill -15` differ from `kill -9`?

- **A.** Both reboot
- **B.** -15 SIGTERM allows clean shutdown; -9 SIGKILL terminates immediately
- **C.** -15 corrupts RAM
- **D.** -9 asks politely

**15.** `[L2 · Shell-Bash]` Why does `df -h` report disk usage on a filesystem differently from `du -sh`?

- **A.** df counts directories only
- **B.** Deleted open files hold blocks until the process closes the file descriptor
- **C.** Both count bytes identically
- **D.** du measures RAM

**16.** `[L2 · CompTIA-Sec+]` Explain why key-based SSH authentication resists brute-force attacks better than passwords.

- **A.** Passwords cannot use ASCII
- **B.** Keys work without TCP
- **C.** Keys disable port 22
- **D.** Keys carry high entropy and never transmit private bits on the wire

**17.** `[L2 · RHCSA]` Contrast `dnf` and `rpm` commands.

- **A.** rpm connects online
- **B.** Identical
- **C.** dnf cannot uninstall
- **D.** `dnf` resolves repo dependencies; `rpm` queries/checks local pkgs

**18.** `[L2 · RHCSA]` What is the purpose of `/etc/skel` during `useradd -m`?

- **A.** Stores deleted users
- **B.** Holds shadow hashes
- **C.** Provides default dotfiles copied into new users' home folders
- **D.** Caches DNS

**19.** `[L2 · RHCSA]` How does `nice` priority (range `-20` to `19`) affect CPU scheduling?

- **A.** Negative crashes kernel
- **B.** 19 is highest priority
- **C.** 0 disables CPU
- **D.** Lower nice (`-20`) gets higher CPU priority; `19` yields CPU

**20.** `[L2 · RHCSA]` Why verify Red Hat Web Console (`cockpit`) runs over HTTPS port 9090 only on admin subnets?

- **A.** Cockpit requires port 21
- **B.** Cockpit deletes SSH
- **C.** Public admin UIs invite automated credential brute-force attacks
- **D.** HTTP is faster

**21.** `[L3 · RHCSA]` Which command installs `wireshark-cli` via DNF without prompting yes/no?

- **A.** dnf update
- **B.** systemctl enable wireshark
- **C.** dnf install -y wireshark-cli
- **D.** rpm -e wireshark

**22.** `[L3 · RHCSA]` Which `chage` command forces user `dev1` to change their password at next login?

- **A.** chage -l dev1
- **B.** usermod -s dev1
- **C.** passwd -u dev1
- **D.** chage -d 0 dev1

**23.** `[L3 · RHCSA]` If `ssh_cfg` disables root/password logins, uses pubkeys & MaxAuthTries 3, `audit_sshd_config` returns?

- **A.** PERMIT_ROOT_LOGIN
- **B.** hardened=True, issues=[]
- **C.** hardened=False
- **D.** SyntaxError

**24.** `[L3 · Shell-Bash]` Which command moves a paused foreground job `[1]` to continue running in the background?

- **A.** fg %1
- **B.** kill -9 %1
- **C.** bg %1
- **D.** jobs -l

**25.** `[L3 · RHCSA]` Which command sets system static hostname to `sec-bastion.lab.local` permanently?

- **A.** echo sec > /tmp/host
- **B.** hostnamectl set-hostname sec-bastion.lab.local
- **C.** ip link set
- **D.** uname -n sec

**26.** `[L3 · Shell-Bash]` Which `ps` flags list all processes across users with full command lines and PIDs?

- **A.** ps -ef (or ps aux)
- **B.** ps -q
- **C.** ps -v
- **D.** ps -0

**27.** `[L3 · RHCSA]` Which command deploys your Ed25519 public key safely to `ops@10.0.1.8`?

- **A.** cat id_ed25519
- **B.** scp ~/.ssh/id_ed25519 ops@10.0.1.8:/tmp
- **C.** chmod 777 ~/.ssh
- **D.** ssh-copy-id -i ~/.ssh/id_ed25519.pub ops@10.0.1.8

**28.** `[L3 · RHCSA]` Which command restarts `sshd` only after testing config validity?

- **A.** killall sshd
- **B.** reboot -f
- **C.** rm /etc/ssh/sshd_config
- **D.** sshd -t && systemctl reload sshd

**29.** `[L3 · RHCSA]` What does `triage_high_cpu_processes([{'pid':1,'cpu_pct':92},{'pid':2,'cpu_pct':45}], 80.0)` return?

- **A.** Only pid 2
- **B.** Both
- **C.** Empty list
- **D.** Only pid 1

**30.** `[L3 · RHCSA]` Which `dnf` subcommand searches which package provides the `dig` command?

- **A.** dnf remove dig
- **B.** dnf provides '*/dig'
- **C.** dnf clean all
- **D.** rpm -e dig

**31.** `[L4 · RHCSA]` An account `svc_api` appears in `audit_passwd_accounts` under `interactive_shell_users`. Why fix it?

- **A.** Account lacks password
- **B.** UID must be 0
- **C.** Normal for daemons
- **D.** Interactive shell lets exploited daemons spawn TTY shells easily

**32.** `[L4 · RHCSA]` A sysadmin runs `pkill -9 postgres` during maintenance and corrupts uncommitted transactions. Cause?

- **A.** Disk was RAID 1
- **B.** SIGKILL (-9) killed Postgres before flushing uncommitted WAL logs
- **C.** Postgres ignores PID 1
- **D.** SIGTERM broke DB

**33.** `[L4 · RHCSA]` Why does `nginx.service` appear under `failed_units` after changing its config port to 8080 with no error printed?

- **A.** CPU too fast
- **B.** Missing `.bashrc`
- **C.** RAM too full
- **D.** Port conflict or SELinux block; check `systemctl status`/journalctl

**34.** `[L4 · RHCSA]` A file `/var/log/huge.log` was deleted with `rm`, yet `df -h` still shows disk 99% full. Diagnose!

- **A.** Ext4 broke
- **B.** du hides files
- **C.** Cron recreated it
- **D.** A running daemon still holds an open file descriptor to the deleted inode

**35.** `[L4 · RHCSA]` Why does SSH reject `drwx------ ~/.ssh` if `authorized_keys` is `-rw-rw-rw-` (`0666`)?

- **A.** Port 22 blocked
- **B.** Wrong hostname
- **C.** StrictModes blocks group/world-writable `authorized_keys` (`0600`)
- **D.** Missing private key on server

**36.** `[L4 · CompTIA-Sec+]` Why does `MaxAuthTries 3` in `sshd_config` mitigate online guessing even when keys are preferred?

- **A.** Deletes `/etc/shadow`
- **B.** Disconnects after 3 bad auth tries instead of endless probing
- **C.** Disables `sudo`
- **D.** Encrypts DNS

**37.** `[L4 · Roadmap-Cyber]` An admin sets `sudo` rule `alice ALL=(ALL) /usr/bin/vim /etc/hosts`. What privilege risk exists?

- **A.** Syntax error
- **B.** No risk exists
- **C.** Vim cannot open /etc/hosts
- **D.** `sudo vim` allows `:!bash` escape directly into a root shell!

**38.** `[L4 · RHCSA]` Why does `audit_passwd_accounts` flag `backdoor:x:0:0::/tmp:/bin/sh` even though username isn't `root`?

- **A.** Shell `/bin/sh` is deprecated
- **B.** GID is missing
- **C.** Home dir `/tmp` is invalid
- **D.** Kernel checks numeric UID `0`, not username string, for superuser access

**39.** `[L4 · RHCSA]` Why did `dnf install` fail offline on an air-gapped RHEL lab server?

- **A.** Swap disabled
- **B.** Internet repos unreachable; point repo `baseurl` to local ISO mirror
- **C.** CPU lacks VT-x
- **D.** DNF only works on Ubuntu

**40.** `[L4 · Shell-Bash]` A background job started over SSH dies the moment the technician's laptop sleeps. Fix?

- **A.** Launch inside `tmux`/`screen` or with `nohup ... &` (or systemd unit)
- **B.** Use `chmod 777`
- **C.** Disable SSH
- **D.** Run `fg`

**41.** `[L5 · RHCSA]` Design a hardened OpenSSH bastion policy for a remote administration jump server.

- **A.** Use Telnet + SSHv1
- **B.** Share one SSH keypair across 10 admins
- **C.** Allow root password login from anywhere
- **D.** Ed25519 keys, PermitRoot no, PasswordAuth no, MaxAuthTries 3, allowlist

**42.** `[L5 · CompTIA-Sec+]` Why must every administrator have a personal account + `sudo` rather than sharing root credentials?

- **A.** Disables `/etc/shadow`
- **B.** Saves disk space
- **C.** Faster typing
- **D.** Enables individual audit trails and instant per-user revocation

**43.** `[L5 · RHCSA]` Select the safest way to let junior ops edit `/etc/app/settings.conf` with elevated rights.

- **A.** Set `/etc/app` chmod 777
- **B.** Grant `sudo vim`
- **C.** Grant `sudoedit /etc/app/settings.conf` (unprivileged temp edit)
- **D.** Give root password

**44.** `[L5 · CompTIA-Sec+]` Evaluate disabling unused `systemd` network daemons (like `cups`, `avahi`, `telnet`) on a security server.

- **A.** Slows server boot
- **B.** Fills disk
- **C.** Shrinks exposed listening ports and CVE attack surface cleanly
- **D.** Breaks SSH keys

**45.** `[L5 · RHCSA]` Recommend a package hygiene cadence for production Linux hosts.

- **A.** Compile random tarballs as root
- **B.** Never patch production
- **C.** Track advisories, test staging, verify GPG keys, automate rollouts
- **D.** Disable package verification

**46.** `[L5 · Roadmap-Cyber]` Why inspect `rpm -Va` across system binaries during a suspected rootkit investigation?

- **A.** Upgrades BIOS
- **B.** Restarts kernel
- **C.** Spots altered hashes, sizes, or permissions on system binaries
- **D.** Formats swap

**47.** `[L5 · RHCSA]` Compare `Nice` priority adjustment (`renice`) vs `kill -9` when a legitimate backup script slows a web server.

- **A.** `renice +15` lowers backup CPU priority without killing the job
- **B.** Unplug server
- **C.** Delete `/var/log`
- **D.** `kill -9` is always better

**48.** `[L5 · RHCSA]` How does `verify_linux_bastion` prove baseline compliance objectively?

- **A.** Unifies UID-0 check, SSH hardening & systemd status in one gate
- **B.** Relies on admin promise
- **C.** Checks hostname length only
- **D.** Disables firewall

**49.** `[L5 · RHCSA]` Justify storing `/etc/hosts` static fallback entries for critical log/NTP servers in segmented labs.

- **A.** Encrypts packets
- **B.** Replaces all internet routing
- **C.** Blocks ARP
- **D.** Keeps critical NTP/syslog hosts reachable during internal DNS loss

**50.** `[L5 · RHCSA]` Synthesize how Unit 03 permissions + Unit 04 strict Bash + Unit 05 SSH/sudo interlock.

- **A.** Only chmod matters
- **B.** Only SSH matters
- **C.** Each replaces the others
- **D.** POSIX modes, safe scripts & key-only `sudo` form layered host defense
