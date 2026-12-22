---
title: "Unit 06 · Lesson 6.4: Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 06 · Lesson 6.4
### Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check

> `RHCSA EX200 Review` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Broken Web Root Context & The Vanished Reboot Logs
- **Lesson Objective:** Solve `restorecon` vs `mv`, `--permanent` firewalld, and NTP/journald forensic defects.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Stratis vs VDO:** Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage.
- **`tuned-adm active`:** Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`).
- **`rd.break` Boot Target Recovery:** Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`.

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
