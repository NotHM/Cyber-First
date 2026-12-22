# Unit 13 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI.

---

**1.** `[L1 · CompTIA-Sec+]` Which three properties form the classic information security CIA Triad?

- **A.** Compute, Input, Output
- **B.** Control, Internet, Access
- **C.** Confidentiality, Integrity, Availability
- **D.** Compliance, Audit, Identity

**2.** `[L1 · CompTIA-Sec+]` What does Non-Repudiation guarantee in digital communications?

- **A.** Compressed storage
- **B.** Anonymous browsing
- **C.** Sender cannot falsely deny sending a digitally signed message
- **D.** Faster download speed

**3.** `[L1 · CompTIA-Sec+]` Which protocol separates Authentication, Authorization, and Accounting while encrypting full packets over TCP 49?

- **A.** SNMPv1
- **B.** TACACS+
- **C.** LDAPv2
- **D.** RADIUS

**4.** `[L1 · CompTIA-Sec+]` What core motto defines Zero Trust Architecture?

- **A.** Disable encryption
- **B.** Never trust, always verify explicitly per request
- **C.** Trust internal LAN always
- **D.** Allow passwordless VPN

**5.** `[L2 · CompTIA-Sec+]` Which password hashing method defeats rainbow tables and slows GPU cracking?

- **A.** Plain Base64
- **B.** Unsalted MD5
- **C.** Unique per-user random salt + Argon2id or high-iteration PBKDF2
- **D.** Single SHA-1 pass

**6.** `[L2 · CompTIA-Sec+]` Which TLS feature ensures stolen long-term server private keys CANNOT decrypt archived past traffic?

- **A.** ECB mode
- **B.** MD5 certificates
- **C.** Perfect Forward Secrecy (ECDHE)
- **D.** Pre-shared static keys

**7.** `[L2 · CompTIA-Sec+]` What security risk do `Security Key / FIDO2` tokens defeat better than SMS 6-digit codes?

- **A.** Power failure
- **B.** Screen scratches
- **C.** Real-time attacker-in-the-middle phishing sites and SIM swaps
- **D.** Battery drain

**8.** `[L1 · CompTIA-Sec+]` Which X.509 mechanism allows a web server to deliver fresh CA revocation status inside the TLS handshake?

- **A.** HTTP Basic
- **B.** OCSP Stapling
- **C.** CRL file only
- **D.** Plain DNS

**9.** `[L1 · CompTIA-Sec+]` In Kerberos, what component issues initial Ticket Granting Tickets (`TGT`) after user authentication?

- **A.** DNS Root
- **B.** RADIUS Switch
- **C.** BGP Router
- **D.** Key Distribution Center / AS (KDC)

**10.** `[L1 · CompTIA-Sec+]` Which physical control interlocks two doors so only one opens at a time, blocking unauthorized tailgating?

- **A.** CCTV only
- **B.** Emergency exit
- **C.** Mantrap (access control vestibule)
- **D.** Speed bump

**11.** `[L2 · Roadmap-Cyber]` How does `DNSSEC` differ from `DNS-over-HTTPS (DoH)`?

- **A.** DNSSEC hides queries
- **B.** Both do identical checks
- **C.** DNSSEC signs records (`Integrity`); DoH encrypts query (`Privacy`)
- **D.** DoH replaces certificates

**12.** `[L2 · CompTIA-Sec+]` Which cryptographic key signs a software update so millions of users verify authenticity cleanly?

- **A.** Symmetric AES key shared publicly
- **B.** MAC Address
- **C.** Vendor's Private Key (users verify with Vendor Public Key)
- **D.** User's Password

**13.** `[L1 · CompTIA-Sec+]` What does OIDC (`OpenID Connect`) add cleanly on top of `OAuth 2.0`?

- **A.** Disk RAID mirroring
- **B.** Standardized JSON/JWT Authentication Identity Layer (`ID Token`)
- **C.** Physical door badges
- **D.** Network VLAN tags

**14.** `[L2 · CompTIA-Sec+]` Why keep Root Certificate Authorities (`Root CA`) powered OFF in offline vaults?

- **A.** Protects the enterprise PKI root of trust from catastrophic breach
- **B.** Saves electricity
- **C.** Improves DNS latency
- **D.** Avoids HTTPS fees

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U1 | CIA guides every defensive architecture. |
| **Q2** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | Asymmetric signatures bind origin cryptographically. |
| **Q3** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | TACACS+ encrypts full bodies over TCP, ideal for network device admin. |
| **Q4** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U3 | Every access request requires continuous identity and device evaluation. |
| **Q5** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Salts randomize identical passwords; KDF cost throttles guesses. |
| **Q6** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Ephemeral session keys disappear after each TLS connection. |
| **Q7** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U2 | WebAuthn binds signatures strictly to the authentic TLS origin. |
| **Q8** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | Eliminates privacy leaks and latency of client-to-CA OCSP lookups. |
| **Q9** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | KDC authenticates users and issues encrypted TGTs/service tickets. |
| **Q10** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U3 | Mantraps verify badge+biometric before opening inner door. |
| **Q11** | **C** | L2 | `Cert: Roadmap-Cyber` | Protocols | Production environments deploy BOTH for complete DNS trust. |
| **Q12** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Only the holder of the private key can generate valid signatures. |
| **Q13** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | OAuth authorizes APIs; OIDC standardizes SSO identity login. |
| **Q14** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Online Intermediate CAs handle daily signing while Root CA stays isolated. |
