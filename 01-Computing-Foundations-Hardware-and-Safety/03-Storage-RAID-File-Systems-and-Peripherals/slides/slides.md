---
title: "Unit 01 · Lesson 1.3: Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety"
theme: night
transition: slide
---

# Cyber-First
## Unit 01 · Lesson 1.3
### Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety

> `ITF+ U3 · A+ U5,10,13` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 450-Watt Smoke Test & The Missing Terabyte
- **Lesson Objective:** Calculate RAID usable capacity/tolerance, select NTFS/APFS/ext4/XFS/exFAT, configure printers/peripherals, and apply ESD/OSHA/EPA rules.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **RAID 10 (1+0):** Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy.
- **NTFS vs exFAT vs ext4 vs APFS:** NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB).
- **FAT32 Max Single File Size:** 4 GiB minus 1 byte limit — use exFAT or NTFS for VM images and forensic dumps.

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
