# Unit 13 — Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Volume 4: Zero Trust, SecOps Forensics, Ethical Hacking & GRC Capstone**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** CompTIA Security+ (U1–U4) -> SY0-601/701 · roadmap.sh Cyber Security (Auth/Crypto/PKI)

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-13-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-13/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach

Once an attacker phished a single VPN password on an older castle-and-moat LAN, every internal server trusted them blindly—and worse, the internal portal hashed passwords with unsalted SHA-1 while an expired TLS certificate triggered browser warnings staff clicked straight past. Today you engineer Zero Trust Policy Decision Points, Kerberos/SAML/OIDC federation, salted PBKDF2/Argon2 hashing, and full X.509/PKI trust verification.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 13 ENGINEERING WORKFLOW                 |
+-------------------------------------------------------------------------+
|  1. Pre-Unit Baseline  -->  2. Paper Worksheet (Offline Proofs/Tracing) |
|         |                                     |                         |
|         v                                     v                         |
|  3. Lessons .1 to .3   -->  4. Lesson .4 Tiered Bug Hunt & Quiz 1/2    |
|         |                                     |                         |
|         v                                     v                         |
|  5. Red -> Green TDD Labs (Python & Bash) --> 6. Lesson .5 Studio Demo  |
+-------------------------------------------------------------------------+
```

---

## 2. Five-Lesson Study Map

| Lesson | Topic & Focus | Standards | Quick Links |
|---|---|---|---|
| `13.1` | [CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses](./01-CIA-Triad-Threat-Actors-OSINT-and-Social-Engineering/readme.md) | CompTIA Sec+ U1 | [Plan](./01-CIA-Triad-Threat-Actors-OSINT-and-Social-Engineering/lesson-plan.md) · [Worksheet](./01-CIA-Triad-Threat-Actors-OSINT-and-Social-Engineering/student-lesson.md) · [Slides](./01-CIA-Triad-Threat-Actors-OSINT-and-Social-Engineering/slides/slides.md) |
| `13.2` | [IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls](./02-IAM-AAA-Kerberos-SSO-Zero-Trust-and-Physical-Security/readme.md) | CompTIA Sec+ U2–U3 | [Plan](./02-IAM-AAA-Kerberos-SSO-Zero-Trust-and-Physical-Security/lesson-plan.md) · [Worksheet](./02-IAM-AAA-Kerberos-SSO-Zero-Trust-and-Physical-Security/student-lesson.md) · [Slides](./02-IAM-AAA-Kerberos-SSO-Zero-Trust-and-Physical-Security/slides/slides.md) |
| `13.3` | [Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC](./03-Cryptography-Salted-Hashing-PKI-and-Secure-Protocols/readme.md) | CompTIA Sec+ U4 | [Plan](./03-Cryptography-Salted-Hashing-PKI-and-Secure-Protocols/lesson-plan.md) · [Worksheet](./03-Cryptography-Salted-Hashing-PKI-and-Secure-Protocols/student-lesson.md) · [Slides](./03-Cryptography-Salted-Hashing-PKI-and-Secure-Protocols/slides/slides.md) |
| `13.4` | [Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | Security+ Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `13.5` | [Applied Cases (case1–case4) & Zero Trust + Crypto Suite Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | Security+ Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 13.1 — CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses

**Standards:** `CompTIA Sec+ U1`  
**Summary:** Evaluate Confidentiality, Integrity, Availability, actor profiles, ethical OSINT, and human-layer phishing defenses.

When engineers skip foundational mental models in `CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (13.1)
1. State the exact invariant or specification governing `CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 13.2 — IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls

**Standards:** `CompTIA Sec+ U2–U3`  
**Summary:** Enforce least privilege, continuous device+identity verification (Zero Trust PDP/PEP), SSO federation, and physical mantraps.

Building resilient systems means designing defensively at the boundary. In Lesson `13.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`13.2`)

```python
import hashlib, hmac
print("[Unit 13 Worked Demo] PBKDF2-SHA256 & Constant-Time Digest")
salt = b"cyber-first-demo"
d = hashlib.pbkdf2_hmac("sha256", b"CorrectPass", salt, 10000)
print("64-hex digest verified:", hmac.compare_digest(d, d), d.hex()[:16] + "...")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 13 Bash Demo] TLS Modern Cipher Audit"
printf "TLSv1.3 AES-GCM-SHA256\n" | grep -qE "TLSv1\.(2|3)" && echo "TLS Modern Policy OK"
```

### Lesson 13.3 — Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC

**Standards:** `CompTIA Sec+ U4`  
**Summary:** Apply AES-GCM, ECC, constant-time HMAC verification, X.509 certificate chain validation, and DNSSEC/TLS 1.3.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 13 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-13/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 13.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 13`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `CIA Triad + Non-Repudiation` | Confidentiality (privacy), Integrity (tamper detection), Availability (uptime), Non-Repudiation (undeniable digital proof). | L1 Remember | `CompTIA-Sec+` | Principles |
| `Threat Actor Profiles` | APT (state-sponsored persistent), Cybercriminal (profit), Hacktivist (ideology), Insider (trusted abuse), Script Kiddie. | L2 Understand | `CompTIA-Sec+` | Threats |
| `Phishing, Vishing & Smishing` | Deceptive lures via Email (phishing), Voice call (vishing), or SMS text (smishing) stealing credentials/MFA. | L1 Remember | `CompTIA-Sec+` | Social Eng |
| `AAA Framework` | Identification (who you claim), Authentication (proof), Authorization (permissions), Accounting (audit logs). | L1 Remember | `CompTIA-Sec+` | IAM |
| `RADIUS vs TACACS+` | RADIUS (UDP) encrypts password only, combines Auth+Authz; TACACS+ (TCP) encrypts full packet and separates Auth/Authz/Acct. | L2 Understand | `CompTIA-Sec+` | IAM |
| `Kerberos Architecture (KDC, TGT, TGS)` | Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys. | L2 Understand | `CompTIA-Sec+` | IAM |
| `SAML 2.0 vs OAuth 2.0 vs OIDC` | SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0). | L2 Understand | `CompTIA-Sec+` | Federation |
| `MFA Factor Categories` | Knowledge (password/PIN), Possession (FIDO2 key/smartcard), Inherence (biometrics), plus Location/Context. | L1 Remember | `CompTIA-Sec+` | Authentication |
| `FIDO2 / WebAuthn Phishing Resistance` | Origin-bound asymmetric cryptographic challenge stops fake lookalike login sites from relaying credentials cleanly. | L3 Apply | `CompTIA-Sec+` | Authentication |
| `Zero Trust Core Architecture` | Never trust implicitly, always verify explicitly: Control Plane (PDP/Policy Engine) + Data Plane (PEP enforcing per-request). | L2 Understand | `CompTIA-Sec+` | Zero Trust |
| `Least Privilege vs Separation of Duties` | Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud. | L2 Understand | `CompTIA-Sec+` | Access Control |
| `RBAC vs ABAC vs MAC` | RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels. | L2 Understand | `CompTIA-Sec+` | Access Control |
| `Physical Controls: Mantrap & Bollards` | Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming. | L1 Remember | `CompTIA-Sec+` | Physical |
| `Symmetric vs Asymmetric Crypto` | Symmetric (AES-256-GCM, ChaCha20) fast bulk encryption with shared key; Asymmetric (RSA, ECC/Ed25519) key exchange & signatures. | L2 Understand | `CompTIA-Sec+` | Cryptography |
| `Perfect Forward Secrecy (PFS / ECDHE)` | Uses ephemeral Diffie-Hellman keys per session so future theft of server long-term private key NEVER decrypts old captures. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| `Hash vs Encryption` | Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting. | L1 Remember | `CompTIA-Sec+` | Cryptography |
| `Why Slow Salted KDFs (`PBKDF2`/`Argon2id`)` | Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| ``hmac.compare_digest` Timing Defense` | Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels. | L3 Apply | `Roadmap-Cyber` | Cryptography |
| `PKI Trust Hierarchy (Root/Int CA)` | Offline Root CA signs online Intermediate CAs, which sign server leaf certs—limiting damage if one CA revokes. | L2 Understand | `CompTIA-Sec+` | PKI |
| `CRL vs OCSP vs OCSP Stapling` | CRL publishes bulk revoked serials; OCSP queries CA live; OCSP Stapling lets web server attach CA-signed timestamped status natively. | L2 Understand | `CompTIA-Sec+` | PKI |
| `TLS 1.3 Upgrades Over TLS 1.2` | Drops weak RSA key transport, RC4, SHA-1, and renegotiation; enforces 1-RTT PFS handshakes cleanly. | L2 Understand | `CompTIA-Sec+` | Protocols |
| `DNSSEC vs DNS-over-HTTPS (DoH)` | DNSSEC signs DNS zone records for authenticity (`Integrity`); DoH/DoT encrypt DNS queries in transit (`Confidentiality`). | L2 Understand | `Roadmap-Cyber` | Protocols |
| `Confidential vs Secret Key Rules` | Symmetric encryption/decryption share one secret key; Asymmetric signs with Private key (verified by Public) and encrypts with Public. | L2 Understand | `CompTIA-Sec+` | Cryptography |
| `Faraday Cage & TEMPEST Shielding` | Conductive mesh blocks RF emanations and wireless eavesdropping around classified/testing rooms. | L1 Remember | `CompTIA-Sec+` | Physical |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Two Buttons Meme — Authentication Hygiene**  
> - *Naive / Broken Habit:* Storing unsalted MD5/SHA-1 hashes checked with naive `==` inside a flat castle-and-moat VPN.  
> - *Cyber-First Engineering Standard:* Enforcing per-user CSPRNG salts + PBKDF2/Argon2id + `hmac.compare_digest` + MFA & Zero Trust PDP checks.

### Tier 1 — Fast Unsalted Hash (`hashlib.sha256(pw)`) for Passwords

```text
digest = hashlib.sha256(password.encode()).hexdigest()
```

> **Root Cause & Fix:** GPUs hash billions of unsalted SHA-256 digests per second! Always enforce unique 16+ byte salts + slow KDF (`pbkdf2_hmac` / `Argon2id`).

### Tier 2 — Timing Side-Channel via Naive `==` Digest Compare

```text
if computed_hmac == expected_hmac: allow()
```

> **Root Cause & Fix:** Byte-by-byte string `==` leaks matching prefix timing! Use constant-time `hmac.compare_digest(a, b)` for MAC/hash comparison.

### Tier 3 — Skipping CRL/OCSP Revocation & Issuer Link Checks in PKI

```text
Checking only `leaf_cert.subject == hostname` without `revoked` status or chain links
```

> **Root Cause & Fix:** Allows compromised or revoked certificates to impersonate production TLS endpoints silently.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-13/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 13`.

- **Question 1 Drill:** List the **CIA Triad** pillars (`______________`, `________`, `____________`) plus **Non-Repudiation**.
- **Question 2 Drill:** Which Zero Trust motto replaces implicit internal LAN trust? (`_____________ , _____________`)
- **Question 3 Drill:** Which cryptographic DNS extension prevents forged DNS cache spoofing using digital signatures? (`______`)

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-13/`):

```bash
python3 13-Security-Architecture-IAM-Zero-Trust-and-PKI/02-IAM-AAA-Kerberos-SSO-Zero-Trust-and-Physical-Security/code/lesson_demo.py
bash 13-Security-Architecture-IAM-Zero-Trust-and-PKI/03-Cryptography-Salted-Hashing-PKI-and-Secure-Protocols/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-13/test_lab.py -v && bash 0-student_files/unit-13/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Salted PBKDF2 & Constant-Time Verifier:** Store random-salted 100k-iteration SHA-256 PBKDF2 digests verified with `hmac.compare_digest`.
- **`case2` — Zero Trust Policy Decision Point (PDP):** Deny access unless identity auth, MFA verification, compliant device posture, and RBAC align.
- **`case3` — X.509 PKI Chain & Revocation Validator:** Verify validity timestamps, revocation status, and unbroken issuer->subject trust links.
- **`case4` — RADIUS vs TACACS+ & SSO Matrix:** Design AAA and FIDO2 phishing-resistant MFA architectures across campus networks.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-04/ch-13-unit-13.md).
