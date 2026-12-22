---
title: "Unit 11 · Lesson 11.5: Applied Cases (case1–case4) & OSPF SPF Routing Solver Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 11 · Lesson 11.5
### Applied Cases (case1–case4) & OSPF SPF Routing Solver Demo Day

> `CCNA Routing Capstone` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency
- **Lesson Objective:** Validate longest-prefix routing, floating static failover, and Dijkstra OSPF solver.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OSPF Authentication (`MD5` / `HMAC-SHA`):** Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks.
- **`show ip ospf neighbor` (`FULL` vs `2WAY`):** `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers.
- **IPv6 Static Unicast (`ipv6 route`):** Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface.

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
