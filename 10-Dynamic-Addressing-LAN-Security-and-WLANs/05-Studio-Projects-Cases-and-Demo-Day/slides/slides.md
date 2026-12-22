---
title: "Unit 10 · Lesson 10.5: Applied Cases (case1–case4) & Campus LAN/WLAN Posture Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 10 · Lesson 10.5
### Applied Cases (case1–case4) & Campus LAN/WLAN Posture Demo Day

> `CCNA SRWE Capstone` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack
- **Lesson Objective:** Demonstrate an integrated switch access-hardening and Evil-Twin wireless verifier.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **IPv6 Duplicate Address Detection (`DAD`):** Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions.
- **VRRP vs GLBP:** VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways.
- **Static DAI ARP ACLs:** For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 10 Bash Demo] WLAN Security Profile Filter"
printf "security=WPA3-SAE\nwps=disabled\n" | grep -q "WPA3-SAE" && echo "WPA3 Profile Verified"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-10/`.
