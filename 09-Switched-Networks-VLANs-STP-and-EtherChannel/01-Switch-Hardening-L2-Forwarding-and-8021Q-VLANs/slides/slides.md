---
title: "Unit 09 · Lesson 9.1: Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs"
theme: night
transition: slide
---

# Cyber-First
## Unit 09 · Lesson 9.1
### Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs

> `CCNA SRWE U1–U3` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Native VLAN Leap & The Broadcast Storm Meltdown
- **Lesson Objective:** Secure switch management planes via SSH and dedicated SVIs, trace MAC learning, and isolate broadcast domains with 802.1Q VLAN trunks.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **IEEE 802.1Q Tag Size & Placement:** Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames.
- **Broadcast Domain vs Collision Domain:** A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain.
- **Native VLAN Security Best Practice:** Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends.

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
