---
title: "Unit 01 · Lesson 1.2: Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing"
theme: night
transition: slide
---

# Cyber-First
## Unit 01 · Lesson 1.2
### Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing

> `ITF+ U3 · A+ U2–3` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 450-Watt Smoke Test & The Missing Terabyte
- **Lesson Objective:** Specify motherboards, CPU caches, DDR4/DDR5 RAM, UEFI Secure Boot, cooling airflow, and 1.25x PSU wattage budgets.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **PSU 1.25x Headroom Rule:** Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency.
- **RAID 0 Fault Tolerance:** Zero drives; striping maximizes throughput but losing 1 drive loses 100% of data.
- **RAID 1 Mirroring:** Usable capacity = 1 drive (50% on 2 drives); survives drive_count - 1 failures.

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
