---
title: "Unit 13 · Lesson 13.1: CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses"
theme: night
transition: slide
---

# Cyber-First
## Unit 13 · Lesson 13.1
### CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses

> `CompTIA Sec+ U1` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach
- **Lesson Objective:** Evaluate Confidentiality, Integrity, Availability, actor profiles, ethical OSINT, and human-layer phishing defenses.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **CIA Triad + Non-Repudiation:** Confidentiality (privacy), Integrity (tamper detection), Availability (uptime), Non-Repudiation (undeniable digital proof).
- **Threat Actor Profiles:** APT (state-sponsored persistent), Cybercriminal (profit), Hacktivist (ideology), Insider (trusted abuse), Script Kiddie.
- **Phishing, Vishing & Smishing:** Deceptive lures via Email (phishing), Voice call (vishing), or SMS text (smishing) stealing credentials/MFA.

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
