---
title: "Unit 05 · Lesson 5.3: OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT"
theme: night
transition: slide
---

# Cyber-First
## Unit 05 · Lesson 5.3
### OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT

> `RHCSA RH124 U10–12, U14` · `ITS/CIS 102 · Year 1 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Rogue UID-0 Account & The Brute-Forced SSH Bastion
- **Lesson Objective:** Deploy Ed25519 keys, disable root/password SSH logins, inspect/configure NICs with `nmcli`, and manage packages via `dnf`/`rpm`/`apt`.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **`sshd -t` Pre-Flight Check:** Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session.
- **`ssh-keygen -t ed25519`:** Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`).
- **`~/.ssh/authorized_keys` Mode:** Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login.

---

## Worked Python Trace `L3 Apply`

```python
print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 05 Bash Demo] SSH Bastion Config Lint"
printf "PermitRootLogin no\nPasswordAuthentication no\n" | grep -q "^PermitRootLogin no$" && echo "Root SSH Disabled"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-05/`.
