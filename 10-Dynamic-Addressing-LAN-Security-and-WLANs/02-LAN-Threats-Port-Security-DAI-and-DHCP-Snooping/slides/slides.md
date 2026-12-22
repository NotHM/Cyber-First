---
title: "Unit 10 · Lesson 10.2: LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection"
theme: night
transition: slide
---

# Cyber-First
## Unit 10 · Lesson 10.2
### LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection

> `CCNA SRWE U10–U11` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack
- **Lesson Objective:** Contain MAC flooding, DHCP starvation/spoofing, and ARP poisoning directly at the access switch edge.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **HSRP Preemption (`standby 1 preempt`):** Allows a recovered higher-priority router to reclaim the Active gateway role automatically.
- **CAM Table Overflow Attack:** Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports.
- **Switch Port Security (`max`, `sticky`):** Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs.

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
