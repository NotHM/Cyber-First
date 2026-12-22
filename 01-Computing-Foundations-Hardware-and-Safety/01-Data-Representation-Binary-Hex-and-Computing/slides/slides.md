---
title: "Unit 01 · Lesson 1.1: Data Representation, Binary/Hex, Units & Computing Basics"
theme: night
transition: slide
---

# Cyber-First
## Unit 01 · Lesson 1.1
### Data Representation, Binary/Hex, Units & Computing Basics

> `ITF+ U1–U2` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 450-Watt Smoke Test & The Missing Terabyte
- **Lesson Objective:** Convert binary, decimal, and hex; distinguish KiB/MiB/GiB vs KB/MB/GB; compare primitive types and compiled vs interpreted execution.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Bit vs Byte vs Nibble:** 1 bit = 0 or 1; 1 nibble = 4 bits (1 hex digit); 1 byte = 8 bits (0..255).
- **Decimal 255 in Binary and Hex:** 11111111 base 2 and 0xFF base 16.
- **KiB vs KB:** 1 KiB = 1,024 bytes (2^10); 1 KB = 1,000 bytes (10^3).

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
