---
title: "Unit 08 · Lesson 8.3: TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening"
theme: night
transition: slide
---

# Cyber-First
## Unit 08 · Lesson 8.3
### TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening

> `CCNA ITN U14–17` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overlapping Subnet Collision & The `169.254` Mystery
- **Lesson Objective:** Compare TCP 3-way handshake vs UDP, classify IANA port ranges, contrast NAS vs SAN storage, and harden small office routers.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **TCP 3-Way Handshake:** `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams.
- **TCP vs UDP Use Cases:** TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP).
- **IANA Port Ranges (`0–65535`):** `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral.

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
