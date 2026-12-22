# Lesson 13.4 Flashcards — Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Hash vs Encryption | Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting. | L1 Remember | `CompTIA-Sec+` | Cryptography |
| Why Slow Salted KDFs (`PBKDF2`/`Argon2id`) | Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically. | L3 Apply | `CompTIA-Sec+` | Cryptography |
| `hmac.compare_digest` Timing Defense | Executes XOR comparison over fixed length regardless of mismatch index, neutralizing statistical timing side channels. | L3 Apply | `Roadmap-Cyber` | Cryptography |
| PKI Trust Hierarchy (Root/Int CA) | Offline Root CA signs online Intermediate CAs, which sign server leaf certs—limiting damage if one CA revokes. | L2 Understand | `CompTIA-Sec+` | PKI |
| CRL vs OCSP vs OCSP Stapling | CRL publishes bulk revoked serials; OCSP queries CA live; OCSP Stapling lets web server attach CA-signed timestamped status natively. | L2 Understand | `CompTIA-Sec+` | PKI |
| TLS 1.3 Upgrades Over TLS 1.2 | Drops weak RSA key transport, RC4, SHA-1, and renegotiation; enforces 1-RTT PFS handshakes cleanly. | L2 Understand | `CompTIA-Sec+` | Protocols |
| DNSSEC vs DNS-over-HTTPS (DoH) | DNSSEC signs DNS zone records for authenticity (`Integrity`); DoH/DoT encrypt DNS queries in transit (`Confidentiality`). | L2 Understand | `Roadmap-Cyber` | Protocols |
| Confidential vs Secret Key Rules | Symmetric encryption/decryption share one secret key; Asymmetric signs with Private key (verified by Public) and encrypts with Public. | L2 Understand | `CompTIA-Sec+` | Cryptography |
