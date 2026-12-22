---
title: "Unit 05 · Lesson 5.1: Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`"
theme: night
transition: slide
---

# Cyber-First
## Unit 05 · Lesson 5.1
### Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`

> `RHCSA RH124 U6` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Rogue UID-0 Account & The Brute-Forced SSH Bastion
- **Lesson Objective:** Create/lock users and groups, inspect `/etc/shadow` hashes, enforce password aging (`chage`), and configure least-privilege `visudo`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`/etc/passwd` vs `/etc/shadow`:** `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only.
- **UID 0 Meaning:** User ID 0 always represents the Linux superuser (root) regardless of username string.
- **`/sbin/nologin` Shell:** Rejects interactive logins politely while allowing daemon/service accounts to own files and run services.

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
