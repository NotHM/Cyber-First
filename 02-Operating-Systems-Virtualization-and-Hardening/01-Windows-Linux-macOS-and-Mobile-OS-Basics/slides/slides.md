---
title: "Unit 02 · Lesson 2.1: Workstation, Server, Mobile & Embedded OS Architecture"
theme: night
transition: slide
---

# Cyber-First
## Unit 02 · Lesson 2.1
### Workstation, Server, Mobile & Embedded OS Architecture

> `ITF+ U1 · A+ U4, U7, U12` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overcommitted Hypervisor & The Unpatched Kiosk
- **Lesson Objective:** Compare Windows, Linux, macOS, iOS, Android, and RTOS; navigate GUI and CLI management tools.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Type-1 vs Type-2 Hypervisor:** Type-1 (bare-metal: ESXi, Proxmox, Hyper-V) runs directly on hardware; Type-2 (VirtualBox) runs atop HostOS.
- **HostOS vs GuestOS:** HostOS controls physical hardware; GuestOS runs inside virtualized hardware provided by the hypervisor.
- **3-2-1 Backup Strategy:** 3 total copies, on 2 different media types, with at least 1 copy stored offsite/offline.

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
