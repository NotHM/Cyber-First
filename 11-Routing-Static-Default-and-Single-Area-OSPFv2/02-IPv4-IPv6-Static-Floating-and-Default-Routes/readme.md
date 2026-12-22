# Lesson 11.2 — IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes

> **Unit 11:** [Routing Architecture, Static/Default Routes & Single-Area OSPFv2](../readme.md) · **Standards:** `CCNA SRWE U15–U16`

## Learning Focus

Engineer deterministic branch paths, default gateways of last resort, and automatic floating backup failovers.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA SRWE U15–U16`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 11 Worked Demo] Longest Prefix Match Precedence")
candidates = [("10.0.0.0/8", 1), ("10.50.1.0/24", 110)]
print("Winner for 10.50.1.9:", max(candidates, key=lambda c: int(c[0].split("/")[1])))
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 11 Bash Demo] OSPF Passive-Default Check"
printf "passive-interface default\nrouter-id 1.1.1.1\n" | grep -q "passive-interface default" && echo "OSPF Edge Safe"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-11/STUDENT_WALKTHROUGH.md)
