---
title: "Unit 09 · Lesson 9.4: Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 09 · Lesson 9.4
### Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

> `CCNA SRWE Review` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Native VLAN Leap & The Broadcast Storm Meltdown
- **Lesson Objective:** Diagnose native VLAN leaks, passive-passive EtherChannel deadlocks, and suboptimal STP roots.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Why Ethernet Frames Have No TTL:** Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse.
- **EtherChannel (`802.3ad` LACP):** Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks.
- **LACP `active` vs `passive` Modes:** `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails.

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
