# Lesson 13.3 Flashcards — Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Least Privilege vs Separation of Duties | Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud. | L2 Understand | `CompTIA-Sec+` | Access Control |
| RBAC vs ABAC vs MAC | RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels. | L2 Understand | `CompTIA-Sec+` | Access Control |
| Physical Controls: Mantrap & Bollards | Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming. | L1 Remember | `CompTIA-Sec+` | Physical |
| Symmetric vs Asymmetric Crypto | Symmetric (AES-256-GCM, ChaCha20) fast bulk encryption with shared key; Asymmetric (RSA, ECC/Ed25519) key exchange & signatures. | L2 Understand | `CompTIA-Sec+` | Cryptography |
| Perfect Forward Secrecy (PFS / ECDHE) | Uses ephemeral Diffie-Hellman keys per session so future theft of server long-term private key NEVER decrypts old captures. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| Hash vs Encryption | Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting. | L1 Remember | `CompTIA-Sec+` | Cryptography |
| Why Slow Salted KDFs (`PBKDF2`/`Argon2id`) | Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| `hmac.compare_digest` Timing Defense | Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels. | L3 Apply | `Roadmap-Cyber` | Cryptography |
