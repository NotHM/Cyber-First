---
title: "Unit 08 · Lesson 8.2: IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)"
theme: night
transition: slide
---

# Cyber-First
## Unit 08 · Lesson 8.2
### IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)

> `CCNA ITN U10, U12–13` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overlapping Subnet Collision & The `169.254` Mystery
- **Lesson Objective:** Compress/expand 128-bit IPv6 addresses, distinguish `2000::/3` vs `fe80::/10`, configure basic router interfaces, and run `ping`/`traceroute`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Wildcard Mask Formula:** Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`).
- **RFC 3021 `/31` Point-to-Point Links:** Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`.
- **IPv6 Link-Local (`fe80::/10`):** Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops.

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
