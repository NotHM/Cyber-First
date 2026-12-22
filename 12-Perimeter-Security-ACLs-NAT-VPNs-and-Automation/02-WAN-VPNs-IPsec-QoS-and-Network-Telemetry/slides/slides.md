---
title: "Unit 12 · Lesson 12.2: WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)"
theme: night
transition: slide
---

# Cyber-First
## Unit 12 · Lesson 12.2
### WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)

> `CCNA ENSA U8–U11` · `ITS/CIS 202A · Year 2 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak
- **Lesson Objective:** Encrypt WAN tunnels via IKEv2/IPsec ESP, prioritize voice via QoS DSCP, and harden telemetry with NTP/Syslog/SNMPv3 authPriv.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Inside Local vs Inside Global NAT Address:** `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet.
- **PAT (NAT Overload):** Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers.
- **Static 1:1 NAT vs Dynamic NAT:** Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing.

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
