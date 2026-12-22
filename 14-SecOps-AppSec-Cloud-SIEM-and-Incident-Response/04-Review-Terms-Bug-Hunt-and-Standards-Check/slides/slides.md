---
title: "Unit 14 · Lesson 14.4: Unit 14 Review, Vocabulary Terms, Bug Hunt & Security+ Ch5–10 Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 14 · Lesson 14.4
### Unit 14 Review, Vocabulary Terms, Bug Hunt & Security+ Ch5–10 Check

> `Security+ Review` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal
- **Lesson Objective:** Debug sibling path-traversal bypasses, noisy SIEM alerts, and mismatched DRP tiers.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Cyber Kill Chain vs Diamond Model:** Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim.
- **PICERL Incident Response Phases:** Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned.
- **Containment: Short-Term vs Long-Term:** Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild.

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
