---
title: "Unit 02 · Lesson 2.5: Applied Cases (case1–case4) & Semester 1 PC/OS Capstone"
theme: night
transition: slide
---

# Cyber-First
## Unit 02 · Lesson 2.5
### Applied Cases (case1–case4) & Semester 1 PC/OS Capstone

> `A+ U15 Build Capstone` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overcommitted Hypervisor & The Unpatched Kiosk
- **Lesson Objective:** Deliver an integrated hypervisor capacity, SQLite patch audit, and endpoint hardening gate.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Safe Mode Diagnostic Boot:** Loads minimal drivers and disables startup items to isolate crashes or remove persistent malware.
- **Virtual Memory / Pagefile / Swap:** Disk-backed overflow extending physical RAM; excessive swapping degrades performance severely.
- **App Store / Repo Code Signing:** Cryptographic publisher signatures preventing tampered binaries from executing silently.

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
