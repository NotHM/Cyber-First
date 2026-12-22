# Lesson 10.3 — WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense

> **Unit 10:** [Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs](../readme.md) · **Standards:** `CCNA SRWE U12–U13`

## Learning Focus

Design interference-free enterprise Wi-Fi channels, deploy WPA3-SAE/Enterprise auth, and hunt Evil Twin/deauth threats.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA SRWE U12–U13`.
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
