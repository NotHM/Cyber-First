# Unit 05 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L4]` Inspect `backdoor:x:0:0::/tmp:/bin/sh` in `/etc/passwd`. What critical finding triggers?
- A. Valid service user
- B. Unauthorized UID 0 superuser account
- C. Wrong home directory only
- D. Expired password

**2.** `[L3]` What does `sshd -t` prevent when updating `/etc/ssh/sshd_config` remotely?
- A. Password expiry
- B. Daemon crash locking out remote SSH admins
- C. CPU overheating
- D. SELinux enforcement

**3.** `[L3]` Trace `awk -F: '$7 !~ /(nologin|false)$/ {print $1}' /etc/passwd`.
- A. Prints system daemon accounts only
- B. Prints accounts with interactive login shells
- C. Locks all accounts
- D. Prints UID 0 only

**4.** `[L4]` A developer runs `usermod -G docker alice`, and Alice loses her `wheel` sudo access! Why?
- A. docker bans wheel
- B. Missing `-a` flag replaced all supplementary groups with `docker`
- C. Alice expired
- D. chmod broke sudo

**5.** `[L4]` A 2-core server shows load average `8.50, 7.90, 6.20` (`uptime`). Diagnose.
- A. Healthy idle load
- B. Heavy CPU/I/O saturation (~4x core count queueing)
- C. Disk 100% empty
- D. RAM leak fixed

**6.** `[L4]` Why does `audit_sshd_config` reject `MaxAuthTries 6` and `PasswordAuthentication yes`?
- A. Allows repeated password guessing over SSH
- B. Breaks Ed25519 keys
- C. Blocks systemd
- D. Uses wrong port

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
