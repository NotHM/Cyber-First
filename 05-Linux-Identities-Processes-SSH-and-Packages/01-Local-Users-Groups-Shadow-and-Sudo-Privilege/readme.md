# Lesson 5.1 — Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`

> **Unit 05:** [Linux Identities, Processes, Services, OpenSSH & Packages](../readme.md) · **Standards:** `RHCSA RH124 U6`

## Learning Focus

Create/lock users and groups, inspect `/etc/shadow` hashes, enforce password aging (`chage`), and configure least-privilege `visudo`.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `RHCSA RH124 U6`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 05 Bash Demo] SSH Bastion Config Lint"
printf "PermitRootLogin no\nPasswordAuthentication no\n" | grep -q "^PermitRootLogin no$" && echo "Root SSH Disabled"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-05/STUDENT_WALKTHROUGH.md)
