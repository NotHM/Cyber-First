---
title: "Unit 07 · Lesson 7.4: Unit 07 Review, Vocabulary Terms, Bug Hunt & Layer 1–2 Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 07 · Lesson 7.4
### Unit 07 Review, Vocabulary Terms, Bug Hunt & Layer 1–2 Check

> `CCNA ITN U1–7, U9` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 180-Meter Copper Drop & The Rogue Gateway MAC
- **Lesson Objective:** Diagnose physical attenuation, duplex mismatches, and conflicting ARP MAC bindings.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Straight-Through vs Auto-MDIX:** Auto-MDIX automatically senses TX/RX pairs on modern Gigabit Ethernet ports.
- **CSMA/CD Role:** Legacy half-duplex Ethernet collision detection; eliminated on modern full-duplex switched links.
- **Switch Initial Hardening Commands:** `hostname`, `enable secret`, `service password-encryption`, `banner motd`, `transport input ssh`.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 07 Worked Demo] Ethernet OUI & CAM Learning")
mac = "00:1a:2b:cc:dd:ee"
print(f"MAC={mac.upper()} -> OUI={mac[:8].upper()} | CAM binds MAC -> IngressPort")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 07 Bash Demo] L2 Switch Banner & MAC Lint"
printf "NO Telnet / SSHv2 Enabled\n" | grep -q "SSHv2" && echo "Management Plane Hardened"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-07/`.
