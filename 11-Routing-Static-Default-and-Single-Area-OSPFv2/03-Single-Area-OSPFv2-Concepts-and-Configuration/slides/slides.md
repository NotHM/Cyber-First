---
title: "Unit 11 · Lesson 11.3: Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening"
theme: night
transition: slide
---

# Cyber-First
## Unit 11 · Lesson 11.3
### Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening

> `CCNA ENSA U1–U2` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency
- **Lesson Objective:** Build multi-router dynamic OSPF topologies, tune 10Gbps reference bandwidth, secure neighbors, and suppress LAN Hellos.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OSPF Router-ID Election Priority:** 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP.
- **DR / BDR Election on Multiaccess LAN:** Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins.
- **`passive-interface default` Hardening:** Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 11 Worked Demo] Longest Prefix Match Precedence")
candidates = [("10.0.0.0/8", 1), ("10.50.1.0/24", 110)]
print("Winner for 10.50.1.9:", max(candidates, key=lambda c: int(c[0].split("/")[1])))
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 11 Bash Demo] OSPF Passive-Default Check"
printf "passive-interface default\nrouter-id 1.1.1.1\n" | grep -q "passive-interface default" && echo "OSPF Edge Safe"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-11/`.
