---
title: "Unit 09 · Lesson 9.3: Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel"
theme: night
transition: slide
---

# Cyber-First
## Unit 09 · Lesson 9.3
### Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel

> `CCNA SRWE U5–U6` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Native VLAN Leap & The Broadcast Storm Meltdown
- **Lesson Objective:** Prevent L2 broadcast storms via BID root election, protect edge ports, and bond redundant links cleanly with LACP EtherChannel.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Designated Port vs Alternate Port:** Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops.
- **Rapid PVST+ (`802.1w`) Advantage:** Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D.
- **PortFast (`spanning-tree portfast`):** Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays.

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
