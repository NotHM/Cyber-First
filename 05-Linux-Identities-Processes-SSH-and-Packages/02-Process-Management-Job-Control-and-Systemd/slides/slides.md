---
title: "Unit 05 · Lesson 5.2: Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)"
theme: night
transition: slide
---

# Cyber-First
## Unit 05 · Lesson 5.2
### Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)

> `RHCSA RH124 U8–9 · Shell-Bash` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Rogue UID-0 Account & The Brute-Forced SSH Bastion
- **Lesson Objective:** Inspect CPU/load averages, manage foreground/background jobs (`bg`/`fg`/`nohup`), send `SIGTERM`/`SIGKILL`, and control `systemd` units.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`usermod -aG wheel alice`:** Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups.
- **`SIGTERM (15)` vs `SIGKILL (9)`:** `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel.
- **Job Control: `&`, `jobs`, `fg`, `bg`, `nohup`:** `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 05 Bash Demo] SSH Bastion Config Lint"
printf "PermitRootLogin no\nPasswordAuthentication no\n" | grep -q "^PermitRootLogin no$" && echo "Root SSH Disabled"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-05/`.
