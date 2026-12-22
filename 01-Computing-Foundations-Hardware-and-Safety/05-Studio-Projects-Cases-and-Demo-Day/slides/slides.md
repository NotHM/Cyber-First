---
title: "Unit 01 · Lesson 1.5: Applied Cases (case1–case4) & Workstation Specifier Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 01 · Lesson 1.5
### Applied Cases (case1–case4) & Workstation Specifier Demo Day

> `ITF+ & A+ Capstone` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 450-Watt Smoke Test & The Missing Terabyte
- **Lesson Objective:** Build and defend a verified hardware specifier, RAID planner, and safety gate.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **ASCII vs Unicode UTF-8:** ASCII maps 7-bit English text; UTF-8 encodes all global characters backwards-compatible with ASCII.
- **Input vs Output vs Multifunction Device:** Keyboard/scanner (input), monitor/speaker (output), AIO printer-scanner-fax (multifunction).
- **Interpreted vs Compiled Code:** Compiled code translates ahead-of-time to native binary; interpreted code runs line-by-line via runtime.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 01 Worked Demo] Binary/Hex & Hardware Sizing")
n = 42
print(f"Decimal {n} -> Binary {bin(n)} -> Hex {hex(n)}")
psu_w = int(round((125 + 220 + 60) * 1.25))
print(f"Recommended PSU (>=25% headroom): {psu_w} W")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 01 Bash Demo] Hardware & Storage Checklist"
printf "CPU+GPU+Sys Margin >= 25%% -> Verified\n"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-01/`.
