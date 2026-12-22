---
title: "Unit 10 · Lesson 10.1: DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy"
theme: night
transition: slide
---

# Cyber-First
## Unit 10 · Lesson 10.1
### DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy

> `CCNA SRWE U7–U9` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack
- **Lesson Objective:** Automate IPv4/IPv6 client onboarding cleanly across subnets and prevent single-router gateway outages via HSRP/VRRP.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **DHCPv4 DORA Sequence:** Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge.
- **`ip helper-address` Purpose:** Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server.
- **SLAAC (Stateless Address Autoconfig):** IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID.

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
