---
title: "Unit 06 · Lesson 6.5: Applied Cases (case1–case4) & RHCSA Remediation Demo Day"
theme: night
transition: slide
---

# Cyber-First
## Unit 06 · Lesson 6.5
### Applied Cases (case1–case4) & RHCSA Remediation Demo Day

> `RHCSA EX200 Capstone` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Broken Web Root Context & The Vanished Reboot Logs
- **Lesson Objective:** Deliver a full SELinux, firewalld, cron, and journald forensic remediation engine.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Rootless Containers (`podman`):** Runs OCI containers under unprivileged user namespaces without requiring a root daemon.
- **Container Bind Mount `:Z` Option:** Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`).
- **`journalctl -u sshd -p err..alert`:** Queries structured systemd logs filtered by service unit and severity priority.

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
