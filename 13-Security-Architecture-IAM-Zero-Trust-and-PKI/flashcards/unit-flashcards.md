# Unit 13 Master Flashcard Deck (24 Cards) — Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 13` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | CIA Triad + Non-Repudiation | Confidentiality (privacy), Integrity (tamper detection), Availability (uptime), Non-Repudiation (undeniable digital proof). | L1 Remember | `CompTIA-Sec+` | Principles |
| 2 | Threat Actor Profiles | APT (state-sponsored persistent), Cybercriminal (profit), Hacktivist (ideology), Insider (trusted abuse), Script Kiddie. | L2 Understand | `CompTIA-Sec+` | Threats |
| 3 | Phishing, Vishing & Smishing | Deceptive lures via Email (phishing), Voice call (vishing), or SMS text (smishing) stealing credentials/MFA. | L1 Remember | `CompTIA-Sec+` | Social Eng |
| 4 | AAA Framework | Identification (who you claim), Authentication (proof), Authorization (permissions), Accounting (audit logs). | L1 Remember | `CompTIA-Sec+` | IAM |
| 5 | RADIUS vs TACACS+ | RADIUS (UDP) encrypts password only, combines Auth+Authz; TACACS+ (TCP) encrypts full packet and separates Auth/Authz/Acct. | L2 Understand | `CompTIA-Sec+` | IAM |
| 6 | Kerberos Architecture (KDC, TGT, TGS) | Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys. | L2 Understand | `CompTIA-Sec+` | IAM |
| 7 | SAML 2.0 vs OAuth 2.0 vs OIDC | SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0). | L2 Understand | `CompTIA-Sec+` | Federation |
| 8 | MFA Factor Categories | Knowledge (password/PIN), Possession (FIDO2 key/smartcard), Inherence (biometrics), plus Location/Context. | L1 Remember | `CompTIA-Sec+` | Authentication |
| 9 | FIDO2 / WebAuthn Phishing Resistance | Origin-bound asymmetric cryptographic challenge stops fake lookalike login sites from relaying credentials cleanly. | L3 Apply | `CompTIA-Sec+` | Authentication |
| 10 | Zero Trust Core Architecture | Never trust implicitly, always verify explicitly: Control Plane (PDP/Policy Engine) + Data Plane (PEP enforcing per-request). | L2 Understand | `CompTIA-Sec+` | Zero Trust |
| 11 | Least Privilege vs Separation of Duties | Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud. | L2 Understand | `CompTIA-Sec+` | Access Control |
| 12 | RBAC vs ABAC vs MAC | RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels. | L2 Understand | `CompTIA-Sec+` | Access Control |
| 13 | Physical Controls: Mantrap & Bollards | Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming. | L1 Remember | `CompTIA-Sec+` | Physical |
| 14 | Symmetric vs Asymmetric Crypto | Symmetric (AES-256-GCM, ChaCha20) fast bulk encryption with shared key; Asymmetric (RSA, ECC/Ed25519) key exchange & signatures. | L2 Understand | `CompTIA-Sec+` | Cryptography |
| 15 | Perfect Forward Secrecy (PFS / ECDHE) | Uses ephemeral Diffie-Hellman keys per session so future theft of server long-term private key NEVER decrypts old captures. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| 16 | Hash vs Encryption | Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting. | L1 Remember | `CompTIA-Sec+` | Cryptography |
| 17 | Why Slow Salted KDFs (`PBKDF2`/`Argon2id`) | Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| 18 | `hmac.compare_digest` Timing Defense | Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels. | L3 Apply | `Roadmap-Cyber` | Cryptography |
| 19 | PKI Trust Hierarchy (Root/Int CA) | Offline Root CA signs online Intermediate CAs, which sign server leaf certs—limiting damage if one CA revokes. | L2 Understand | `CompTIA-Sec+` | PKI |
| 20 | CRL vs OCSP vs OCSP Stapling | CRL publishes bulk revoked serials; OCSP queries CA live; OCSP Stapling lets web server attach CA-signed timestamped status natively. | L2 Understand | `CompTIA-Sec+` | PKI |
| 21 | TLS 1.3 Upgrades Over TLS 1.2 | Drops weak RSA key transport, RC4, SHA-1, and renegotiation; enforces 1-RTT PFS handshakes cleanly. | L2 Understand | `CompTIA-Sec+` | Protocols |
| 22 | DNSSEC vs DNS-over-HTTPS (DoH) | DNSSEC signs DNS zone records for authenticity (`Integrity`); DoH/DoT encrypt DNS queries in transit (`Confidentiality`). | L2 Understand | `Roadmap-Cyber` | Protocols |
| 23 | Confidential vs Secret Key Rules | Symmetric encryption/decryption share one secret key; Asymmetric signs with Private key (verified by Public) and encrypts with Public. | L2 Understand | `CompTIA-Sec+` | Cryptography |
| 24 | Faraday Cage & TEMPEST Shielding | Conductive mesh blocks RF emanations and wireless eavesdropping around classified/testing rooms. | L1 Remember | `CompTIA-Sec+` | Physical |
