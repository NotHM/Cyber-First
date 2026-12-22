---
title: "Unit 03 · Lesson 3.1: Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)"
theme: night
transition: slide
---

# Cyber-First
## Unit 03 · Lesson 3.1
### Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)

> `Shell-Bash · RH124 U1–4` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The `0040` Owner Lockout & The 2 AM Auth Log Pipeline
- **Lesson Objective:** Compare bash/zsh/dash/fish/PowerShell, navigate absolute vs relative paths, use tab completion/history, and query `man` & `info`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Standard File Descriptors 0, 1, 2:** 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages).
- **chmod rwx Numeric Values:** r (read) = 4, w (write) = 2, x (execute / dir cd) = 1.
- **Directory x (Execute) Bit Meaning:** Allows traversing (`cd` into) a directory and accessing known filenames inside.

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
