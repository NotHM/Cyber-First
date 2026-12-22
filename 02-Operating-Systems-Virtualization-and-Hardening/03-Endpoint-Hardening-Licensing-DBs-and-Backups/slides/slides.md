---
title: "Unit 02 · Lesson 2.3: Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups"
theme: night
transition: slide
---

# Cyber-First
## Unit 02 · Lesson 2.3
### Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups

> `ITF+ U2, U5 · A+ U8–9, U14` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overcommitted Hypervisor & The Unpatched Kiosk
- **Lesson Objective:** Configure BitLocker/LUKS, least privilege, malware removal methodology, MIT vs GPL licensing, and SQLite asset audits.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Least Privilege Standard Account:** Daily users run without admin rights, prompting UAC/sudo only for explicit administrative tasks.
- **Windows Registry vs Linux /etc:** Windows stores system/app config in hierarchical Registry hives; Linux uses plain-text files in /etc.
- **VM Snapshot vs Full Backup:** Snapshots capture delta disk state for quick rollback; they are NOT independent backups against hardware loss.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 02 Bash Demo] Endpoint & OS Security Check"
printf "DiskCrypto=ENABLED Firewall=ON PatchDays=3 -> COMPLIANT\n"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-02/`.
