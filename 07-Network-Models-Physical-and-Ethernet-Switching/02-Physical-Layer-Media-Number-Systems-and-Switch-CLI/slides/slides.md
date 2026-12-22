---
title: "Unit 07 · Lesson 7.2: Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI"
theme: night
transition: slide
---

# Cyber-First
## Unit 07 · Lesson 7.2
### Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI

> `CCNA ITN U2, U4–5` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 180-Meter Copper Drop & The Rogue Gateway MAC
- **Lesson Objective:** Compare Cat6a UTP, MMF, SMF, Wi-Fi/BLE; convert decimal/binary/hex; configure initial switch hostnames/passwords/banners.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **48-Bit MAC Address Structure:** 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID.
- **Broadcast MAC Address:** `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port.
- **Switch CAM (MAC) Learning Rule:** Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 07 Worked Demo] Ethernet OUI & CAM Learning")
mac = "00:1a:2b:cc:dd:ee"
print(f"MAC={mac.upper()} -> OUI={mac[:8].upper()} | CAM binds MAC -> IngressPort")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 07 Bash Demo] L2 Switch Banner & MAC Lint"
printf "NO Telnet / SSHv2 Enabled\n" | grep -q "SSHv2" && echo "Management Plane Hardened"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-07/`.
