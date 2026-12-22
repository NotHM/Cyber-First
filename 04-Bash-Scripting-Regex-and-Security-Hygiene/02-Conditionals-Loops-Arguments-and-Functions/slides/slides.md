---
title: "Unit 04 · Lesson 4.2: Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions"
theme: night
transition: slide
---

# Cyber-First
## Unit 04 · Lesson 4.2
### Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions

> `Shell-Bash · RH134 U1` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unquoted `$TARGET` Wipeout & The Midnight Regex False Positive
- **Lesson Objective:** Handle positional args cleanly with `"$@"` and `shift`, write reusable functions, and check string/numeric/file-test operators.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`$#`, `$0`, `$?`, `$$`:** `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID.
- **`trap 'rm -rf "$TMP"' EXIT`:** Registers guaranteed cleanup code running when a script exits normally or via error/signal.
- **`bash -n script.sh` vs `bash -x`:** `-n` validates syntax without running commands; `-x` prints trace of expanded commands live.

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
