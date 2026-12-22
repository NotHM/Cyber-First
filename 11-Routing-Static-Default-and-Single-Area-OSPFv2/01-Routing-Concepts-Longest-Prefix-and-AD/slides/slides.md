---
title: "Unit 11 · Lesson 11.1: Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF"
theme: night
transition: slide
---

# Cyber-First
## Unit 11 · Lesson 11.1
### Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF

> `CCNA SRWE U14` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency
- **Lesson Objective:** Predict exact forwarding decisions using prefix specificity, AD hierarchy, and CEF hardware tables.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Longest Prefix Match (LPM) Rule:** Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric.
- **Administrative Distance (AD):** Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`.
- **Floating Static Route:** Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops.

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
