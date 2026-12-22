---
title: "Unit 03 · Lesson 3.4: Unit 03 Review, Vocabulary Terms, Bug Hunt & Standards Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 03 · Lesson 3.4
### Unit 03 Review, Vocabulary Terms, Bug Hunt & Standards Check

> `Shell-Bash & RH124` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The `0040` Owner Lockout & The 2 AM Auth Log Pipeline
- **Lesson Objective:** Debug `2>&1` ordering, `0040` precedence, and broken `uniq` pipelines.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`tr '[:lower:]' '[:upper:]'`:** Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin.
- **`sed 's/old/new/g'`:** Stream editor replacing regex patterns across lines without opening an interactive editor.
- **Wildcard `*` vs `?` vs `[...]` vs `{a,b}`:** `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 03 Bash Demo] Pipe & Log Counting"
printf "AUTH_FAIL\nAUTH_OK\nAUTH_FAIL\n" | grep -c "^AUTH_FAIL$"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-03/`.
