# Lesson 10.2 — LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection

> **Unit 10:** [Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs](../readme.md) · **Standards:** `CCNA SRWE U10–U11`

## Learning Focus

Contain MAC flooding, DHCP starvation/spoofing, and ARP poisoning directly at the access switch edge.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA SRWE U10–U11`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 10 Bash Demo] WLAN Security Profile Filter"
printf "security=WPA3-SAE\nwps=disabled\n" | grep -q "WPA3-SAE" && echo "WPA3 Profile Verified"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-10/STUDENT_WALKTHROUGH.md)
