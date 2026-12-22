# Lesson 14.1 — Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)

> **Unit 14:** [Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics](../readme.md) · **Standards:** `CompTIA Sec+ U5–U7`

## Learning Focus

Apply OWASP parameterized queries, HTML escaping, path-traversal jails, EDR/DLP controls, and Cloud S3/IAM least privilege.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CompTIA Sec+ U5–U7`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 14 Bash Demo] Portable SHA-256 Digest Helper"
if command -v shasum >/dev/null 2>&1; then printf "demo" | shasum -a 256; else printf "demo" | sha256sum; fi
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-14/STUDENT_WALKTHROUGH.md)
