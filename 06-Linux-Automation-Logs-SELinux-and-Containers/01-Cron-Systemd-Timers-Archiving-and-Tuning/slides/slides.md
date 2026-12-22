---
title: "Unit 06 · Lesson 6.1: Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`"
theme: night
transition: slide
---

# Cyber-First
## Unit 06 · Lesson 6.1
### Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`

> `RHCSA RH134 U2, U4–5` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Broken Web Root Context & The Vanished Reboot Logs
- **Lesson Objective:** Schedule 5-field cron jobs and systemd timers, archive/sync files securely (`tar`/`scp`/`rsync`), and tune workloads via `tuned-adm`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **SELinux Enforcing vs Permissive vs Disabled:** Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off.
- **`restorecon -Rv /var/www/html`:** Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!).
- **Why `mv` Breaks SELinux While `cp` Works:** `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`).

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 06 Bash Demo] SELinux + Journald Check"
printf "SELinux=Enforcing Storage=persistent\n" | grep -q "Enforcing" && echo "MAC Enforcement Ready"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-06/`.
