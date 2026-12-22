---
title: "Unit 06 · Lesson 6.2: Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair"
theme: night
transition: slide
---

# Cyber-First
## Unit 06 · Lesson 6.2
### Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair

> `RHCSA RH124 U13 · RH134 U3, U7–10` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Broken Web Root Context & The Vanished Reboot Logs
- **Lesson Objective:** Configure persistent journald + chrony NTP sync, partition/swap/Stratis/VDO/NFS mounts, and recover failed boots/fstab/root passwords.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`firewall-cmd --permanent --add-service=https`:** Writes rule to persistent firewalld zone config; requires `--reload` to take effect.
- **Persistent `journald` Path:** Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots.
- **`chronyd` / `chronyc tracking`:** Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation.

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
