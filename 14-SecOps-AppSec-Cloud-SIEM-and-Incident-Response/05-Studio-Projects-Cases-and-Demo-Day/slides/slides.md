---
title: "Unit 14 · Lesson 14.5: Applied Cases (case1–case4) & SIEM/OWASP/DFIR Suite Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 14 · Lesson 14.5
### Applied Cases (case1–case4) & SIEM/OWASP/DFIR Suite Demo Day

> `Security+ Capstone` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal
- **Lesson Objective:** Deliver a complete SIEM correlator, OWASP sanitizer, forensic SHA-256 sealer, and Cloud/DRP verifier.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Legal Hold vs Data Retention:** Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence.
- **RPO vs RTO Definitions:** `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime.
- **Hot vs Warm vs Cold DRP Site:** `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO).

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
