# Lesson 16.3 — Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone

> **Unit 16:** [Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone](../readme.md) · **Standards:** `ADE NetSec · Roadmap-Cyber`

## Learning Focus

Automate baseline compliance reporting cleanly, compete ethically in CTFs, and package your GitHub cybersecurity portfolio.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `ADE NetSec · Roadmap-Cyber`.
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
