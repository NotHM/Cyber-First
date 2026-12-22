---
title: "Unit 03 · Lesson 3.2: POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards"
theme: night
transition: slide
---

# Cyber-First
## Unit 03 · Lesson 3.2
### POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards

> `Shell-Bash · RH124 U3, U7` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The `0040` Owner Lockout & The 2 AM Auth Log Pipeline
- **Lesson Objective:** Convert symbolic/octal modes, trace owner-first precedence, manage hard vs symbolic links, and master `* ? [...] {...}` globs.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **1xxx Sticky Bit (`/tmp` = 1777):** In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files.
- **POSIX Precedence Trap (`0040`):** Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group.
- **Hard Link vs Symbolic (Soft) Link:** Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string.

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
