---
title: "Unit 16 · Lesson 16.2: Privacy Laws (GDPR/HIPAA/PCI/FERPA/SOX), Security Awareness & Stakeholder Briefs"
theme: night
transition: slide
---

# Cyber-First
## Unit 16 · Lesson 16.2
### Privacy Laws (GDPR/HIPAA/PCI/FERPA/SOX), Security Awareness & Stakeholder Briefs

> `CompTIA Sec+ U13–U14` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit
- **Lesson Objective:** Map data classifications to regulatory obligations, communicate KPI/KRI risk to executives, and build human security culture.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **NIST CSF 2.0 Six Core Functions:** `Govern` (new top-level 2.0), `Identify`, `Protect`, `Detect`, `Respond`, `Recover`.
- **NIST RMF (`SP 800-37`) Lifecycle:** Prepare -> Categorize -> Select -> Implement -> Assess -> Authorize (`ATO`) -> Monitor continuously.
- **ISO/IEC 27001 ISMS Standard:** International auditable specification for building, operating, and continually auditing an Information Security Management System (`ISMS`).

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
