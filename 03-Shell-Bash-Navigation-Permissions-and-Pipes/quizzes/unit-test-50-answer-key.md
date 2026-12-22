# Unit 03 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `03-Shell-Bash-Navigation-Permissions-and-Pipes`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `Shell-Bash, RHCSA, CompTIA-Sec+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L1 | `Cert: Shell-Bash` | Navigation | pwd prints the working directory. |
| **Q2** | **D** | L1 | `Cert: Shell-Bash` | Files | touch creates empty files or updates mtime. |
| **Q3** | **D** | L1 | `Cert: Shell-Bash` | Streams | 0=stdin, 1=stdout, 2=stderr. |
| **Q4** | **D** | L1 | `Cert: Shell-Bash` | Permissions | r=4, w=2, x=1. |
| **Q5** | **A** | L1 | `Cert: Shell-Bash` | Permissions | w=2. |
| **Q6** | **C** | L1 | `Cert: Shell-Bash` | Pipes | The pipe `|` chains stdout to stdin. |
| **Q7** | **C** | L1 | `Cert: Shell-Bash` | Text | grep searches lines matching patterns. |
| **Q8** | **B** | L1 | `Cert: Shell-Bash` | Ownership | chown sets owner:group ownership. |
| **Q9** | **C** | L1 | `Cert: RHCSA` | FHS | /home/<user> stores standard user homes. |
| **Q10** | **B** | L1 | `Cert: RHCSA` | Help | man displays system manual pages. |
| **Q11** | **B** | L2 | `Cert: RHCSA` | Navigation | Leading `/` anchors to filesystem root. |
| **Q12** | **D** | L2 | `Cert: Shell-Bash` | Files | `-i` interactive vs `-f` force. |
| **Q13** | **A** | L2 | `Cert: Shell-Bash` | Redirection | `>` truncates whereas `>>` appends. |
| **Q14** | **C** | L2 | `Cert: RHCSA` | Permissions | Lets unprivileged users run specific tasks (e.g. passwd) with owner rights. |
| **Q15** | **C** | L2 | `Cert: CompTIA-Sec+` | Hardening | 0640 restricts read strictly to owner and owning group. |
| **Q16** | **C** | L2 | `Cert: RHCSA` | Links | Data blocks stay intact until link count reaches zero. |
| **Q17** | **D** | L2 | `Cert: Shell-Bash` | Text | Inspect top vs bottom of logs quickly. |
| **Q18** | **A** | L2 | `Cert: Shell-Bash` | Text | Windows `\r\n` causes `/usr/bin/env bash\r: no such file` errors. |
| **Q19** | **D** | L2 | `Cert: Shell-Bash` | Wildcards | Brace expansion generates combinations before command execution. |
| **Q20** | **A** | L2 | `Cert: Shell-Bash` | Shells | dash offers ultra-fast minimal POSIX compliance. |
| **Q21** | **C** | L3 | `Cert: RHCSA` | Permissions | Sticky bit `t` on world-writable dir = 1777. |
| **Q22** | **D** | L3 | `Cert: Shell-Bash` | Permissions | 7=rwx, 5=r-x, 0=---. |
| **Q23** | **A** | L3 | `Cert: RHCSA` | Permissions | 0777 & ~0022 = 0755. |
| **Q24** | **B** | L3 | `Cert: Shell-Bash` | Paths | Steps up from nginx to /var/log, then down into audit/auth.log. |
| **Q25** | **A** | L3 | `Cert: Shell-Bash` | Text | cut splits on `:` taking field 1, sort -u deduplicates. |
| **Q26** | **A** | L3 | `Cert: Shell-Bash` | Text | `g` flag substitutes every occurrence per line. |
| **Q27** | **B** | L3 | `Cert: Shell-Bash` | Text | `grep -c` counts matching lines directly. |
| **Q28** | **C** | L3 | `Cert: RHCSA` | Files | `cp -a` archive mode recurses and preserves attributes. |
| **Q29** | **C** | L3 | `Cert: Shell-Bash` | Redirection | Stdout opens build.log first, then FD 2 duplicates FD 1. |
| **Q30** | **A** | L3 | `Cert: Shell-Bash` | AWK | `NF` is Number of Fields, so `$NF` is the final field. |
| **Q31** | **B** | L4 | `Cert: RHCSA` | Precedence | POSIX checks owner bits (`0`) first and denies `bob`. |
| **Q32** | **A** | L4 | `Cert: Shell-Bash` | Pipelines | `uniq` only merges contiguous identical lines. |
| **Q33** | **B** | L4 | `Cert: Shell-Bash` | Redirection | Order of redirections matters strictly left-to-right. |
| **Q34** | **C** | L4 | `Cert: CompTIA-Sec+` | PrivEsc | World-writable SUID executables grant instant local root privilege escalation. |
| **Q35** | **D** | L4 | `Cert: RHCSA` | Links | Inodes are filesystem-local; use `ln -s` across mounts. |
| **Q36** | **A** | L4 | `Cert: RHCSA` | Permissions | Capital S highlights setgid/setuid without underlying execute permission. |
| **Q37** | **C** | L4 | `Cert: Shell-Bash` | Wildcards | Filenames like `-rf` expand as flags unless guarded by `./*` or `--`. |
| **Q38** | **C** | L4 | `Cert: Roadmap-Cyber` | GTFOBins | GTFOBins documents binaries like vim/find that grant arbitrary shell escape when SUID. |
| **Q39** | **A** | L4 | `Cert: RHCSA` | Permissions | Directory `r` lists entries while `x` traverses paths. |
| **Q40** | **B** | L4 | `Cert: Shell-Bash` | Pipelines | NUL-delimited streams prevent whitespace filename splitting. |
| **Q41** | **A** | L5 | `Cert: RHCSA` | RH124 U7 | 2770 sets rwx for owner/group, zero for others, and setgid group inheritance. |
| **Q42** | **A** | L5 | `Cert: CompTIA-Sec+` | Hardening | Defense in depth limits blast radius if a service is compromised. |
| **Q43** | **C** | L5 | `Cert: Shell-Bash` | IR Triage | Streaming CLI filters process gigabytes cleanly in constant memory. |
| **Q44** | **D** | L5 | `Cert: Shell-Bash` | Style | Direct file argument avoids extra process overhead. |
| **Q45** | **B** | L5 | `Cert: Roadmap-Cyber` | Threat Hunting | Unauthorized SUID binaries are a classic Linux privilege-escalation backdoor. |
| **Q46** | **C** | L5 | `Cert: RHCSA` | RH124 U7 | Sticky bit prevents cross-user deletion or symlink hijacking inside shared scratch. |
| **Q47** | **A** | L5 | `Cert: RHCSA` | RH124 U4 | Local docs match exact installed binary versions offline. |
| **Q48** | **C** | L5 | `Cert: CompTIA-Sec+` | Hardening | Anyone reading `/etc/shadow` can run offline GPU cracking against user password hashes. |
| **Q49** | **A** | L5 | `Cert: Roadmap-Cyber` | Logging | Consistent delimiters make incident triage reliable under pressure. |
| **Q50** | **D** | L5 | `Cert: RHCSA` | Privilege | Linux ignores SUID on interpreted scripts anyway; scoped `sudo` logs every action cleanly. |
