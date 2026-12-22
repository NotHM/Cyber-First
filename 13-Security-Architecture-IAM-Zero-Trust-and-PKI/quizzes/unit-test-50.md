# Unit 13 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CompTIA-Sec+]` What does the 'I' in the CIA Triad protect against unauthorized modification?

- **A.** Isolation
- **B.** Inspection
- **C.** Integrity
- **D.** Identity

**2.** `[L1 · CompTIA-Sec+]` Which AAA component records WHO accessed WHICH resource and WHEN for forensic audit?

- **A.** Authorization
- **B.** Authentication
- **C.** Accounting
- **D.** Availability

**3.** `[L1 · CompTIA-Sec+]` Which symmetric block cipher standard replaced DES/3DES across federal and TLS workloads?

- **A.** AES
- **B.** MD5
- **C.** RC4
- **D.** RSA

**4.** `[L1 · CompTIA-Sec+]` Which hash output length does `SHA-256` produce?

- **A.** 128 bits
- **B.** 160 bits
- **C.** 256 bits (64 hex chars)
- **D.** 512 bits

**5.** `[L1 · CompTIA-Sec+]` Which Zero Trust component intercepts user traffic and enforces the allow/deny verdict?

- **A.** RADIUS Stub
- **B.** Public Key Store
- **C.** Policy Enforcement Point (PEP)
- **D.** Hub Port

**6.** `[L1 · CompTIA-Sec+]` Which certificate format standard defines TLS/HTTPS public key identity fields?

- **A.** RAID-6
- **B.** X.509
- **C.** PCI-DSS
- **D.** 802.1Q

**7.** `[L1 · CompTIA-Sec+]` Which social engineering attack targets executives specifically with high-research personalized lures?

- **A.** Piggybacking
- **B.** Brute-force
- **C.** Whaling
- **D.** Vlan hopping

**8.** `[L1 · CompTIA-Sec+]` Which SSO standard uses signed XML assertions primarily in enterprise identity providers?

- **A.** OAuth 2.0
- **B.** SAML 2.0
- **C.** SSHv2
- **D.** ICMPv6

**9.** `[L1 · CompTIA-Sec+]` What type of MFA factor is a fingerprint or retina scan?

- **A.** Somewhere you are
- **B.** Something you know
- **C.** Something you are (Inherence)
- **D.** Something you have

**10.** `[L1 · CompTIA-Sec+]` Which cryptographic protocol secures DNS record integrity against cache-poisoning responses?

- **A.** DHCPv6
- **B.** DNSSEC
- **C.** Telnet
- **D.** SNMPv2

**11.** `[L2 · CompTIA-Sec+]` Contrast `Phishing` vs `Spear Phishing` vs `Watering Hole` attacks.

- **A.** Phishing=bulk; Spear=targeted; Watering Hole infects visited sites
- **B.** Watering Hole only hits DNS
- **C.** Identical
- **D.** All three use SMS only

**12.** `[L2 · CompTIA-Sec+]` Compare `Discretionary Access Control (DAC)` vs `Mandatory Access Control (MAC)`.

- **A.** DAC lets owners share (`chmod`); MAC enforces central kernel labels
- **B.** MAC lets any user share files
- **C.** DAC uses clearance labels
- **D.** Identical

**13.** `[L2 · CompTIA-Sec+]` Why prefer `Argon2id` or high-iteration `PBKDF2` over fast `SHA-256` for password storage?

- **A.** Fast hashes run billions/sec on GPUs; salted slow KDFs throttle guesses
- **B.** Argon2 skips salts
- **C.** SHA-256 cannot hash ASCII
- **D.** PBKDF2 encrypts reversible text

**14.** `[L2 · CompTIA-Sec+]` How does `Kerberos` protect user passwords inside an Active Directory domain?

- **A.** Disables timestamps
- **B.** Sends plaintext ASCII every click
- **C.** Uses encrypted time-limited TGTs without passing cleartext passwords
- **D.** Uses WEP keys

**15.** `[L2 · CompTIA-Sec+]` Contrast `Authentication` (`Who are you?`) vs `Authorization` (`What are you allowed to do?`).

- **A.** Authentication proves identity; Authorization checks scoped permissions
- **B.** Both use SHA-1 only
- **C.** Authorization runs before login
- **D.** Identical terms

**16.** `[L2 · CompTIA-Sec+]` Why do asymmetric ciphers (`RSA`/`ECC`) NOT encrypt multi-gigabyte video streams directly?

- **A.** Big-integer modular math runs far slower than hardware-accelerated AES
- **B.** AES leaks private keys
- **C.** TCP forbids RSA
- **D.** RSA has zero public keys

**17.** `[L2 · Roadmap-Cyber]` What risk arises when a developer accidentally deploys `AES-ECB` mode to encrypt structured images or databases?

- **A.** ECB adds random IVs
- **B.** Identical plaintext blocks yield identical ciphertext leaking shapes!
- **C.** ECB takes 10 years per KB
- **D.** ECB disables keys

**18.** `[L2 · CompTIA-Sec+]` Explain why **Zero Trust** treats the corporate office LAN identically to an airport coffee shop Wi-Fi.

- **A.** Stops physical doors
- **B.** Trusted LANs still suffer lateral movement; verify identity+device
- **C.** Firewalls cost nothing
- **D.** Wi-Fi is faster than fiber

**19.** `[L2 · CompTIA-Sec+]` Contrast `CRL` vs `OCSP` revocation checking.

- **A.** CRL pulls full revoked list periodically; OCSP queries live status
- **B.** No difference
- **C.** OCSP replaces Root CA
- **D.** CRL encrypts payloads

**20.** `[L2 · CompTIA-Sec+]` How does a `TPM 2.0 (Trusted Platform Module)` hardware chip enhance OS security?

- **A.** Speeds GPU rendering
- **B.** Replaces system RAM
- **C.** Seals disk crypto keys & measured boot identity in secure silicon
- **D.** Stores browser bookmarks

**21.** `[L3 · CompTIA-Sec+]` With stored `'Secret#99'` and candidate `'Wrong'`, `hash_and_verify_password` returns?

- **A.** verified=True
- **B.** ValueError
- **C.** verified=False and 64-char SHA-256 hex digest
- **D.** Plaintext string

**22.** `[L3 · CompTIA-Sec+]` `evaluate_zero_trust_access` gets valid auth, MFA, compliant device & permitted admin role. Result?

- **A.** MFA_REQUIRED
- **B.** {'allow': True, 'reasons': []}
- **C.** RBAC_DENIED
- **D.** allow=False

**23.** `[L3 · CompTIA-Sec+]` What does `verify_x509_chain_record` flag if Leaf cert has `not_before=100, not_after=500` and `current_epoch=550`?

- **A.** REVOKED
- **B.** BROKEN_LINK
- **C.** EXPIRED_OR_NOT_YET_VALID
- **D.** valid=True

**24.** `[L3 · Roadmap-Cyber]` Which Python standard library call MUST verify HMAC digests in constant time to stop timing attacks?

- **A.** a == b
- **B.** hash(a) == hash(b)
- **C.** hmac.compare_digest(a, b)
- **D.** str(a) in str(b)

**25.** `[L3 · Shell-Bash]` Which Bash script rule in `unit-13` `audit_tls_policy` confirms modern strong TLS enforcement?

- **A.** Requires TLSv1.0
- **B.** Uses Telnet
- **C.** Permits TLSv1.2/1.3 only and rejects SSLv3/TLS1.0/1.1/RC4/3DES
- **D.** Enables RC4

**26.** `[L3 · CompTIA-Sec+]` Which access model grants DB access ONLY when `user.dept == 'HR' AND time_of_day in 08..17 AND country == 'US'`?

- **A.** ABAC (Attribute-Based Access Control)
- **B.** DAC
- **C.** Rule-less
- **D.** MAC

**27.** `[L3 · CompTIA-Sec+]` Which protocol/algorithm gives SSH & TLS small fast 256-bit keys equal in strength to RSA-3072?

- **A.** MD5
- **B.** Blowfish
- **C.** Elliptic Curve Cryptography (`ECC` / `Ed25519` / `ECDSA`)
- **D.** DES

**28.** `[L3 · Shell-Bash]` Which CLI tool hashes a file in macOS vs Linux to verify software download integrity?

- **A.** cat file
- **B.** tar -cf file
- **C.** base64 file
- **D.** `shasum -a 256 file` (macOS) / `sha256sum file` (Linux)

**29.** `[L3 · CompTIA-Sec+]` Which authentication factor combination qualifies cleanly as **True MFA**?

- **A.** Username + PIN only
- **B.** Password + Security Question (Both Know!)
- **C.** Two different passwords
- **D.** Password (Know) + Hardware FIDO2 Key (Have)

**30.** `[L3 · CompTIA-Sec+]` Which physical mechanism blocks cellular/Wi-Fi RF reconnaissance probes inside a sensitive hardware testing lab?

- **A.** Halon fire pipe
- **B.** Faraday cage / RF shielding
- **C.** CCTV sign
- **D.** Biometric badge

**31.** `[L4 · CompTIA-Sec+]` Attackers flood 30 MFA Push prompts at 2 A.M. (`MFA Fatigue`) until an intern approves. Fix?

- **A.** Switch to password only
- **B.** Enforce FIDO2 hardware keys or Number-Matching + prompt rate limiting
- **C.** Send more prompts
- **D.** Turn off MFA

**32.** `[L4 · CompTIA-Sec+]` Why is storing `hash_and_verify_password` with ONE shared static salt `b'COMPANY_SALT'` unsafe?

- **A.** Identical passwords produce identical hashes crackable in bulk fast!
- **B.** Slows login 100x
- **C.** Empty salt breaks UTF-8
- **D.** Disables TLS

**33.** `[L4 · CompTIA-Sec+]` Why does checking ONLY leaf cert hostname WITHOUT `verify_x509_chain_record` fail security?

- **A.** DNS prevents self-signed
- **B.** Self-signed certs run faster
- **C.** AES blocks chains
- **D.** Anyone can self-sign `CN=bank.com` unless CA trust chain is verified!

**34.** `[L4 · CompTIA-Sec+]` Kerberos users on one floor hit `Clock skew too great` ticket errors simultaneously. Cause?

- **A.** NTP clock drift >5 minutes triggers Kerberos anti-replay rejection!
- **B.** Switch MAC overflow
- **C.** Root CA revoked
- **D.** AES expired

**35.** `[L4 · EC-Council-EHE]` Compare stored password digest prefixes `$2b$12$...` vs plain 32-char hex (`5d41402a...`).

- **A.** Both are SHA-512
- **B.** Plain 32-hex is Argon2
- **C.** `$2b$` = salted slow bcrypt; 32-hex = weak unsalted MD5 (`crackable`)
- **D.** Both are AES-256

**36.** `[L4 · CompTIA-Sec+]` Why put an **Intermediate CA** between an Offline Root CA and TLS leaf servers?

- **A.** Root CA cannot sign certs
- **B.** Intermediate skips PKI
- **C.** Eliminates CRLs
- **D.** Revoke compromised Intermediate CA cleanly while Root trust stays intact

**37.** `[L4 · CompTIA-Sec+]` An HR contractor logs in over HTTPS using an old corporate link supporting `TLSv1.0` and `SHA-1`. What threat exists?

- **A.** Legacy ciphers allow downgrade/POODLE attacks unless <TLS 1.2 disabled
- **B.** Slows page fonts
- **C.** HTTPS stays 100% safe
- **D.** Breaks DNS

**38.** `[L4 · Roadmap-Cyber]` API verifies JWT tokens accepting attacker-chosen `'alg': 'none'` unsigned edits. Fix?

- **A.** Encrypt with Base64
- **B.** Allowlist server-side HMAC/EdDSA/RSA alg strictly; reject `'none'`
- **C.** Switch to HTTP Basic
- **D.** Remove JSON

**39.** `[L4 · CompTIA-Sec+]` Why does Zero Trust reject a valid password + MFA user if `device_compliant=False`?

- **A.** Compromised unpatched laptops act as trusted malware proxies inside apps
- **B.** BYOD uses wrong subnet
- **C.** MFA implies malware free
- **D.** Cloud blocks IPv6

**40.** `[L4 · EC-Council-EHE]` Why do public OSINT leaks (GitHub `.env`, Shodan banners) aid adversaries pre-scan?

- **A.** Reveals live keys & software targets silently with zero network alarms!
- **B.** GitHub runs Nmap
- **C.** OSINT hacks routers passively
- **D.** LinkedIn encrypts PDFs

**41.** `[L5 · CompTIA-Sec+]` Architect an enterprise Zero Trust + PKI + IAM blueprint retiring legacy static passwords and shared VPN subnets.

- **A.** Permit any IP once VPN connects
- **B.** Keep shared Root CA on public web server
- **C.** Deploy unsalted SHA-1 + Telnet
- **D.** FIDO2/SSO + MDM Zero Trust PDP/PEP + TLS 1.3 PFS PKI + Argon2id KDF

**42.** `[L5 · CompTIA-Sec+]` Justify requiring **Separation of Duties + Dual Control** on PKI Root CA ceremonies and production KMS master keys.

- **A.** Avoids audit logs
- **B.** Stops one compromised admin from minting rogue certs or reading keys
- **C.** Eliminates TPM chips
- **D.** Improves signing speed

**43.** `[L5 · CompTIA-Sec+]` Why design **Crypto Agility** into TLS/Python apps ahead of Post-Quantum Crypto?

- **A.** Only one algorithm ever lasts
- **B.** Post-quantum breaks AES-256 completely
- **C.** Modular cipher configs let teams upgrade to `ML-KEM/ML-DSA` smoothly
- **D.** Disable TLS until 2035

**44.** `[L5 · CompTIA-Sec+]` Compare `SAML 2.0` vs `OAuth 2.0 + OIDC` when selecting enterprise SSO for legacy HR portals vs modern mobile APIs.

- **A.** Force SAML XML inside native mobile JSON
- **B.** Use SAML for enterprise B2B web; OIDC/OAuth2+PKCE for mobile & APIs
- **C.** Use plain unauthenticated OAuth as identity
- **D.** Write custom passwords per microservice

**45.** `[L5 · Roadmap-Cyber]` Why forbid setting `verify=False` in Python TLS calls between internal microservices?

- **A.** verify=False speeds AES
- **B.** Saves 1 CPU cycle
- **C.** Disabling cert checks opens internal VPC APIs to active impersonation!
- **D.** Internal LAN needs zero TLS

**46.** `[L5 · CompTIA-Sec+]` Recommend a defense strategy defeating both **Credential Stuffing** and **Offline DB Breach Cracking** simultaneously.

- **A.** Store hints plaintext
- **B.** Enforce FIDO2/MFA, breach-list screening, Argon2id salts & rate limits
- **C.** Force 8-char password changes monthly
- **D.** Hash with plain SHA-256

**47.** `[L5 · CompTIA-Sec+]` Why must **Access Reviews / Privileged Identity Lifecycle (Joiner-Mover-Leaver)** automate offboarding within minutes?

- **A.** Saves 5KB in `/etc/passwd`
- **B.** Orphaned accounts & role creep become prime ransomware pivot targets
- **C.** Disables PKI
- **D.** Speeds OSPF

**48.** `[L5 · CompTIA-Sec+]` How does fusing physical badge logs with logical VPN/SSH telemetry catch insider abuse?

- **A.** Flags impossible conflicts like Building badge swipe + overseas SSH!
- **B.** Maintains HVAC temperature
- **C.** Badges replace passwords
- **D.** Cameras run AES

**49.** `[L5 · Roadmap-Cyber]` Evaluate replacing long-lived static API keys with short-lived Ephemeral Tokens (`OIDC Workload Identity / STS`).

- **A.** Short tokens break TLS
- **B.** Workloads lack RAM
- **C.** Static keys are easier never to rotate
- **D.** Static keys linger until noticed; short tokens expire automatically

**50.** `[L5 · CompTIA-Sec+]` Synthesize how Unit 13 Foundations unlock Unit 14 SecOps/SIEM and Unit 16 Governance/Risk.

- **A.** IAM replaces incident response
- **B.** Verified Zero Trust IDs + PKI give SIEM high-confidence attribution
- **C.** Cryptography disables logging
- **D.** Zero Trust runs without logs
