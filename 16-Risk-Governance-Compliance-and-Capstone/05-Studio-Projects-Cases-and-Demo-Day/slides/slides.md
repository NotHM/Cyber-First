---
title: "Unit 16 · Lesson 16.5: Applied Cases (case1–case4) & 2-Year Cyber-First Capstone Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 16 · Lesson 16.5
### Applied Cases (case1–case4) & 2-Year Cyber-First Capstone Demo Day

> `Cyber-First Capstone` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit
- **Lesson Objective:** Present an integrated quantitative risk, multi-framework compliance, and NIST CSF 2.0 executive evaluator.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Effective Security Awareness Training:** Role-based simulations (coding for devs, phishing triage for finance, safe lab RoE for students) beating boring once-a-year slides.
- **Jeopardy vs Attack-Defense CTFs:** Jeopardy solves isolated challenge categories (Crypto, Forensics, Linux, Networking); Attack-Defense defends live services while capturing opponent flags.
- **Continuous Monitoring vs Point-in-Time Audit:** Automated telemetry verifies compliance posture daily rather than scrambling for binder screenshots every 12 months.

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
