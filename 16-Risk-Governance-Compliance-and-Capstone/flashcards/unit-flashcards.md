# Unit 16 Master Flashcard Deck (24 Cards) — Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 16` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Single Loss Expectancy (`SLE = AV * EF`) | Expected dollar loss from ONE occurrence (`Asset Value x Exposure Factor percentage`). | L1 Remember | `CompTIA-Sec+` | Risk Math |
| 2 | Annualized Loss Expectancy (`ALE = SLE * ARO`) | Expected yearly dollar loss (`SLE x Annualized Rate of Occurrence`). Buy mitigation if `ALE_saving > control_cost`. | L3 Apply | `CompTIA-Sec+` | Risk Math |
| 3 | Qualitative vs Quantitative Risk | Qualitative scores High/Medium/Low rapidly via Likelihood x Impact matrices; Quantitative models objective dollar `ALE` cost-benefit. | L2 Understand | `CompTIA-Sec+` | Risk |
| 4 | Four Risk Treatment Strategies | Mitigate (add controls), Transfer (cyber insurance/contract SLA), Avoid (stop risky activity), Accept (documented signoff). | L1 Remember | `CompTIA-Sec+` | Risk |
| 5 | Residual Risk vs Inherent Risk | Inherent Risk = raw danger before controls; Residual Risk = remaining risk AFTER controls apply (accepted by executives). | L2 Understand | `CompTIA-Sec+` | Risk |
| 6 | NIST CSF 2.0 Six Core Functions | `Govern` (new top-level 2.0), `Identify`, `Protect`, `Detect`, `Respond`, `Recover`. | L1 Remember | `CompTIA-Sec+` | Frameworks |
| 7 | NIST RMF (`SP 800-37`) Lifecycle | Prepare -> Categorize -> Select -> Implement -> Assess -> Authorize (`ATO`) -> Monitor continuously. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| 8 | ISO/IEC 27001 ISMS Standard | International auditable specification for building, operating, and continually auditing an Information Security Management System (`ISMS`). | L1 Remember | `CompTIA-Sec+` | Frameworks |
| 9 | CIS Critical Security Controls | Prioritized practical technical safeguard checklist (Inventory, Access, Vuln Mgmt, Logs, Backups) arranged in IG1–IG3. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| 10 | SOC 2 Type I vs Type II Audit | Type I assesses security control design at ONE point in time; Type II audits operating effectiveness continuously across 6–12 months. | L2 Understand | `CompTIA-Sec+` | Compliance |
| 11 | Third-Party / Supply-Chain & SBOM | Assess vendor posture via SOC 2/ISO audits, require Software Bill of Materials (`SBOM`), and verify signed artifacts. | L2 Understand | `CompTIA-Sec+` | Supply Chain |
| 12 | Vendor Agreements (`SLA/NDA/MOU/ISA/BPA`) | SLA (uptime guarantee), NDA (confidentiality), MOU (intent), ISA (interconnection rules), BPA (business partnership). | L1 Remember | `CompTIA-Sec+` | Legal |
| 13 | GDPR Scope & 72-Hour Rule | Protects EU resident personal data globally; grants Right to Erasure/Access and demands breach reporting within 72 hours. | L2 Understand | `CompTIA-Sec+` | Privacy |
| 14 | HIPAA (`PHI`) Compliance | US healthcare regulation safeguarding Protected Health Information confidentiality, integrity, and electronic access security. | L1 Remember | `CompTIA-Sec+` | Privacy |
| 15 | PCI-DSS (`Cardholder Data`) | Payment industry standard securing credit card processing (`CDE` isolation, strong crypto, MFA, continuous vuln monitoring). | L1 Remember | `CompTIA-Sec+` | Compliance |
| 16 | FERPA & COPPA Education/Youth Privacy | FERPA safeguards student educational records cleanly in US schools; COPPA protects online collection from children under 13. | L1 Remember | `CompTIA-Sec+` | Privacy |
| 17 | Sarbanes-Oxley (`SOX`) Controls | Mandates strict financial audit integrity, Separation of Duties, and change-control logs for publicly traded corporations. | L1 Remember | `CompTIA-Sec+` | Compliance |
| 18 | Data Roles (`Controller vs Processor`) | Controller decides WHY and HOW personal data is processed (school/company); Processor processes it on behalf (`cloud SaaS`). | L2 Understand | `CompTIA-Sec+` | Privacy |
| 19 | Data Classification & Sanitization | Label Public/Internal/Confidential/Restricted; purge (`cryptographic erase`, overwrite, shred/degauss) media properly at End-of-Life. | L2 Understand | `CompTIA-Sec+` | Data Lifecycle |
| 20 | KPI vs KRI Executive Metrics | KPI tracks operational performance (`99% endpoints patched`); KRI warns of rising risk thresholds (`unpatched edge Criticals > 0`). | L2 Understand | `CompTIA-Sec+` | Governance |
| 21 | Effective Security Awareness Training | Role-based simulations (coding for devs, phishing triage for finance, safe lab RoE for students) beating boring once-a-year slides. | L2 Understand | `CompTIA-Sec+` | Human Layer |
| 22 | Jeopardy vs Attack-Defense CTFs | Jeopardy solves isolated challenge categories (Crypto, Forensics, Linux, Networking); Attack-Defense defends live services while capturing opponent flags. | L2 Understand | `Roadmap-Cyber` | CTFs |
| 23 | Continuous Monitoring vs Point-in-Time Audit | Automated telemetry verifies compliance posture daily rather than scrambling for binder screenshots every 12 months. | L3 Apply | `Roadmap-Cyber` | Automation |
| 24 | Technical-to-Business Risk Translation | Connect `unpatched SSH` -> `downtime risk` -> `quantified $ALE + regulatory fine exposure` cleanly for executive signoff. | L3 Apply | `CompTIA-Sec+` | Leadership |
