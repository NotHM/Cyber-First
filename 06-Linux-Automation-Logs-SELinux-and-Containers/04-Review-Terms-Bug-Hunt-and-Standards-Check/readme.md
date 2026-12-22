# Lesson 6.4 — Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check

> **Unit 06:** [Linux Automation, Logging, Storage, SELinux, Firewalld & Containers](../readme.md) · **Standards:** `RHCSA EX200 Review`

## Learning Focus

Solve `restorecon` vs `mv`, `--permanent` firewalld, and NTP/journald forensic defects.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `RHCSA EX200 Review`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 06 Bash Demo] SELinux + Journald Check"
printf "SELinux=Enforcing Storage=persistent\n" | grep -q "Enforcing" && echo "MAC Enforcement Ready"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-06/STUDENT_WALKTHROUGH.md)
