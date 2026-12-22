---
title: "Unit 12 · Lesson 12.3: Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation"
theme: night
transition: slide
---

# Cyber-First
## Unit 12 · Lesson 12.3
### Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation

> `CCNA ENSA U12–U14` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak
- **Lesson Objective:** Separate SDN control vs forwarding planes and automate multi-device configs safely with REST APIs and idempotent code.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **IKEv2 (`UDP 500/4500`) Phase Role:** Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`).
- **QoS Marking (`DSCP EF 46`) & Queuing:** Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups.
- **Traffic Policing vs Shaping:** `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues.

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
