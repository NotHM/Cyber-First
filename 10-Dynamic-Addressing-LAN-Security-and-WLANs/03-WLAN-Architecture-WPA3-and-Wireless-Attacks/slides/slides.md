---
title: "Unit 10 · Lesson 10.3: WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense"
theme: night
transition: slide
---

# Cyber-First
## Unit 10 · Lesson 10.3
### WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense

> `CCNA SRWE U12–U13` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack
- **Lesson Objective:** Design interference-free enterprise Wi-Fi channels, deploy WPA3-SAE/Enterprise auth, and hunt Evil Twin/deauth threats.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **DHCP Snooping Trust Boundary:** Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`.
- **Dynamic ARP Inspection (DAI):** Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table.
- **Split-MAC CAPWAP Architecture:** Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247.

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
