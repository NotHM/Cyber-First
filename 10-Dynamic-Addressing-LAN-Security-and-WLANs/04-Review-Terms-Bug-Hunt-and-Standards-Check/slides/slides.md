---
title: "Unit 10 · Lesson 10.4: Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 10 · Lesson 10.4
### Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

> `CCNA SRWE Review` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack
- **Lesson Objective:** Debug rogue DHCP servers, DAI misconfigurations, and downgraded WLAN beacons.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **WPA3-Enterprise (`802.1X` / RADIUS):** Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase.
- **Protected Management Frames (`PMF / 802.11w`):** Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3).
- **Evil Twin AP Attack:** Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception.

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
