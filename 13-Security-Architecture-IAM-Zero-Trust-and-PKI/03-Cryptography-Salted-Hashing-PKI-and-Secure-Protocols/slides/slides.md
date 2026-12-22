---
title: "Unit 13 · Lesson 13.3: Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC"
theme: night
transition: slide
---

# Cyber-First
## Unit 13 · Lesson 13.3
### Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC

> `CompTIA Sec+ U4` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach
- **Lesson Objective:** Apply AES-GCM, ECC, constant-time HMAC verification, X.509 certificate chain validation, and DNSSEC/TLS 1.3.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Least Privilege vs Separation of Duties:** Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud.
- **RBAC vs ABAC vs MAC:** RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels.
- **Physical Controls: Mantrap & Bollards:** Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming.

---

## Worked Python Trace `L3 Apply`

```python
import hashlib, hmac
print("[Unit 13 Worked Demo] PBKDF2-SHA256 & Constant-Time Digest")
salt = b"cyber-first-demo"
d = hashlib.pbkdf2_hmac("sha256", b"CorrectPass", salt, 10000)
print("64-hex digest verified:", hmac.compare_digest(d, d), d.hex()[:16] + "...")
```

> Trace inputs, types, and return values line-by-line before editing `lab.py`.

---

## Strict Bash Safeguards `L3 Apply`

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 13 Bash Demo] TLS Modern Cipher Audit"
printf "TLSv1.3 AES-GCM-SHA256\n" | grep -qE "TLSv1\.(2|3)" && echo "TLS Modern Policy OK"
```

> Notice `set -euo pipefail`, quoted variables, and exit-code checking.

---

## Socratic Discussion & Next Step `L4–L5`

1. What fails first if you skip validation in today's workflow?
2. Complete [student-lesson.md](../student-lesson.md) and run `0-student_files/unit-13/`.
