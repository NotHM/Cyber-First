---
title: "Unit 08 · Lesson 8.5: Applied Cases (case1–case4) & Campus Network Design Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 08 · Lesson 8.5
### Applied Cases (case1–case4) & Campus Network Design Demo Day

> `CCNA ITN U17 Capstone` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Overlapping Subnet Collision & The `169.254` Mystery
- **Lesson Objective:** Deliver a full VLSM allocator, scope classifier, and small-network hardening verifier.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`nslookup` / `dig` Purpose:** Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues.
- **`netstat -an` / `ss -tulpn`:** Lists active listening TCP/UDP ports, connection states, and owning local processes.
- **Secure vs Cleartext Port Pairs:** Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP.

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
