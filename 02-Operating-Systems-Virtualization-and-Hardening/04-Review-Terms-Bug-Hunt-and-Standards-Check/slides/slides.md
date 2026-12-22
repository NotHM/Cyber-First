---
title: "Unit 02 · Lesson 2.4: Unit 02 Review, Vocabulary Terms, Bug Hunt & Troubleshooting"
theme: night
transition: slide
---

# Cyber-First
## Unit 02 · Lesson 2.4
### Unit 02 Review, Vocabulary Terms, Bug Hunt & Troubleshooting

> `A+ 7-Step Methodology` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overcommitted Hypervisor & The Unpatched Kiosk
- **Lesson Objective:** Apply CompTIA's 7-step malware removal & troubleshooting workflow and solve 3 tiered OS/VM/SQL bugs.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Software Compatibility Mode:** Allows legacy apps to run under emulated older OS API versions or sandboxed containers.
- **SQL vs NoSQL Use Case:** Relational SQL enforces rigid ACID tables; NoSQL stores flexible JSON documents/key-values at scale.
- **SaaS vs PaaS vs IaaS:** SaaS=managed app (Office 365); PaaS=managed runtime; IaaS=rented VMs/networks.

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
