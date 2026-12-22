---
title: "Unit 14 · Lesson 14.1: Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)"
theme: night
transition: slide
---

# Cyber-First
## Unit 14 · Lesson 14.1
### Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)

> `CompTIA Sec+ U5–U7` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal
- **Lesson Objective:** Apply OWASP parameterized queries, HTML escaping, path-traversal jails, EDR/DLP controls, and Cloud S3/IAM least privilege.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Defense in Depth Layers:** Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels.
- **Antivirus (Signature) vs EDR/XDR (Behavioral):** Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints.
- **DLP (Data Loss Prevention):** Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly.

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
