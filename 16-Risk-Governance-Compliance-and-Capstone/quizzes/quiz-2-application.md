# Unit 16 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone.

---

**1.** `[L3 · CompTIA-Sec+]` Calculate `compute_quantitative_risk(asset_value=100000, exposure_factor=0.40, aro=0.50, control_annual_cost=12000)`.

- **A.** SLE=12000, ALE=6000, ACCEPT
- **B.** SLE=40000, ALE=20000, MITIGATE (+8000 net savings)
- **C.** Raises ValueError
- **D.** SLE=20000, ALE=40000, ACCEPT

**2.** `[L4 · CompTIA-Sec+]` What does `compute_quantitative_risk(50000, 0.20, 0.25, 8000)` recommend (`SLE=10000, ALE=2500` vs `$8,000` control)?

- **A.** Avoid business
- **B.** ValueError
- **C.** MITIGATE
- **D.** ACCEPT_OR_TRANSFER (`$2,500 ALE` < `$8,000` annual control cost!)

**3.** `[L3 · CompTIA-Sec+]` Hospital student clinic processes cards (`cardholder`), PHI & student grades. Compliance map?

- **A.** Empty list
- **B.** ['GDPR', 'SOX']
- **C.** ['FERPA', 'HIPAA', 'PCI-DSS']
- **D.** ['PCI-DSS'] only

**4.** `[L3 · CompTIA-Sec+]` Run `score_nist_csf_maturity({'Govern':4,'Identify':3,'Protect':4,'Detect':3,'Respond':3,'Recover':2})`.

- **A.** compliant=False, gaps=['Recover']
- **B.** compliant=True
- **C.** gaps=['Govern']
- **D.** ValueError

**5.** `[L3 · Shell-Bash]` In `lab.sh`, what does `generate_exec_summary` output for 4 `PASS` lines and 1 `FAIL` line?

- **A.** Only failures
- **B.** Boolean True
- **C.** SyntaxError
- **D.** `PASS=4 FAIL=1`

**6.** `[L4 · CompTIA-Sec+]` Startup outsources all credit cards to Stripe iframes avoiding server storage. Risk strategy?

- **A.** Risk Acceptance
- **B.** Double Encryption
- **C.** Blind Ignorance
- **D.** Transference / Scope Avoidance (removes servers from PCI CDE audit scope)

**7.** `[L4 · CompTIA-Sec+]` Why plan carefully where GDPR Right to Erasure meets immutable WORM security logs?

- **A.** Laws ignore security
- **B.** WORM deletes app users
- **C.** GDPR bans logging completely
- **D.** Pseudonymize/minimize log fields + use short TTL keeping WORM integrity

**8.** `[L4 · CompTIA-Sec+]` Vendor won't share SOC 2 Type II, SBOM, or ISA before data integration. Best recommendation?

- **A.** Connect internal AD anyway
- **B.** Email root passwords
- **C.** Hold integration as high Supply-Chain Risk until SOC 2/ISO/DPA pass
- **D.** Disable firewall for convenience

**9.** `[L4 · CompTIA-Sec+]` Why present KEV SLAs & `$ALE` exposure to executives rather than `'42,000 blocked SYN scans'`?

- **A.** KRI/KPI risk costs guide budget choices while raw scan counts add noise
- **B.** Packet counts show business risk
- **C.** Executives love 400k iptables lines
- **D.** No difference

**10.** `[L3 · CompTIA-Sec+]` Why does `evaluate_capstone_readiness` require BOTH ALE savings AND CSF maturity >= 3?

- **A.** Raises CPU speed
- **B.** Combines verifiable technical defense cleanly with economic & policy rigor
- **C.** Risk math skips firewalls
- **D.** Governance replaces Linux

**11.** `[L5 · CompTIA-Sec+]` Select the integrated 2-year security architecture uniting all 16 Cyber-First Units.

- **A.** NIST CSF+ALE(16) -> Host/Linux(1-6) -> Net(7-12) -> ZT/SIEM/RoE(13-15)
- **B.** Disable logging to keep audits simple
- **C.** Use default passwords with Root UID 0 everywhere
- **D.** Install one antivirus program and sign off risk paper once

**12.** `[L5 · Roadmap-Cyber]` Why automate compliance checks via Bash/Python in CI/CD rather than annual manual audits?

- **A.** Stops internet traffic
- **B.** Catches ACL/S3/SUID drift in minutes and compiles year-round evidence
- **C.** Auditors forbid automation
- **D.** Manual screenshots never expire

**13.** `[L5 · CompTIA-Sec+]` Why is ignoring a flaw via informal Slack chat NEVER valid **Risk Acceptance**?

- **A.** Slack chats satisfy SOX/HIPAA
- **B.** Risks never expire
- **C.** Acceptance needs formal executive signoff, Risk Register & expiry review!
- **D.** Saves storage space

**14.** `[L5 · Roadmap-Cyber]` Why pair certifications alongside verifiable GitHub engineering labs & CTF writeups?

- **A.** Hide all lab projects
- **B.** Certificates alone guarantee skill
- **C.** Empty resumes beat verifiable code
- **D.** Demonstrates exam theory PLUS live verified Bash/Python system skills!

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | SLE = 100k*0.4 = 40k; ALE = 40k*0.5 = 20k; saving 20k vs 12k control cost yields +8k net value! |
| **Q2** | **D** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Never spend \$8,000/yr to mitigate a \$2,500/yr loss unless mandated! |
| **Q3** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | University clinic bookstore processing payments + health + student records triggers all 3 cleanly. |
| **Q4** | **A** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | NIST CSF 2.0 baseline enforces >= Tier 3 across every function; Recover=2 fails. |
| **Q5** | **D** | L3 | `Cert: Shell-Bash` | Domain: Lab | Produces concise executive control health counts directly from automated telemetry. |
| **Q6** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U11 | Scoping out sensitive data shrinks breach blast radius and audit cost dramatically. |
| **Q7** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U13 | Separating operational PII from short-retention security audit identifiers satisfies both. |
| **Q8** | **C** | L4 | `Cert: CompTIA-Sec+` | Sec+ U11 | Unverified third-party vendors regularly serve as upstream breach pivots. |
| **Q9** | **A** | L4 | `Cert: CompTIA-Sec+` | Stakeholders | Speak business impact, probability, and accountability clearly. |
| **Q10** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Unites technical mastery and executive decision making. |
| **Q11** | **A** | L5 | `Cert: CompTIA-Sec+` | Capstone Architecture | True cyber resilience fuses every systems, networking, detection, testing, and GRC layer. |
| **Q12** | **B** | L5 | `Cert: Roadmap-Cyber` | Compliance Automation | Compliance becomes an effortless byproduct of disciplined daily engineering. |
| **Q13** | **C** | L5 | `Cert: CompTIA-Sec+` | Governance | Every accepted risk belongs in a reviewed time-bound Risk Register. |
| **Q14** | **D** | L5 | `Cert: Roadmap-Cyber` | Career Launch | Demonstrable proof-of-work + industry certifications set graduates apart immediately. |
