# Lesson 13.1 — CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses

> **Unit 13:** [Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI](../readme.md) · **Standards:** `CompTIA Sec+ U1`

## Learning Focus

Evaluate Confidentiality, Integrity, Availability, actor profiles, ethical OSINT, and human-layer phishing defenses.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CompTIA Sec+ U1`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
import hashlib, hmac
print("[Unit 13 Worked Demo] PBKDF2-SHA256 & Constant-Time Digest")
salt = b"cyber-first-demo"
d = hashlib.pbkdf2_hmac("sha256", b"CorrectPass", salt, 10000)
print("64-hex digest verified:", hmac.compare_digest(d, d), d.hex()[:16] + "...")
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 13 Bash Demo] TLS Modern Cipher Audit"
printf "TLSv1.3 AES-GCM-SHA256\n" | grep -qE "TLSv1\.(2|3)" && echo "TLS Modern Policy OK"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-13/STUDENT_WALKTHROUGH.md)
