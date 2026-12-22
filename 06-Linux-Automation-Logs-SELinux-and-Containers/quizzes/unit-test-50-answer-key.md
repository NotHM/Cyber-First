# Unit 06 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `06-Linux-Automation-Logs-SELinux-and-Containers`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `RHCSA, Shell-Bash, CompTIA-Sec+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L1 | `Cert: RHCSA` | RH134 U6 | Enforcing enforces MAC policy. |
| **Q2** | **A** | L1 | `Cert: RHCSA` | RH134 U6 | getenforce prints Enforcing, Permissive, or Disabled. |
| **Q3** | **B** | L1 | `Cert: RHCSA` | RH134 U6 | `-Z` shows SELinux contexts. |
| **Q4** | **B** | L1 | `Cert: RHCSA` | RH134 U11 | firewalld manages dynamic firewall zones. |
| **Q5** | **B** | L1 | `Cert: RHCSA` | RH134 U7 | /etc/fstab defines boot mounts. |
| **Q6** | **C** | L1 | `Cert: Shell-Bash` | Scheduling | crontab -e edits user crontabs safely. |
| **Q7** | **D** | L1 | `Cert: RHCSA` | RH134 U3 | journalctl queries systemd-journald. |
| **Q8** | **B** | L1 | `Cert: RHCSA` | RH134 U3 | chronyd handles NTP sync. |
| **Q9** | **A** | L1 | `Cert: RHCSA` | RH134 U13 | Podman runs daemonless/rootless containers. |
| **Q10** | **B** | L1 | `Cert: RHCSA` | RH134 U9 | NFS mounts remote Linux exports seamlessly. |
| **Q11** | **A** | L2 | `Cert: RHCSA` | SELinux | Even root-owned or mis-chmoded files stay bounded by SELinux types. |
| **Q12** | **B** | L2 | `Cert: RHCSA` | RH134 U6 | Type enforcement isolates process domains. |
| **Q13** | **C** | L2 | `Cert: Shell-Bash` | Compression | Different compression algorithms with distinct speed/size trade-offs. |
| **Q14** | **C** | L2 | `Cert: RHCSA` | RH134 U2 | systemd timers bring dependency ordering and structured logging. |
| **Q15** | **D** | L2 | `Cert: RHCSA` | RH134 U3 | Disk persistence preserves pre-crash kernel and service logs. |
| **Q16** | **A** | L2 | `Cert: RHCSA` | RH134 U8 | VDO shrinks redundant VM and backup images significantly. |
| **Q17** | **C** | L2 | `Cert: Shell-Bash` | Scheduling | One-shot vs recurring schedules. |
| **Q18** | **B** | L2 | `Cert: RHCSA` | RH134 U9 | Dynamic mounting prevents network boot hangs. |
| **Q19** | **C** | L2 | `Cert: RHCSA` | RH134 U12 | Infrastructure-as-code server deployment. |
| **Q20** | **D** | L2 | `Cert: RHCSA` | RH134 U7 | Prevents single NAS failure taking entire compute server offline. |
| **Q21** | **A** | L3 | `Cert: Shell-Bash` | Scheduling | Minute 30, Hour 3, every dom/mon/dow. |
| **Q22** | **B** | L3 | `Cert: RHCSA` | RH134 U11 | Persists and applies HTTPS rule. |
| **Q23** | **A** | L3 | `Cert: RHCSA` | RH134 U6 | Uses targeted boolean persistently (`-P`). |
| **Q24** | **A** | L3 | `Cert: RHCSA` | RH134 U3 | Filters unit, priority, and relative time window cleanly. |
| **Q25** | **D** | L3 | `Cert: RHCSA` | RH124 U13 | lsblk -f displays block tree, UUIDs, and filesystems. |
| **Q26** | **A** | L3 | `Cert: Shell-Bash` | Archiving | `-c` create + `-z` gzip + `-f` file. |
| **Q27** | **C** | L3 | `Cert: RHCSA` | RH134 U3 | chronyc sources inspects active NTP peers and offsets. |
| **Q28** | **B** | L3 | `Cert: RHCSA` | RH134 U10 | isolate transitions live systemd target state. |
| **Q29** | **C** | L3 | `Cert: Shell-Bash` | Scheduling | Step syntax `*/15` is standard across cron implementations. |
| **Q30** | **A** | L3 | `Cert: RHCSA` | RH134 U13 | Lingering allows user systemd services to run after logout. |
| **Q31** | **C** | L4 | `Cert: RHCSA` | RH134 U6 | Classic RHCSA trap fixed by `restorecon`. |
| **Q32** | **D** | L4 | `Cert: RHCSA` | SELinux | SELinux AVC denial caught unauthorized sensitive file access. |
| **Q33** | **C** | L4 | `Cert: RHCSA` | RH134 U10 | Verify UUIDs via `blkid` and repair `/etc/fstab`. |
| **Q34** | **D** | L4 | `Cert: Shell-Bash` | Cron Gotchas | Always use full executable paths or set `PATH` explicitly inside scripts/crontabs. |
| **Q35** | **D** | L4 | `Cert: Roadmap-Cyber` | Forensics | Non-monotonic system logs destroy forensic timeline integrity. |
| **Q36** | **A** | L4 | `Cert: RHCSA` | RH134 U11 | Always sync runtime and permanent firewalld rules (`--runtime-to-permanent` or `--permanent && --reload`). |
| **Q37** | **C** | L4 | `Cert: RHCSA` | RH134 U10 | Emergency mount bypasses loaded SELinux policy when writing `/etc/shadow`. |
| **Q38** | **B** | L4 | `Cert: Shell-Bash` | Scheduling | Validates syntax range `1..31`, yet calendar impossible! |
| **Q39** | **C** | L4 | `Cert: CompTIA-Sec+` | Containers | Never bind-mount sensitive host OS trees read-write into containers. |
| **Q40** | **D** | L4 | `Cert: RHCSA` | RH134 U11 | Empirical verification catches zone-interface mismatches early. |
| **Q41** | **D** | L5 | `Cert: RHCSA` | RHCSA EX200 | Unites every RH124/RH134 security pillar cleanly. |
| **Q42** | **C** | L5 | `Cert: CompTIA-Sec+` | MAC Defense | Targeted context/boolean remediation keeps kernel protection intact. |
| **Q43** | **B** | L5 | `Cert: RHCSA` | Automation | Modern systemd operational visibility outperforms scattered crontab mail. |
| **Q44** | **B** | L5 | `Cert: CompTIA-Sec+` | SecOps | Tamper-resistant central logs and accurate clocks anchor incident response. |
| **Q45** | **D** | L5 | `Cert: RHCSA` | Backups | Minimizes privilege and encrypts transit. |
| **Q46** | **A** | L5 | `Cert: RHCSA` | Operations | Rehearsed runbooks cut MTTR during real outages. |
| **Q47** | **D** | L5 | `Cert: Roadmap-Cyber` | Isolation | Namespace + SELinux isolation prevents cross-service compromise. |
| **Q48** | **C** | L5 | `Cert: CompTIA-Sec+` | Data at Rest | Encrypt swap alongside root volumes to protect in-memory secrets paged out. |
| **Q49** | **B** | L5 | `Cert: RHCSA` | Verification | Confirms every security and reliability invariant programmatically. |
| **Q50** | **B** | L5 | `Cert: Roadmap-Cyber` | Career Bridge | Cloud servers, firewalls, and containers overwhelmingly run Linux under the hood. |
