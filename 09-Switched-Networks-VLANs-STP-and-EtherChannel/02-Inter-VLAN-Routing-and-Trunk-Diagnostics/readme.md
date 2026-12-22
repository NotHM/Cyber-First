# Lesson 9.2 — Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits

> **Unit 09:** [Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel](../readme.md) · **Standards:** `CCNA SRWE U4`

## Learning Focus

Route cleanly between segmented VLANs using 802.1Q subinterfaces and L3 switch SVIs while eliminating native and allowed-VLAN mismatches.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA SRWE U4`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 09 Bash Demo] Trunk Native VLAN Sanity Check"
N1=99; N2=99
[[ "$N1" == "$N2" && "$N1" != "1" ]] && echo "Trunk Native VLAN Safe ($N1)"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-09/STUDENT_WALKTHROUGH.md)
