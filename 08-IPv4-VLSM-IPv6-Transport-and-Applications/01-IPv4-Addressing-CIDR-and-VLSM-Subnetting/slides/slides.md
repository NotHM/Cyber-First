---
title: "Unit 08 · Lesson 8.1: IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting"
theme: night
transition: slide
---

# Cyber-First
## Unit 08 · Lesson 8.1
### IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting

> `CCNA ITN U8, U11` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overlapping Subnet Collision & The `169.254` Mystery
- **Lesson Objective:** Calculate CIDR network/broadcast/wildcard/usable ranges and pack largest-first VLSM blocks without overlap.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **RFC 1918 Private IPv4 Ranges:** `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet).
- **APIPA Link-Local Range:** `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply.
- **Loopback Address IPv4 & IPv6:** `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire.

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
