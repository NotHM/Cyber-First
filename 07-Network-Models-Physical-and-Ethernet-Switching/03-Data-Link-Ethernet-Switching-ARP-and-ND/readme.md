# Lesson 7.3 — Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND

> **Unit 07:** [Network Models, Physical Media, Ethernet Switching & ARP/ND](../readme.md) · **Standards:** `CCNA ITN U6–7, U9`

## Learning Focus

Trace Ethernet 802.3 frame headers, MAC learning/flooding/forwarding, ARP broadcast vs IPv6 Neighbor Discovery, and ARP spoofing.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA ITN U6–7, U9`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 07 Worked Demo] Ethernet OUI & CAM Learning")
mac = "00:1a:2b:cc:dd:ee"
print(f"MAC={mac.upper()} -> OUI={mac[:8].upper()} | CAM binds MAC -> IngressPort")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 07 Bash Demo] L2 Switch Banner & MAC Lint"
printf "NO Telnet / SSHv2 Enabled\n" | grep -q "SSHv2" && echo "Management Plane Hardened"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-07/STUDENT_WALKTHROUGH.md)
