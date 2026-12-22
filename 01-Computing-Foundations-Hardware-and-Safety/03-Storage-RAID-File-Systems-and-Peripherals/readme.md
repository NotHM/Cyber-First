# Lesson 1.3 — Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety

> **Unit 01:** [Computing Foundations, Data Representation, Hardware & Safety](../readme.md) · **Standards:** `ITF+ U3 · A+ U5,10,13`

## Learning Focus

Calculate RAID usable capacity/tolerance, select NTFS/APFS/ext4/XFS/exFAT, configure printers/peripherals, and apply ESD/OSHA/EPA rules.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `ITF+ U3 · A+ U5,10,13`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 01 Worked Demo] Binary/Hex & Hardware Sizing")
n = 42
print(f"Decimal {n} -> Binary {bin(n)} -> Hex {hex(n)}")
psu_w = int(round((125 + 220 + 60) * 1.25))
print(f"Recommended PSU (>=25% headroom): {psu_w} W")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 01 Bash Demo] Hardware & Storage Checklist"
printf "CPU+GPU+Sys Margin >= 25%% -> Verified\n"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-01/STUDENT_WALKTHROUGH.md)
