---
title: "Unit 09 · Lesson 9.5: Applied Cases (case1–case4) & Core Switch Fabric Verifier Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 09 · Lesson 9.5
### Applied Cases (case1–case4) & Core Switch Fabric Verifier Demo Day

> `CCNA SRWE Capstone` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Native VLAN Leap & The Broadcast Storm Meltdown
- **Lesson Objective:** Build and validate a complete L2/L3 VLAN trunk, STP root, and EtherChannel auditor.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Double-Tagging VLAN Hopping:** Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN.
- **Switch Management Plane Hardening:** Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2.
- **Layer 2 SVI `no switchport` Port:** Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 09 Bash Demo] Trunk Native VLAN Sanity Check"
N1=99; N2=99
[[ "$N1" == "$N2" && "$N1" != "1" ]] && echo "Trunk Native VLAN Safe ($N1)"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-09/`.
