---
title: "Unit 04 · Lesson 4.5: Applied Cases (case1–case4) & Bash Linter + Log Triage Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 04 · Lesson 4.5
### Applied Cases (case1–case4) & Bash Linter + Log Triage Demo Day

> `Shell-Bash Capstone` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unquoted `$TARGET` Wipeout & The Midnight Regex False Positive
- **Lesson Objective:** Present an automated Bash script safety linter, regex IOC extractor, and CIA gate.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Authentication vs Authorization vs Accounting:** AuthN = who you are; AuthZ = what you can access; Accounting = logs of what you did.
- **Password Length vs Complexity:** Long passphrases (>=12-16 chars) resist brute-force better than short symbol substitutions.
- **MFA Factor Categories:** Something you know (PIN), something you have (FIDO2 key), something you are (biometric).

---

## Worked Python Trace `L3 Apply`

```python
import re
print("[Unit 04 Worked Demo] Strict Bash & ERE Matcher")
pat = re.compile(r"^192\.168\.(\d{1,3})\.(\d{1,3})$")
for sample in ("192.168.10.25", "192.168.10.25.9"):
    print(sample, "-> strict fullmatch:", bool(pat.fullmatch(sample)))
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 04 Bash Demo] Strict Unofficial Mode + Regex"
line="192.168.10.25"
[[ "$line" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]] && echo "Valid IPv4 pattern: $line"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-04/`.
