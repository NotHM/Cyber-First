---
title: "Unit 08 · Lesson 8.4: Unit 08 Review, Vocabulary Terms, Bug Hunt & CCNA ITN Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 08 · Lesson 8.4
### Unit 08 Review, Vocabulary Terms, Bug Hunt & CCNA ITN Check

> `CCNA ITN Comprehensive` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overlapping Subnet Collision & The `169.254` Mystery
- **Lesson Objective:** Diagnose APIPA failures, VLSM overlaps, missing default gateways, and legacy cleartext ports.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **ICMP `ping` vs `traceroute`:** `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop.
- **IPv4 TTL / IPv6 Hop Limit:** Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops.
- **DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`):** `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification.

---

## Worked Python Trace `L3 Apply`

```python
import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 08 Bash Demo] Exposed Port Inventory Filter"
printf "22/tcp SSH\n23/tcp Telnet\n443/tcp HTTPS\n" | grep -E "^(23)/" || true
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-08/`.
