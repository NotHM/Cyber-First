# Unit 13 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `13-Security-Architecture-IAM-Zero-Trust-and-PKI`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CompTIA-Sec+, Roadmap-Cyber, CompTIA-ITF+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U1 | Integrity ensures data remains unaltered in storage or transit. |
| **Q2** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | Accounting logs user activity cleanly. |
| **Q3** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | AES (128/256-bit) is the modern symmetric encryption standard. |
| **Q4** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | SHA-256 outputs a fixed 32-byte digest. |
| **Q5** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U3 | PEP enforces decisions supplied by the PDP/Policy Engine. |
| **Q6** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | ITU X.509 structures PKI certificates cleanly. |
| **Q7** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U1 | Whaling = spear phishing targeting VIP/C-suite accounts. |
| **Q8** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | SAML passes XML assertions between IdP and SP. |
| **Q9** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U2 | Biometrics verify inherent physical traits. |
| **Q10** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U4 | DNSSEC digitally signs authoritative DNS records. |
| **Q11** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U1 | Targeting sophistication escalates sharply across these lures. |
| **Q12** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U2 | High-assurance systems layer MAC over DAC. |
| **Q13** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Speed is a virtue for file hashing and a vulnerability for passwords. |
| **Q14** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U2 | Replay window checks require synchronized NTP clocks. |
| **Q15** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U2 | HTTP 401 vs 403 mirrors this exact boundary. |
| **Q16** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | Asymmetric exchanges symmetric session keys; symmetric encrypts bulk streams. |
| **Q17** | **B** | L2 | `Cert: Roadmap-Cyber` | Cryptography | Always use random IV/nonce authenticated modes (`GCM`/`ChaCha20-Poly1305`), never ECB. |
| **Q18** | **B** | L2 | `Cert: CompTIA-Sec+` | Sec+ U3 | Eliminates implicit subnet-based privilege escalation. |
| **Q19** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U4 | OCSP Stapling combines live accuracy with zero privacy leak. |
| **Q20** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U3 | Hardware roots of trust detect cold-boot or bootkit tampering. |
| **Q21** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Outputs 256-bit (64 hex char) PBKDF2 digest with verified=False. |
| **Q22** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Satisfies all 4 continuous Zero Trust gates cleanly. |
| **Q23** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Checks certificate time-bound validity accurately. |
| **Q24** | **C** | L3 | `Cert: Roadmap-Cyber` | Domain: Lab | `hmac.compare_digest` executes constant-time byte check. |
| **Q25** | **C** | L3 | `Cert: Shell-Bash` | Domain: Lab | Automated configuration check flags deprecated ciphers cleanly. |
| **Q26** | **A** | L3 | `Cert: CompTIA-Sec+` | Sec+ U2 | Evaluates dynamic multi-attribute contextual policies cleanly. |
| **Q27** | **C** | L3 | `Cert: CompTIA-Sec+` | Sec+ U4 | ECC achieves high security at tiny key sizes and low CPU cost. |
| **Q28** | **D** | L3 | `Cert: Shell-Bash` | Integrity | Cryptographic SHA-256 verification detects corrupted or trojanized downloads. |
| **Q29** | **D** | L3 | `Cert: CompTIA-Sec+` | Sec+ U2 | MFA requires TWO OR MORE *different* factor categories. |
| **Q30** | **B** | L3 | `Cert: CompTIA-Sec+` | Sec+ U3 | Electromagnetic shielding stops wireless tempest/RF leaks. |
| **Q31** | **B** | L4 | `Cert: CompTIA-Sec+` | Sec+ U2 | Phishing-resistant/number-matched MFA breaks blind push-approve fatigue. |
| **Q32** | **A** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | Salts MUST be unique cryptographically random per user. |
| **Q33** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | Identity claims are worthless unless cryptographically signed down from a trusted CA root. |
| **Q34** | **A** | L4 | `Cert: CompTIA-Sec+` | Sec+ U2 | Kerberos anti-replay window strictly depends on synchronized time. |
| **Q35** | **C** | L4 | `Cert: EC-Council-EHE` | Cryptography | Hash format prefixes (`$2b$`, `$argon2id$`) reveal algorithm strength instantly. |
| **Q36** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | Blast-radius containment for PKI infrastructure. |
| **Q37** | **A** | L4 | `Cert: CompTIA-Sec+` | Sec+ U4 | Servers must explicitly disable deprecated protocol negotiation (`TLSv1.2+` only). |
| **Q38** | **B** | L4 | `Cert: Roadmap-Cyber` | AppSec | Base64 JWT payloads are readable—ALWAYS enforce signature algorithm pinning on the server. |
| **Q39** | **A** | L4 | `Cert: CompTIA-Sec+` | Sec+ U3 | Health/posture telemetry stops compromised endpoints carrying valid tokens. |
| **Q40** | **A** | L4 | `Cert: EC-Council-EHE` | Sec+ U1 | Securing public digital footprint cuts early Kill Chain reconnaissance. |
| **Q41** | **D** | L5 | `Cert: CompTIA-Sec+` | Architecture | Combines phishing-resistant identity, device health, transport crypto, and minimal blast radius. |
| **Q42** | **B** | L5 | `Cert: CompTIA-Sec+` | Governance | M-of-N smartcard quorum + dual review protects crown-jewel cryptographic roots. |
| **Q43** | **C** | L5 | `Cert: CompTIA-Sec+` | Architecture | PQC transition readiness starts with abstracted algorithm policies. |
| **Q44** | **B** | L5 | `Cert: CompTIA-Sec+` | Identity Design | Right federation protocol per client model maximizes interoperability and security. |
| **Q45** | **C** | L5 | `Cert: Roadmap-Cyber` | Zero Trust | Internal mTLS + private Intermediate CA makes cert verification seamless everywhere. |
| **Q46** | **B** | L5 | `Cert: CompTIA-Sec+` | Defense in Depth | Eliminates password reuse AND protects stored verifiers. |
| **Q47** | **B** | L5 | `Cert: CompTIA-Sec+` | IAM Lifecycle | Automated HR-driven provisioning revokes stale access deterministically. |
| **Q48** | **A** | L5 | `Cert: CompTIA-Sec+` | Physical+Logical | Unified physical/digital telemetry detects credential sharing or physical intrusion. |
| **Q49** | **D** | L5 | `Cert: Roadmap-Cyber` | Cloud IAM | Short-lived federated credentials shrink breach windows from months to minutes. |
| **Q50** | **B** | L5 | `Cert: CompTIA-Sec+` | Architecture | Identity and crypto provide trustworthy ground truth for SOC monitoring and audits. |
