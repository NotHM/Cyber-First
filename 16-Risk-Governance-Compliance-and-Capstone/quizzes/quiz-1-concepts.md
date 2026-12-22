# Unit 16 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone.

---

**1.** `[L1 · CompTIA-Sec+]` What formula calculates **Single Loss Expectancy (`SLE`)**?

- **A.** ALE x Years
- **B.** AV / ARO
- **C.** RPO + RTO
- **D.** Asset Value (`AV`) x Exposure Factor (`EF`)

**2.** `[L1 · CompTIA-Sec+]` What formula calculates **Annualized Loss Expectancy (`ALE`)**?

- **A.** SLE x Annualized Rate of Occurrence (`ARO`)
- **B.** AV + EF
- **C.** Control Cost / 2
- **D.** RTO x 12

**3.** `[L1 · CompTIA-Sec+]` Which NEW top-level function did **NIST CSF 2.0** add above Identify, Protect, Detect, Respond, Recover?

- **A.** Encrypt
- **B.** Govern
- **C.** Hack
- **D.** Inspect

**4.** `[L1 · CompTIA-Sec+]` Which US federal regulation strictly protects student academic transcripts and educational records (`K-12/College`)?

- **A.** HIPAA
- **B.** SOX
- **C.** PCI-DSS
- **D.** FERPA

**5.** `[L1 · CompTIA-Sec+]` Which standard governs organizations storing, processing, or transmitting credit/debit card numbers?

- **A.** ASHRAE
- **B.** PCI-DSS
- **C.** HIPAA
- **D.** FERPA

**6.** `[L1 · CompTIA-Sec+]` Within what maximum window must GDPR reportable personal-data breaches reach regulators?

- **A.** 30 days
- **B.** 72 hours
- **C.** Zero notice
- **D.** 1 year

**7.** `[L1 · CompTIA-Sec+]` Which risk response strategy buys cyber insurance or outsources payment processing to shift financial loss cleanly?

- **A.** Acceptance
- **B.** Transference
- **C.** Avoidance
- **D.** Mitigation

**8.** `[L2 · CompTIA-Sec+]` How does a **SOC 2 Type II** audit demonstrate higher trust than a **SOC 2 Type I** report?

- **A.** Type II skips controls
- **B.** Identical scope
- **C.** Type II audits continuous months of operation; Type I checks 1 day design
- **D.** Type I takes 2 years

**9.** `[L2 · CompTIA-Sec+]` What is a **Software Bill of Materials (`SBOM`)** used for in Supply Chain Risk Management?

- **A.** Replaces firewalls
- **B.** Inventories every open-source/3rd-party dependency for rapid CVE triage
- **C.** Measures server rack weight
- **D.** Encrypts DNS packets

**10.** `[L1 · CompTIA-Sec+]` Which federal healthcare privacy statute secures Protected Health Information (`PHI`)?

- **A.** SOX
- **B.** FERPA
- **C.** HIPAA
- **D.** GDPR

**11.** `[L1 · CompTIA-Sec+]` What risk remains AFTER deploying firewall, MFA, and EDR controls cleanly?

- **A.** Zero Risk
- **B.** Inherent Risk
- **C.** Residual Risk
- **D.** SLE

**12.** `[L1 · CompTIA-Sec+]` Which agreement explicitly specifies technical security rules before linking two partner corporate networks together?

- **A.** Public EULA
- **B.** ISA (Interconnection Security Agreement)
- **C.** Warranty card
- **D.** NDA

**13.** `[L2 · CompTIA-Sec+]` Why purge retired SSD/NVMe drives via Crypto Erase or shredding rather than simple `rm`?

- **A.** Shredding speeds laptops
- **B.** Formatting twice disables AES
- **C.** Files auto-expire
- **D.** `rm` leaves data blocks recoverable; crypto erase or shredding kills PII

**14.** `[L1 · Roadmap-Cyber]` Which CTF format challenges teams across point-scored Crypto, Forensics, Linux & Network tasks?

- **A.** Single login form
- **B.** Manual cable crimping only
- **C.** Paper essay
- **D.** Jeopardy-style CTF

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U11 | Measures dollar damage of a single incident. |
| **Q2** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U11 | Represents average expected annual cost before controls. |
| **Q3** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U12 | Governance aligns cybersecurity strategy and oversight across all 5 technical functions. |
| **Q4** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U13 | Family Educational Rights and Privacy Act governs student records. |
| **Q5** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U13 | Payment Card Industry Data Security Standard protects Cardholder Data. |
| **Q6** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U13 | Strict 72-hour notification deadline mandates fast PICERL readiness. |
| **Q7** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U11 | Transfers financial impact without erasing operational responsibility. |
| **Q8** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U12 | Sustained operational proof defeats audit-day theater. |
| **Q9** | **B** | L2 | `Cert: CompTIA-Sec+` | Sec+ U11 | Critical visibility after vendor/open-source library disclosures. |
| **Q10** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U13 | Health Insurance Portability and Accountability Act protects clinical data. |
| **Q11** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U11 | Residual risk cannot drop to zero cleanly—it must be formally signed/accepted by management. |
| **Q12** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U12 | Pairs security boundary requirements alongside MOU business goals. |
| **Q13** | **D** | L2 | `Cert: CompTIA-Sec+` | Sec+ U14 | NIST SP 800-88 aligns Purge/Destroy methods to media type cleanly. |
| **Q14** | **D** | L1 | `Cert: Roadmap-Cyber` | CTFs | Jeopardy CTFs build analytical skills cleanly across diverse cybersecurity tracks. |
