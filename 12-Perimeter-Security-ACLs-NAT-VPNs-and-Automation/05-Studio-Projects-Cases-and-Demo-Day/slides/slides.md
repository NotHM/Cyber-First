---
title: "Unit 12 · Lesson 12.5: Applied Cases (case1–case4) & Perimeter ACL/NAT/SDN Verifier Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 12 · Lesson 12.5
### Applied Cases (case1–case4) & Perimeter ACL/NAT/SDN Verifier Demo Day

> `CCNA ENSA Capstone` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak
- **Lesson Objective:** Deliver an automated ACL packet-match, shadow-detector, PAT translator, and REST SDN validator.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **REST API (`GET/POST/PUT/DELETE` + JSON):** Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent.
- **Idempotency in Network Automation:** Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates.
- **MPLS & SD-WAN WAN Evolution:** MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G.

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
