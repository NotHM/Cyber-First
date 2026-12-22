# Chapter 13: Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** CompTIA Security+ (U1–U4) -> SY0-601/701 · roadmap.sh Cyber Security (Auth/Crypto/PKI)

## Opening Case & Architecture

Once an attacker phished a single VPN password on an older castle-and-moat LAN, every internal server trusted them blindly—and worse, the internal portal hashed passwords with unsalted SHA-1 while an expired TLS certificate triggered browser warnings staff clicked straight past. Today you engineer Zero Trust Policy Decision Points, Kerberos/SAML/OIDC federation, salted PBKDF2/Argon2 hashing, and full X.509/PKI trust verification.

:::meme
**Two Buttons Meme — Authentication Hygiene**  
- *Broken Approach:* Storing unsalted MD5/SHA-1 hashes checked with naive `==` inside a flat castle-and-moat VPN.  
- *Engineering Standard:* Enforcing per-user CSPRNG salts + PBKDF2/Argon2id + `hmac.compare_digest` + MFA & Zero Trust PDP checks.
:::

## Lessons Overview

- **13.1 — CIA Triad, Threat Actors, OSINT Intelligence & Social Engineering Defenses:** Evaluate Confidentiality, Integrity, Availability, actor profiles, ethical OSINT, and human-layer phishing defenses.
- **13.2 — IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls:** Enforce least privilege, continuous device+identity verification (Zero Trust PDP/PEP), SSO federation, and physical mantraps.
- **13.3 — Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC:** Apply AES-GCM, ECC, constant-time HMAC verification, X.509 certificate chain validation, and DNSSEC/TLS 1.3.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. List the **CIA Triad** pillars (`______________`, `________`, `____________`) plus **Non-Repudiation**.
2. Which Zero Trust motto replaces implicit internal LAN trust? (`_____________ , _____________`)
3. Which cryptographic DNS extension prevents forged DNS cache spoofing using digital signatures? (`______`)
4. **Trace/Refactor:** Contrast `Symmetric (AES-256-GCM)` vs `Asymmetric (RSA/ECC)` vs `KDF (PBKDF2/Argon2)` roles inside one HTTPS/TLS 1.3 handshake.
5. **Proof/Rationale:** Explain why two users with identical passwords MUST produce completely distinct password digests via random per-user salts, AND why slow KDF work factors beat raw SHA-256.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Fast Unsalted Hash (`hashlib.sha256(pw)`) for Passwords:** `digest = hashlib.sha256(password.encode()).hexdigest()` — GPUs hash billions of unsalted SHA-256 digests per second! Always enforce unique 16+ byte salts + slow KDF (`pbkdf2_hmac` / `Argon2id`).
2. **Tier 2 — Timing Side-Channel via Naive `==` Digest Compare:** `if computed_hmac == expected_hmac: allow()` — Byte-by-byte string `==` leaks matching prefix timing! Use constant-time `hmac.compare_digest(a, b)` for MAC/hash comparison.
3. **Tier 3 — Skipping CRL/OCSP Revocation & Issuer Link Checks in PKI:** `Checking only `leaf_cert.subject == hostname` without `revoked` status or chain links` — Allows compromised or revoked certificates to impersonate production TLS endpoints silently.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `CIA Triad + Non-Repudiation` | Confidentiality (privacy), Integrity (tamper detection), Availability (uptime), Non-Repudiation (undeniable digital proof). | `CompTIA-Sec+` |
| `Threat Actor Profiles` | APT (state-sponsored persistent), Cybercriminal (profit), Hacktivist (ideology), Insider (trusted abuse), Script Kiddie. | `CompTIA-Sec+` |
| `Phishing, Vishing & Smishing` | Deceptive lures via Email (phishing), Voice call (vishing), or SMS text (smishing) stealing credentials/MFA. | `CompTIA-Sec+` |
| `AAA Framework` | Identification (who you claim), Authentication (proof), Authorization (permissions), Accounting (audit logs). | `CompTIA-Sec+` |
| `RADIUS vs TACACS+` | RADIUS (UDP) encrypts password only, combines Auth+Authz; TACACS+ (TCP) encrypts full packet and separates Auth/Authz/Acct. | `CompTIA-Sec+` |
| `Kerberos Architecture (KDC, TGT, TGS)` | Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys. | `CompTIA-Sec+` |
| `SAML 2.0 vs OAuth 2.0 vs OIDC` | SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0). | `CompTIA-Sec+` |
| `MFA Factor Categories` | Knowledge (password/PIN), Possession (FIDO2 key/smartcard), Inherence (biometrics), plus Location/Context. | `CompTIA-Sec+` |
| `FIDO2 / WebAuthn Phishing Resistance` | Origin-bound asymmetric cryptographic challenge stops fake lookalike login sites from relaying credentials cleanly. | `CompTIA-Sec+` |
| `Zero Trust Core Architecture` | Never trust implicitly, always verify explicitly: Control Plane (PDP/Policy Engine) + Data Plane (PEP enforcing per-request). | `CompTIA-Sec+` |
| `Least Privilege vs Separation of Duties` | Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud. | `CompTIA-Sec+` |
| `RBAC vs ABAC vs MAC` | RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels. | `CompTIA-Sec+` |
| `Physical Controls: Mantrap & Bollards` | Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming. | `CompTIA-Sec+` |
| `Symmetric vs Asymmetric Crypto` | Symmetric (AES-256-GCM, ChaCha20) fast bulk encryption with shared key; Asymmetric (RSA, ECC/Ed25519) key exchange & signatures. | `CompTIA-Sec+` |
| `Perfect Forward Secrecy (PFS / ECDHE)` | Uses ephemeral Diffie-Hellman keys per session so future theft of server long-term private key NEVER decrypts old captures. | `CompTIA-Sec+` |
| `Hash vs Encryption` | Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting. | `CompTIA-Sec+` |
| `Why Slow Salted KDFs (`PBKDF2`/`Argon2id`)` | Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically. | `CompTIA-Sec+` |
| ``hmac.compare_digest` Timing Defense` | Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels. | `Roadmap-Cyber` |
| `PKI Trust Hierarchy (Root/Int CA)` | Offline Root CA signs online Intermediate CAs, which sign server leaf certs—limiting damage if one CA revokes. | `CompTIA-Sec+` |
| `CRL vs OCSP vs OCSP Stapling` | CRL publishes bulk revoked serials; OCSP queries CA live; OCSP Stapling lets web server attach CA-signed timestamped status natively. | `CompTIA-Sec+` |
| `TLS 1.3 Upgrades Over TLS 1.2` | Drops weak RSA key transport, RC4, SHA-1, and renegotiation; enforces 1-RTT PFS handshakes cleanly. | `CompTIA-Sec+` |
| `DNSSEC vs DNS-over-HTTPS (DoH)` | DNSSEC signs DNS zone records for authenticity (`Integrity`); DoH/DoT encrypt DNS queries in transit (`Confidentiality`). | `Roadmap-Cyber` |
| `Confidential vs Secret Key Rules` | Symmetric encryption/decryption share one secret key; Asymmetric signs with Private key (verified by Public) and encrypts with Public. | `CompTIA-Sec+` |
| `Faraday Cage & TEMPEST Shielding` | Conductive mesh blocks RF emanations and wireless eavesdropping around classified/testing rooms. | `CompTIA-Sec+` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 13 Chapter](../../../13-Security-Architecture-IAM-Zero-Trust-and-PKI/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-13/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 13 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`List the **CIA Triad** pillars (`______________`, `________`, `____________`) plus **Non-Repudiation**.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Fast Unsalted Hash (`hashlib.sha256(pw)`) for Passwords` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `C` (L1, `CompTIA-Sec+`) — Integrity ensures data remains unaltered in storage or transit.
- **Q2:** `C` (L1, `CompTIA-Sec+`) — Accounting logs user activity cleanly.
- **Q3:** `A` (L1, `CompTIA-Sec+`) — AES (128/256-bit) is the modern symmetric encryption standard.
- **Q4:** `C` (L1, `CompTIA-Sec+`) — SHA-256 outputs a fixed 32-byte digest.
- **Q5:** `C` (L1, `CompTIA-Sec+`) — PEP enforces decisions supplied by the PDP/Policy Engine.
- Full 50-question key: `13-Security-Architecture-IAM-Zero-Trust-and-PKI/quizzes/unit-test-50-answer-key.md`.
:::
