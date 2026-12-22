---
title: "Unit 06 · Lesson 6.3: SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers"
theme: night
transition: slide
---

# Cyber-First
## Unit 06 · Lesson 6.3
### SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers

> `RHCSA RH134 U6, U11–13` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Broken Web Root Context & The Vanished Reboot Logs
- **Lesson Objective:** Manage SELinux modes/contexts/booleans/port labels, enforce `firewalld` zones, automate installs with Kickstart, and deploy rootless Podman containers.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`tar -czf` vs `tar -xzf` vs `tar -tzf`:** `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename.
- **`rsync -avz` Advantage:** Transfers only changed delta blocks incrementally over SSH while preserving attributes.
- **`/etc/fstab` UUID Safety:** Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly.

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
