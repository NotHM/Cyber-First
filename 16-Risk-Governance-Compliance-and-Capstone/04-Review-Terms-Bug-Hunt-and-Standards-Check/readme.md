# Lesson 16.4 — Unit 16 Review, Vocabulary Terms, Bug Hunt & Final Certification Check

> **Unit 16:** [Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone](../readme.md) · **Standards:** `CompTIA Sec+ Final Review`

## Learning Focus

Verify SLE/ALE math, regulatory scopes, NIST CSF 2.0 maturity scoring, and compliance artifacts.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CompTIA Sec+ Final Review`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 16 Worked Demo] Quantitative Risk SLE / ALE")
av, ef, aro = 100000.0, 0.40, 0.50
sle = av * ef
ale = sle * aro
print(f"SLE=${sle:,.2f} -> ALE=${ale:,.2f}/yr")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 16 Bash Demo] Control Summary Counter"
printf "CTRL1:PASS\nCTRL2:PASS\nCTRL3:FAIL\n" | grep -c ":PASS$"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-16/STUDENT_WALKTHROUGH.md)
