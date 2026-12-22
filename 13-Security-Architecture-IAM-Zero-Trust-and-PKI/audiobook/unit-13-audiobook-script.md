# Cyber-First Audio Episode 13: Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Four, Episode Thirteen! We enter the capstone cybersecurity track aligned to CompTIA Security Plus and the Cyber Security roadmap. Think back to older corporate networks built like a medieval castle with a giant outer wall: once someone phished one employee's password over VPN, they walked straight across every internal server completely trusted! Today we replace that brittle castle-and-moat model with Zero Trust: never trust implicitly, always verify explicitly per request across both user identity AND compliant device health. [PAUSE 2s] Master three non-negotiable pillars in this chapter. First, Identity and Federation: understand AAA accounting, TACACS plus versus RADIUS, Kerberos ticket lifetimes, SAML and OpenID Connect, and phishing-resistant FIDO2 authentication. Second, Cryptography done right: reserve symmetric AES-GCM for fast bulk privacy, asymmetric ECC for key transport and digital signatures with Perfect Forward Secrecy, unique random salts plus slow PBKDF2 or Argon2 for passwords, and constant-time comparison to defeat timing leaks. Third, Public Key Infrastructure: enforce unbroken X.509 trust chains, offline root authorities, OCSP revocation checks, and DNSSEC! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: CIA Triad + Non-Repudiation. Confidentiality (privacy), Integrity (tamper detection), Availability (uptime), Non-Repudiation (undeniable digital proof). [PAUSE 2s]

Next concept: Threat Actor Profiles. APT (state-sponsored persistent), Cybercriminal (profit), Hacktivist (ideology), Insider (trusted abuse), Script Kiddie. [PAUSE 2s]

Next concept: Phishing, Vishing & Smishing. Deceptive lures via Email (phishing), Voice call (vishing), or SMS text (smishing) stealing credentials/MFA. [PAUSE 2s]

Next concept: AAA Framework. Identification (who you claim), Authentication (proof), Authorization (permissions), Accounting (audit logs). [PAUSE 2s]

Next concept: RADIUS vs TACACS+. RADIUS (UDP) encrypts password only, combines Auth+Authz; TACACS+ (TCP) encrypts full packet and separates Auth/Authz/Acct. [PAUSE 2s]

Next concept: Kerberos Architecture (KDC, TGT, TGS). Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 13. [PAUSE 4s] You are ready to build and verify!
