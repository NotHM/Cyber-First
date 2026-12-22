---
title: "Unit 01 · Lesson 1.4: Unit 01 Review, Vocabulary Terms, Bug Hunt & Standards Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 01 · Lesson 1.4
### Unit 01 Review, Vocabulary Terms, Bug Hunt & Standards Check

> `ITF+ & A+ Review` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 450-Watt Smoke Test & The Missing Terabyte
- **Lesson Objective:** Prosecute 3 tiered hardware/binary/safety bugs, drill 24+ terms, and verify paper-first formulas.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **EPA Li-Ion Battery Disposal:** Never trash or crush swollen Li-ion cells; isolate in sand/fire bin and route to EPA battery recycler.
- **R2 / e-Stewards Certification:** Certified e-waste recyclers preventing lead, mercury, and cadmium landfill contamination.
- **CPU Cache Hierarchy:** L1 (fastest/smallest per core) -> L2 -> L3 (shared) -> System RAM -> NVMe SSD.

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
