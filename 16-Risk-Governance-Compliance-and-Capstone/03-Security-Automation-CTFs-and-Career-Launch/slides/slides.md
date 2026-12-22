---
title: "Unit 16 · Lesson 16.3: Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone"
theme: night
transition: slide
---

# Cyber-First
## Unit 16 · Lesson 16.3
### Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone

> `ADE NetSec · Roadmap-Cyber` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit
- **Lesson Objective:** Automate baseline compliance reporting cleanly, compete ethically in CTFs, and package your GitHub cybersecurity portfolio.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Third-Party / Supply-Chain & SBOM:** Assess vendor posture via SOC 2/ISO audits, require Software Bill of Materials (`SBOM`), and verify signed artifacts.
- **Vendor Agreements (`SLA/NDA/MOU/ISA/BPA`):** SLA (uptime guarantee), NDA (confidentiality), MOU (intent), ISA (interconnection rules), BPA (business partnership).
- **GDPR Scope & 72-Hour Rule:** Protects EU resident personal data globally; grants Right to Erasure/Access and demands breach reporting within 72 hours.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 16 Worked Demo] Quantitative Risk SLE / ALE")
av, ef, aro = 100000.0, 0.40, 0.50
sle = av * ef
ale = sle * aro
print(f"SLE=${sle:,.2f} -> ALE=${ale:,.2f}/yr")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 16 Bash Demo] Control Summary Counter"
printf "CTRL1:PASS\nCTRL2:PASS\nCTRL3:FAIL\n" | grep -c ":PASS$"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-16/`.
