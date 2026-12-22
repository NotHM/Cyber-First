---
title: "Unit 07 · Lesson 7.1: Network Topologies, Protocols & OSI vs TCP/IP Encapsulation"
theme: night
transition: slide
---

# Cyber-First
## Unit 07 · Lesson 7.1
### Network Topologies, Protocols & OSI vs TCP/IP Encapsulation

> `CCNA ITN U1, U3` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 180-Meter Copper Drop & The Rogue Gateway MAC
- **Lesson Objective:** Contrast Star, Ring, Bus, Mesh, and Spine-Leaf topologies; trace all 7 OSI layers vs 4 TCP/IP layers and PDUs.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OSI 7 Layers (Bottom-Up):** 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application.
- **TCP/IP 4 Layers:** Network Access, Internet, Transport, Application.
- **Encapsulation vs De-encapsulation:** Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7.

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
