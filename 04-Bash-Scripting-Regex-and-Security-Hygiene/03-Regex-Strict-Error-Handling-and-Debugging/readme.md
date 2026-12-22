# Lesson 4.3 — BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene

> **Unit 04:** [Bash Scripting, Regular Expressions, Debugging & Security Hygiene](../readme.md) · **Standards:** `Shell-Bash · ITF+ U4–U5`

## Learning Focus

Author ERE patterns for IPv4/CVEs, harden scripts with `trap`/`bash -n`/`shellcheck`, and apply CIA Triad + password/MFA rules.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `Shell-Bash · ITF+ U4–U5`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
import re
print("[Unit 04 Worked Demo] Strict Bash & ERE Matcher")
pat = re.compile(r"^192\.168\.(\d{1,3})\.(\d{1,3})$")
for sample in ("192.168.10.25", "192.168.10.25.9"):
    print(sample, "-> strict fullmatch:", bool(pat.fullmatch(sample)))
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 04 Bash Demo] Strict Unofficial Mode + Regex"
line="192.168.10.25"
[[ "$line" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]] && echo "Valid IPv4 pattern: $line"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-04/STUDENT_WALKTHROUGH.md)
