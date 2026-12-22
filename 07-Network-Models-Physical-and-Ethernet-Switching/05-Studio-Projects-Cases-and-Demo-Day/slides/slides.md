---
title: "Unit 07 · Lesson 7.5: Applied Cases (case1–case4) & L2 Telemetry Simulator Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 07 · Lesson 7.5
### Applied Cases (case1–case4) & L2 Telemetry Simulator Demo Day

> `CCNA ITN Capstone` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 180-Meter Copper Drop & The Rogue Gateway MAC
- **Lesson Objective:** Demonstrate an Ethernet CAM switch simulator, cable selector, and ARP spoof detector.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Frame Check Sequence (FCS):** 4-byte CRC trailer in Ethernet frames detecting corrupted bits in transit.
- **OUI (Organizationally Unique Identifier):** First 3 bytes (24 bits) of a MAC identifying hardware manufacturer (IEEE assigned).
- **Crosstalk vs EMI:** Crosstalk is bleed between adjacent copper pairs (reduced by twisting); EMI comes from motors/fluorescent fixtures.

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
