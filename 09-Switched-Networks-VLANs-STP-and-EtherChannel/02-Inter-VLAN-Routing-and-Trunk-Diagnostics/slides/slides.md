---
title: "Unit 09 · Lesson 9.2: Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits"
theme: night
transition: slide
---

# Cyber-First
## Unit 09 · Lesson 9.2
### Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits

> `CCNA SRWE U4` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Native VLAN Leap & The Broadcast Storm Meltdown
- **Lesson Objective:** Route cleanly between segmented VLANs using 802.1Q subinterfaces and L3 switch SVIs while eliminating native and allowed-VLAN mismatches.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Disable DTP (`switchport nonegotiate`):** Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames.
- **Router-on-a-Stick (ROAS):** Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth.
- **Layer 3 Switch SVI (`interface vlan X`):** Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable.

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
