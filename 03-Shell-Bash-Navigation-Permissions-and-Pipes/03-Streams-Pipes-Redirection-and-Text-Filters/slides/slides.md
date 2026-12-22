---
title: "Unit 03 · Lesson 3.3: Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`"
theme: night
transition: slide
---

# Cyber-First
## Unit 03 · Lesson 3.3
### Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`

> `Shell-Bash · RH124 U5` · `ITS/CIS 101 · Year 1 Semester 1`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The `0040` Owner Lockout & The 2 AM Auth Log Pipeline
- **Lesson Objective:** Combine `>`, `>>`, `2>`, `2>&1`, `|`, `$()`, `<()`, `grep`, `cut`, `tr`, `sed`, `awk`, `sort`, `uniq`, and `wc`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Command Substitution `$(cmd)`:** Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly.
- **Process Substitution `<(cmd)`:** Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`).
- **`umask 027` Default File Mode:** Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`.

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
