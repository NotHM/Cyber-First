---
title: "Unit 05 · Lesson 5.4: Unit 05 Review, Vocabulary Terms, Bug Hunt & RH124 Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 05 · Lesson 5.4
### Unit 05 Review, Vocabulary Terms, Bug Hunt & RH124 Check

> `RHCSA RH124 Review` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Rogue UID-0 Account & The Brute-Forced SSH Bastion
- **Lesson Objective:** Diagnose `sshd_config` defects, rogue UID-0 accounts, and failed `systemd` daemons.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`rpm -qf` vs `rpm -V`:** `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files.
- **`dnf module enable`:** Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos.
- **`apt` vs `dnf`/`yum`:** `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora.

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
