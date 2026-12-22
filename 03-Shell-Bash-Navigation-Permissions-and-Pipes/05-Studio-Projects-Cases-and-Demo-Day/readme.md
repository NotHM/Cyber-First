# Lesson 3.5 — Applied Cases (case1–case4) & POSIX Permission Auditor Demo Day

> **Unit 03:** [Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes](../readme.md) · **Standards:** `Shell-Bash Capstone`

## Learning Focus

Deliver an automated POSIX filesystem permission auditor and log pipeline.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `Shell-Bash Capstone`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 03 Bash Demo] Pipe & Log Counting"
printf "AUTH_FAIL\nAUTH_OK\nAUTH_FAIL\n" | grep -c "^AUTH_FAIL$"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-03/STUDENT_WALKTHROUGH.md)
