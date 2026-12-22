---
title: "Unit 07 · Lesson 7.3: Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND"
theme: night
transition: slide
---

# Cyber-First
## Unit 07 · Lesson 7.3
### Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND

> `CCNA ITN U6–7, U9` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 180-Meter Copper Drop & The Rogue Gateway MAC
- **Lesson Objective:** Trace Ethernet 802.3 frame headers, MAC learning/flooding/forwarding, ARP broadcast vs IPv6 Neighbor Discovery, and ARP spoofing.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **ARP (Address Resolution Protocol):** Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses.
- **IPv6 Neighbor Discovery (ND):** Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms).
- **ARP Spoofing / Poisoning:** Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM).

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
