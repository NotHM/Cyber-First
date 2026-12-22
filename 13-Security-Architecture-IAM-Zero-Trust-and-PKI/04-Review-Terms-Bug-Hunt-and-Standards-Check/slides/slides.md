---
title: "Unit 13 · Lesson 13.4: Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check"
theme: night
transition: slide
---

# Cyber-First
## Unit 13 · Lesson 13.4
### Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check

> `Security+ Review` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach
- **Lesson Objective:** Debug timing leaks, weak password KDFs, broken X.509 chains, and Zero Trust policy holes.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Hash vs Encryption:** Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting.
- **Why Slow Salted KDFs (`PBKDF2`/`Argon2id`):** Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically.
- **`hmac.compare_digest` Timing Defense:** Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels.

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
