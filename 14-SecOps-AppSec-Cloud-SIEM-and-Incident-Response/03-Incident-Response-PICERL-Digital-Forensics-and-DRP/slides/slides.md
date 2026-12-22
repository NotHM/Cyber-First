---
title: "Unit 14 · Lesson 14.3: PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)"
theme: night
transition: slide
---

# Cyber-First
## Unit 14 · Lesson 14.3
### PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)

> `CompTIA Sec+ U9–U10` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal
- **Lesson Objective:** Execute PICERL containment/eradication, preserve SHA-256 forensic chains, and size Hot/Warm/Cold DRP sites.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **S3 Bucket Hardening Baseline:** Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access.
- **SIEM vs SOAR:** SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host).
- **Windows Event IDs (`4624/4625/4688`):** `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement.

---

## Worked Python Trace `L3 Apply`

```python
import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 14 Bash Demo] Portable SHA-256 Digest Helper"
if command -v shasum >/dev/null 2>&1; then printf "demo" | shasum -a 256; else printf "demo" | sha256sum; fi
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-14/`.
