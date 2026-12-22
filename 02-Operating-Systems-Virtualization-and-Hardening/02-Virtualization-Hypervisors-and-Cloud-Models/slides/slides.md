---
title: "Unit 02 · Lesson 2.2: Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro"
theme: night
transition: slide
---

# Cyber-First
## Unit 02 · Lesson 2.2
### Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro

> `A+ U6 · Roadmap Virtualization` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overcommitted Hypervisor & The Unpatched Kiosk
- **Lesson Objective:** Differentiate Type-1 (ESXi/Proxmox) vs Type-2 (VirtualBox/VMware Workstation), HostOS vs GuestOS, and cloud IaaS/PaaS/SaaS.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Parameterized SQL Query (?):** Separates SQL syntax from data values, neutralizing SQL injection attacks.
- **Relational DB Primary vs Foreign Key:** Primary key uniquely identifies a row; foreign key enforces referential link to another table.
- **7-Step Malware Removal Step 1:** Investigate and verify malware symptoms before disabling anything blindly.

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
