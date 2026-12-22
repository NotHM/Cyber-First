---
title: "Unit 05 · Lesson 5.5: Applied Cases (case1–case4) & Linux Bastion Verifier Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 05 · Lesson 5.5
### Applied Cases (case1–case4) & Linux Bastion Verifier Demo Day

> `RHCSA Capstone` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Rogue UID-0 Account & The Brute-Forced SSH Bastion
- **Lesson Objective:** Deliver an automated Linux host, account, service, and OpenSSH compliance verifier.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`df -h` vs `du -sh`:** `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage.
- **`free -m` Memory Output:** Reports physical RAM, buffers/page-cache, `available` memory, and swap usage.
- **`passwd -l` vs `passwd -u`:** Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly.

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
