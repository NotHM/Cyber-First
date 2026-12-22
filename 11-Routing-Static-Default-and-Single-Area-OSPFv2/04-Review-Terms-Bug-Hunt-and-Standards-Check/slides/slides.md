---
title: "Unit 11 · Lesson 11.4: Unit 11 Review, Vocabulary Terms, Bug Hunt & Routing Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 11 · Lesson 11.4
### Unit 11 Review, Vocabulary Terms, Bug Hunt & Routing Check

> `CCNA SRWE/ENSA Review` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency
- **Lesson Objective:** Resolve EXSTART MTU locks, floating route mistakes, and wildcard mask inverse errors.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OSPF `EXSTART` Stuck Root Cause:** Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets.
- **Wildcard Mask (`255.255.255.255 - Netmask`):** Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`).
- **CEF (Cisco Express Forwarding):** Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts.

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
