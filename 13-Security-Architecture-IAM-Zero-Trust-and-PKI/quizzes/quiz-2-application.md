# Unit 13 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI.

---

**1.** `[L4 · CompTIA-Sec+]` Inspect `hash_and_verify_password`: why does the solution enforce `len(salt) >= 16` and `hmac.compare_digest`?

- **A.** Compresses UTF-8
- **B.** Bypasses 100k loops
- **C.** Raises AES speed
- **D.** Short salts permit precomputation; `==` leaks prefix match timing

**2.** `[L3 · CompTIA-Sec+]` `evaluate_zero_trust_access` sees valid user + MFA, yet `device_compliant=False`. Outcome?

- **A.** allow=False, reasons=['UNTRUSTED_DEVICE']
- **B.** MFA_REQUIRED
- **C.** RBAC_DENIED
- **D.** allow=True

**3.** `[L3 · CompTIA-Sec+]` Check `verify_x509_chain_record`: Leaf claims `issuer='IntCA'`, yet next cert is `subject='OtherCA'`. Result?

- **A.** valid=True
- **B.** EXPIRED only
- **C.** valid=False with `BROKEN_LINK:web.corp`
- **D.** REVOKED

**4.** `[L3 · CompTIA-Sec+]` Two users share identical password `'Summer2026!'` under salted PBKDF2. How do stored hashes compare?

- **A.** Identical hex strings
- **B.** Completely different digests because unique per-user salts randomize inputs
- **C.** Reversed order
- **D.** Shorter strings

**5.** `[L4 · CompTIA-Sec+]` Why does checking `revoked` flags (`CRL`/`OCSP`) matter even when `not_before <= now <= not_after` passes cleanly?

- **A.** Stolen private keys stay inside expiry dates until CA revokes them!
- **B.** Revocation extends expiry
- **C.** Valid dates ignore CAs
- **D.** Expiration auto-deletes files

**6.** `[L4 · CompTIA-Sec+]` Compare encrypting 10 TB backups with pure `RSA-2048` directly vs hybrid `AES-256-GCM` wrapped with `RSA-2048`.

- **A.** RSA compresses backups
- **B.** AES has no key
- **C.** Identical runtime
- **D.** RSA can't encrypt large files cleanly; hybrid wraps fast AES keys!

**7.** `[L3 · CompTIA-Sec+]` User passes FIDO2 + MDM check, yet hits `Missing RBAC role 'admin'`. Which principle stopped them?

- **A.** Least Privilege / Authorization (`RBAC` in AAA)
- **B.** Broken cable
- **C.** Authentication failed
- **D.** Expired Root CA

**8.** `[L3 · CompTIA-Sec+]` Staff receives an urgent SMS linking to `payrol1-corp.com` (`1` for `l`). Classify attack!

- **A.** Smishing + Typosquatting
- **B.** Buffer Overflow
- **C.** ARP Poisoning
- **D.** BGP Hijack

**9.** `[L4 · CompTIA-Sec+]` Inspect `lab.sh` (`audit_tls_policy`) for Unit 13: why does it reject `TLSv1.0`, `TLSv1.1`, `RC4`, and `3DES`?

- **A.** Too fast on CPUs
- **B.** Deprecated ciphers risk BEAST/Sweet32/RC4 attacks; require TLS 1.2+
- **C.** Unsupported by IPv6
- **D.** Uses TCP port 80

**10.** `[L3 · CompTIA-Sec+]` Which Zero Trust architectural plane makes the policy decision vs enforces packet blocking on the wire?

- **A.** Router BIOS chooses
- **B.** Policy Decision Point (Control) decides; Enforcement Point blocks
- **C.** Data Plane stores HR lists
- **D.** Both run DNS only

**11.** `[L5 · CompTIA-Sec+]` Design a multi-tier IAM migration retiring legacy flat VPN + static shared admin passwords across a hybrid company.

- **A.** Give everyone Domain Admin over PPTP
- **B.** Keep shared passwords in Excel
- **C.** Disable MFA for executives
- **D.** Per-app Zero Trust proxy + FIDO2 + MDM compliance + JIT PAM

**12.** `[L5 · CompTIA-Sec+]` Critique letting every finance clerk both CREATE new vendor bank records AND APPROVE immediate wire payouts.

- **A.** Follows Least Privilege
- **B.** Improves database speed
- **C.** Violates Separation of Duties: one compromised account commits fraud
- **D.** Requires TACACS+

**13.** `[L5 · CompTIA-Sec+]` Justify using `AES-256-GCM` authenticated encryption (AEAD) rather than unauthenticated `AES-256-CBC` without a MAC.

- **A.** CBC requires RSA
- **B.** CBC uses more bits
- **C.** GCM ignores keys
- **D.** Unauthenticated CBC risks padding oracles; GCM authenticates tags!

**14.** `[L5 · CompTIA-Sec+]` How do Zero Trust PDP, salted PBKDF2 & X.509 validation protect cloud SaaS logins together?

- **A.** KDF/FIDO2 proves human auth, X.509 locks TLS & PDP enforces device+RBAC
- **B.** Trust LAN subnet blindly
- **C.** One layer disables others
- **D.** Only passwords matter

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Enforces cryptographic salt entropy and side-channel safe checks. |
| **Q2** | **A** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Zero Trust evaluates BOTH user credentials AND continuous endpoint posture. |
| **Q3** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Every certificate's issuer must chain unbroken to its signing CA's subject. |
| **Q4** | **B** | L3 | `Cert: CompTIA-Sec+` | Sec+ U4 | Prevents attackers from detecting shared passwords across rows. |
| **Q5** | **A** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | Timely revocation invalidates compromised certs before calendar expiration. |
| **Q6** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | All real protocols (TLS, PGP, SSH) combine asymmetric key transport + symmetric bulk ciphers. |
| **Q7** | **A** | L3 | `Cert: CompTIA-Sec+` | Sec+ U2 | Authentication succeeded; Authorization properly enforced scope boundaries. |
| **Q8** | **A** | L3 | `Cert: CompTIA-Sec+` | Sec+ U1 | SMS delivery + lookalike domain impersonation. |
| **Q9** | **B** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Modern crypto hygiene bans deprecated broken primitives. |
| **Q10** | **B** | L3 | `Cert: CompTIA-Sec+` | Sec+ U3 | Decoupling PDP intelligence from distributed PEP enforcement scales Zero Trust. |
| **Q11** | **D** | L5 | `Cert: CompTIA-Sec+` | Architecture | Eliminates implicit network trust and phishing-vulnerable shared secrets cleanly. |
| **Q12** | **C** | L5 | `Cert: CompTIA-Sec+` | Sec+ U2 | Financial and privileged change workflows require dual custody. |
| **Q13** | **D** | L5 | `Cert: CompTIA-Sec+` | Cryptography | AEAD guarantees both confidentiality AND ciphertext integrity together. |
| **Q14** | **A** | L5 | `Cert: CompTIA-Sec+` | Architecture | Trust requires authenticated identity + device health + verified transport together. |
