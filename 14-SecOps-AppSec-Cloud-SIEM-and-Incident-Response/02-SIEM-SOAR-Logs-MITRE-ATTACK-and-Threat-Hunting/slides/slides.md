---
title: "Unit 14 · Lesson 14.2: SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting"
theme: night
transition: slide
---

# Cyber-First
## Unit 14 · Lesson 14.2
### SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting

> `CompTIA Sec+ U8` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal
- **Lesson Objective:** Detect credential compromise, impossible travel, and statistical egress Z-score anomalies across Windows/Linux logs.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **OWASP XSS (`Cross-Site Scripting`) Defense:** Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies.
- **Path Traversal Defense (`realpath` Jail):** Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`.
- **CSRF & SSRF Contrast:** CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`).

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
