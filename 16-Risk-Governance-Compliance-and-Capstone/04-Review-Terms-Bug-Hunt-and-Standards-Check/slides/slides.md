---
title: "Unit 16 · Lesson 16.4: Unit 16 Review, Vocabulary Terms, Bug Hunt & Final Certification Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 16 · Lesson 16.4
### Unit 16 Review, Vocabulary Terms, Bug Hunt & Final Certification Check

> `CompTIA Sec+ Final Review` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit
- **Lesson Objective:** Verify SLE/ALE math, regulatory scopes, NIST CSF 2.0 maturity scoring, and compliance artifacts.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **FERPA & COPPA Education/Youth Privacy:** FERPA safeguards student educational records cleanly in US schools; COPPA protects online collection from children under 13.
- **Sarbanes-Oxley (`SOX`) Controls:** Mandates strict financial audit integrity, Separation of Duties, and change-control logs for publicly traded corporations.
- **Data Roles (`Controller vs Processor`):** Controller decides WHY and HOW personal data is processed (school/company); Processor processes it on behalf (`cloud SaaS`).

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
