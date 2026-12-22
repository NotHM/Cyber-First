---
title: "Unit 16 · Lesson 16.1: Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001"
theme: night
transition: slide
---

# Cyber-First
## Unit 16 · Lesson 16.1
### Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001

> `CompTIA Sec+ U11–U12` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit
- **Lesson Objective:** Calculate SLE/ALE ROI decisions, score NIST CSF 2.0 maturity across 6 functions, and manage vendor/supply-chain SBOM risk.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Single Loss Expectancy (`SLE = AV * EF`):** Expected dollar loss from ONE occurrence (`Asset Value x Exposure Factor percentage`).
- **Annualized Loss Expectancy (`ALE = SLE * ARO`):** Expected yearly dollar loss (`SLE x Annualized Rate of Occurrence`). Buy mitigation if `ALE_saving > control_cost`.
- **Qualitative vs Quantitative Risk:** Qualitative scores High/Medium/Low rapidly via Likelihood x Impact matrices; Quantitative models objective dollar `ALE` cost-benefit.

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
