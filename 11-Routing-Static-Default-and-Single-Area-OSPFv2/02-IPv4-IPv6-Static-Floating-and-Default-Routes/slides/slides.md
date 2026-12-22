---
title: "Unit 11 · Lesson 11.2: IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes"
theme: night
transition: slide
---

# Cyber-First
## Unit 11 · Lesson 11.2
### IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes

> `CCNA SRWE U15–U16` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency
- **Lesson Objective:** Engineer deterministic branch paths, default gateways of last resort, and automatic floating backup failovers.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OSPFv2 Type & Multicast Addresses:** Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`.
- **OSPF Area 0 (`Backbone`):** Single-area OSPFv2 places all participating routers inside backbone Area `0`.
- **OSPF Metric (`Cost = RefBW / BW`):** Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ!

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
