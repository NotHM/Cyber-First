# Lesson 2.5 — Applied Cases (case1–case4) & Semester 1 PC/OS Capstone

> **Unit 02:** [Operating Systems, Virtualization & Endpoint Hardening](../readme.md) · **Standards:** `A+ U15 Build Capstone`

## Learning Focus

Deliver an integrated hypervisor capacity, SQLite patch audit, and endpoint hardening gate.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `A+ U15 Build Capstone`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 02 Bash Demo] Endpoint & OS Security Check"
printf "DiskCrypto=ENABLED Firewall=ON PatchDays=3 -> COMPLIANT\n"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-02/STUDENT_WALKTHROUGH.md)
