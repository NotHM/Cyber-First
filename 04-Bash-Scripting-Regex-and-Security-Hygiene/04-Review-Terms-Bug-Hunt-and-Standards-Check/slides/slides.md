---
title: "Unit 04 · Lesson 4.4: Unit 04 Review, Vocabulary Terms, Bug Hunt & Standards Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 04 · Lesson 4.4
### Unit 04 Review, Vocabulary Terms, Bug Hunt & Standards Check

> `Shell-Bash & ITF+` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unquoted `$TARGET` Wipeout & The Midnight Regex False Positive
- **Lesson Objective:** Hunt unquoted-var, subshell-pipe, and password-policy flaws across 3 tiered challenges.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **BRE vs ERE Regex (`grep` vs `grep -E`):** ERE enables `+`, `?`, `|`, `()` without backslash escaping required in Basic Regex.
- **Regex Anchors `^` and `$`:** `^` anchors match start of string/line; `$` anchors end—prevents partial bypasses.
- **`source script.sh` vs `./script.sh`:** `source` runs in the CURRENT shell (modifying its vars/cwd); `./script.sh` runs in a subshell.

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
