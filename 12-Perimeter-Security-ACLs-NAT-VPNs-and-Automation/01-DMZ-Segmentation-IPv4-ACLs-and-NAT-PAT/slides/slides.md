---
title: "Unit 12 · Lesson 12.1: DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT"
theme: night
transition: slide
---

# Cyber-First
## Unit 12 · Lesson 12.1
### DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT

> `CCNA ENSA U3–U7` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak
- **Lesson Objective:** Filter border traffic accurately with ordered top-down ACLs, eliminate dead/shadowed rules, and multiplex private IPs via PAT.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **ACL Top-Down First-Match & Implicit Deny:** Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom.
- **Standard vs Extended ACL Numbers & Logic:** Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source).
- **Shadowed ACL Rule Defect:** A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached.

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
