---
title: "Unit 13 · Lesson 13.2: IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls"
theme: night
transition: slide
---

# Cyber-First
## Unit 13 · Lesson 13.2
### IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls

> `CompTIA Sec+ U2–U3` · `ITS/CIS 202B · Year 2 Semester 2`

---

## Lesson Hook & Why It Matters

- **Unit Challenge:** The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach
- **Lesson Objective:** Enforce least privilege, continuous device+identity verification (Zero Trust PDP/PEP), SSO federation, and physical mantraps.
- **Bloom's Target:** `L1` Remember -> `L3` Apply -> `L5` Evaluate

---

## Core Concept Spotlight `L2 Understand`

- **Kerberos Architecture (KDC, TGT, TGS):** Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys.
- **SAML 2.0 vs OAuth 2.0 vs OIDC:** SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0).
- **MFA Factor Categories:** Knowledge (password/PIN), Possession (FIDO2 key/smartcard), Inherence (biometrics), plus Location/Context.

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
