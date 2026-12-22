# Unit 05 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `05-Linux-Identities-Processes-SSH-and-Packages`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `RHCSA, Shell-Bash, CompTIA-Sec+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: RHCSA` | RH124 U6 | `useradd -m` creates the account and home folder. |
| **Q2** | **A** | L1 | `Cert: RHCSA` | RH124 U6 | Format: user:x:UID:GID:gecos:home:shell. |
| **Q3** | **B** | L1 | `Cert: RHCSA` | RH124 U6 | sudo enforces policy and logs exact commands. |
| **Q4** | **C** | L1 | `Cert: Shell-Bash` | Monitoring | top displays real-time process metrics. |
| **Q5** | **C** | L1 | `Cert: RHCSA` | RH124 U9 | systemd runs as PID 1. |
| **Q6** | **C** | L1 | `Cert: RHCSA` | RH124 U10 | SSH uses TCP port 22. |
| **Q7** | **A** | L1 | `Cert: RHCSA` | RH124 U10 | ssh-keygen generates keypairs. |
| **Q8** | **D** | L1 | `Cert: Shell-Bash` | Monitoring | free -m reports memory and swap. |
| **Q9** | **A** | L1 | `Cert: RHCSA` | RH124 U10 | authorized_keys holds trusted client public keys. |
| **Q10** | **D** | L1 | `Cert: RHCSA` | RH124 U12 | dnf installs RPM packages and dependencies. |
| **Q11** | **C** | L2 | `Cert: RHCSA` | RH124 U6 | sudo maintains individual accountability. |
| **Q12** | **D** | L2 | `Cert: RHCSA` | RH124 U6 | Separates public UID mapping from secret password verifiers. |
| **Q13** | **B** | L2 | `Cert: RHCSA` | RH124 U9 | Reload preserves active administrative sessions safely. |
| **Q14** | **B** | L2 | `Cert: RHCSA` | RH124 U8 | Always try SIGTERM before SIGKILL. |
| **Q15** | **B** | L2 | `Cert: Shell-Bash` | Monitoring | Unlinked files still held open by a daemon consume filesystem blocks shown by `df`. |
| **Q16** | **D** | L2 | `Cert: CompTIA-Sec+` | OpenSSH | Signature challenge-response proves private key possession without sending secrets. |
| **Q17** | **D** | L2 | `Cert: RHCSA` | RH124 U12 | Use `dnf` for repo dependencies and `rpm -q/-V` for local package queries. |
| **Q18** | **C** | L2 | `Cert: RHCSA` | RH124 U6 | Skeleton template ensures consistent user environments. |
| **Q19** | **D** | L2 | `Cert: RHCSA` | RH134 U5 | Smaller nice value = higher priority ('nicer' = higher positive number yields CPU). |
| **Q20** | **C** | L2 | `Cert: RHCSA` | RH124 U14 | Management planes should never be exposed to untrusted networks. |
| **Q21** | **C** | L3 | `Cert: RHCSA` | RH124 U12 | `-y` non-interactive flag confirms install. |
| **Q22** | **D** | L3 | `Cert: RHCSA` | RH124 U6 | Setting last-change day to 0 forces immediate password rotation. |
| **Q23** | **B** | L3 | `Cert: RHCSA` | Domain: Lab | Satisfies all 4 SSH hardening checks. |
| **Q24** | **C** | L3 | `Cert: Shell-Bash` | Job Control | `bg %1` resumes stopped job 1 in background. |
| **Q25** | **B** | L3 | `Cert: RHCSA` | RH124 U11 | hostnamectl updates `/etc/hostname` cleanly. |
| **Q26** | **A** | L3 | `Cert: Shell-Bash` | Processes | `ps aux` and `ps -ef` list full system process trees. |
| **Q27** | **D** | L3 | `Cert: RHCSA` | RH124 U10 | ssh-copy-id appends `.pub` cleanly with right permissions. |
| **Q28** | **D** | L3 | `Cert: RHCSA` | RH124 U10 | Short-circuit `&&` prevents reload if config syntax fails. |
| **Q29** | **D** | L3 | `Cert: RHCSA` | Domain: Lab | Filters >= 80.0% CPU. |
| **Q30** | **B** | L3 | `Cert: RHCSA` | RH124 U12 | `dnf provides` maps binary paths to RPM packages (e.g. bind-utils). |
| **Q31** | **D** | L4 | `Cert: RHCSA` | Hardening | Service accounts should enforce `/sbin/nologin`. |
| **Q32** | **B** | L4 | `Cert: RHCSA` | Processes | Always stop services cleanly via `systemctl stop` or `SIGTERM`. |
| **Q33** | **D** | L4 | `Cert: RHCSA` | Diagnostics | systemd logs exact bind/permission errors inside journald. |
| **Q34** | **D** | L4 | `Cert: RHCSA` | Troubleshooting | Locate the holding PID via `lsof +L1` and gracefully reload/restart that daemon. |
| **Q35** | **C** | L4 | `Cert: RHCSA` | RH124 U10 | Enforce `chmod 600 ~/.ssh/authorized_keys`. |
| **Q36** | **B** | L4 | `Cert: CompTIA-Sec+` | Hardening | Bounds authentication tries per connection. |
| **Q37** | **D** | L4 | `Cert: Roadmap-Cyber` | GTFOBins | Interactive editors/pagers in `sudoers` grant arbitrary shell escape unless `sudoedit` (`NOEXEC`) is used. |
| **Q38** | **D** | L4 | `Cert: RHCSA` | Identity | Backdoor UID-0 accounts grant full root power invisibly to casual `grep root` checks. |
| **Q39** | **B** | L4 | `Cert: RHCSA` | RH124 U12 | Air-gapped servers use local ISO/mirror repositories. |
| **Q40** | **A** | L4 | `Cert: Shell-Bash` | Job Control | Closing the pseudo-terminal sends SIGHUP to child jobs unless detached. |
| **Q41** | **D** | L5 | `Cert: RHCSA` | Architecture | Combines phishing-resistant keys, least-privilege user allowlists, and defense in depth. |
| **Q42** | **D** | L5 | `Cert: CompTIA-Sec+` | Accountability | Shared accounts destroy non-repudiation during incident forensics. |
| **Q43** | **C** | L5 | `Cert: RHCSA` | Privilege | sudoedit drops privileges during editor execution, blocking `:!bash` root escapes. |
| **Q44** | **C** | L5 | `Cert: CompTIA-Sec+` | Hardening | Minimal attack surface principle reduces exploitable daemons. |
| **Q45** | **C** | L5 | `Cert: RHCSA` | Patch Mgmt | Balanced staging + signature verification keeps uptime high and CVEs closed. |
| **Q46** | **C** | L5 | `Cert: Roadmap-Cyber` | Integrity | Package verification reveals trojanized system binaries quickly. |
| **Q47** | **A** | L5 | `Cert: RHCSA` | Performance | Deprioritizing keeps backups finishing safely while protecting web latency. |
| **Q48** | **A** | L5 | `Cert: RHCSA` | Automation | Automated baseline checks prevent configuration drift. |
| **Q49** | **D** | L5 | `Cert: RHCSA` | RH124 U11 | Local name resolution resilience keeps critical telemetry flowing. |
| **Q50** | **D** | L5 | `Cert: RHCSA` | Defense in Depth | Host security depends on identity, filesystem, process, and automation layers working together. |
