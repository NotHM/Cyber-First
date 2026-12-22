---
title: "Unit 12 · Lesson 12.4: Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 12 · Lesson 12.4
### Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check

> `CCNA ENSA Review` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak
- **Lesson Objective:** Audit shadowed firewall rules, NAT translations, IPsec modes, and SNMPv3 baselines.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **NTP Importance in Forensics:** Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines.
- **NetFlow / IPFIX Telemetry:** Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture.
- **CDP vs LLDP:** CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports!

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 12 Bash Demo] SNMPv3 authPriv Policy Audit"
printf "snmp-server group SEC v3 authPriv\n" | grep -q "authPriv" && echo "SNMPv3 Encrypted Telemetry Active"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-12/`.
