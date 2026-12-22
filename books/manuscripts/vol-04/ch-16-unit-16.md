# Chapter 16: Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** CompTIA Security+ (U11–U14) + ADE 15.1200.30 + CTSO/CTFs · Risk SLE/ALE, NIST CSF 2.0/RMF, ISO 27001 & Privacy Laws

## Opening Case & Architecture

The CFO asks a single boardroom question: why spend \$12,000 a year on automated endpoint/SIEM hardening if a server is only worth \$100,000—meanwhile Legal warns that the new customer portal processes EU residents, payment cards, student records, and patient health notes across unmapped controls! Today you master Quantitative Risk (`SLE/ALE`), NIST CSF 2.0 & RMF, ISO 27001, GDPR/HIPAA/PCI-DSS/FERPA/SOX, CTFs, and your full 2-Year Security Engineering Capstone.

:::meme
**Expanding Brain Meme — Security Risk Justification**  
- *Broken Approach:* Saying 'Buy this firewall because hackers are scary' with zero numbers or compliance links.  
- *Engineering Standard:* Calculating `SLE = AV * EF`, `ALE = SLE * ARO`, net annual savings vs control cost, and mapping `NIST CSF 2.0 + PCI/HIPAA/GDPR/FERPA` gaps cleanly!
:::

## Lessons Overview

- **16.1 — Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001:** Calculate SLE/ALE ROI decisions, score NIST CSF 2.0 maturity across 6 functions, and manage vendor/supply-chain SBOM risk.
- **16.2 — Privacy Laws (GDPR/HIPAA/PCI/FERPA/SOX), Security Awareness & Stakeholder Briefs:** Map data classifications to regulatory obligations, communicate KPI/KRI risk to executives, and build human security culture.
- **16.3 — Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone:** Automate baseline compliance reporting cleanly, compete ethically in CTFs, and package your GitHub cybersecurity portfolio.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Write both quantitative risk equations: **SLE** = `___ x ___` and **ALE** = `___ x ___`.
2. List the **6 NIST CSF 2.0** Core Functions (remember the top-level 2.0 addition!): `______`, `________`, `_______`, `______`, `_______`, `_______`.
3. Which 4 high-level risk response strategies handle identified threats? (`_____`, `________`, `________`, `______`).
4. **Trace/Refactor:** Calculate `SLE`, `ALE`, and Net Annual Savings for a `$100,000` server facing `40%` (`0.40`) Exposure Factor with `0.50` ARO (once every 2 years) if mitigation costs `$12,000/yr`.
5. **Proof/Rationale:** Match each data domain to its governing law/standard: Credit Cards (`_______`), Medical PHI (`_____`), EU Resident PII (`____`), Student Education Records (`_____`), Public Corporate Financials (`___`).
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Spending \$40,000/yr to Protect Against a \$5,000/yr ALE Risk:** `Approving expensive controls exceeding the risk's Annualized Loss Expectancy` — Controls should make economic or regulatory sense (`ALE_before - ALE_after > control_cost`); otherwise consider transfer/acceptance cleanly.
2. **Tier 2 — Treating Compliance Checkboxes (`passed SOC 2 once`) as Permanent Security:** `Letting patches and monitoring rot 11 months until next annual audit` — Compliance is an annual snapshot; security is continuous engineering (`NIST CSF` + SIEM + TDD verification).
3. **Tier 3 — Missing NIST CSF 2.0 `Govern` Tier & `Recover` Gaps Under Board Metrics:** `Reporting 4/6 green functions while `Recover` sits at Tier 2 during ransomware drills` — Weakest continuity/governance link collapses the whole enterprise resilience posture; require uniform minimum maturity across all 6 functions.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Single Loss Expectancy (`SLE = AV * EF`)` | Expected dollar loss from ONE occurrence (`Asset Value x Exposure Factor percentage`). | `CompTIA-Sec+` |
| `Annualized Loss Expectancy (`ALE = SLE * ARO`)` | Expected yearly dollar loss (`SLE x Annualized Rate of Occurrence`). Buy mitigation if `ALE_saving > control_cost`. | `CompTIA-Sec+` |
| `Qualitative vs Quantitative Risk` | Qualitative scores High/Medium/Low rapidly via Likelihood x Impact matrices; Quantitative models objective dollar `ALE` cost-benefit. | `CompTIA-Sec+` |
| `Four Risk Treatment Strategies` | Mitigate (add controls), Transfer (cyber insurance/contract SLA), Avoid (stop risky activity), Accept (documented signoff). | `CompTIA-Sec+` |
| `Residual Risk vs Inherent Risk` | Inherent Risk = raw danger before controls; Residual Risk = remaining risk AFTER controls apply (accepted by executives). | `CompTIA-Sec+` |
| `NIST CSF 2.0 Six Core Functions` | `Govern` (new top-level 2.0), `Identify`, `Protect`, `Detect`, `Respond`, `Recover`. | `CompTIA-Sec+` |
| `NIST RMF (`SP 800-37`) Lifecycle` | Prepare -> Categorize -> Select -> Implement -> Assess -> Authorize (`ATO`) -> Monitor continuously. | `CompTIA-Sec+` |
| `ISO/IEC 27001 ISMS Standard` | International auditable specification for building, operating, and continually auditing an Information Security Management System (`ISMS`). | `CompTIA-Sec+` |
| `CIS Critical Security Controls` | Prioritized practical technical safeguard checklist (Inventory, Access, Vuln Mgmt, Logs, Backups) arranged in IG1–IG3. | `CompTIA-Sec+` |
| `SOC 2 Type I vs Type II Audit` | Type I assesses security control design at ONE point in time; Type II audits operating effectiveness continuously across 6–12 months. | `CompTIA-Sec+` |
| `Third-Party / Supply-Chain & SBOM` | Assess vendor posture via SOC 2/ISO audits, require Software Bill of Materials (`SBOM`), and verify signed artifacts. | `CompTIA-Sec+` |
| `Vendor Agreements (`SLA/NDA/MOU/ISA/BPA`)` | SLA (uptime guarantee), NDA (confidentiality), MOU (intent), ISA (interconnection rules), BPA (business partnership). | `CompTIA-Sec+` |
| `GDPR Scope & 72-Hour Rule` | Protects EU resident personal data globally; grants Right to Erasure/Access and demands breach reporting within 72 hours. | `CompTIA-Sec+` |
| `HIPAA (`PHI`) Compliance` | US healthcare regulation safeguarding Protected Health Information confidentiality, integrity, and electronic access security. | `CompTIA-Sec+` |
| `PCI-DSS (`Cardholder Data`)` | Payment industry standard securing credit card processing (`CDE` isolation, strong crypto, MFA, continuous vuln monitoring). | `CompTIA-Sec+` |
| `FERPA & COPPA Education/Youth Privacy` | FERPA safeguards student educational records cleanly in US schools; COPPA protects online collection from children under 13. | `CompTIA-Sec+` |
| `Sarbanes-Oxley (`SOX`) Controls` | Mandates strict financial audit integrity, Separation of Duties, and change-control logs for publicly traded corporations. | `CompTIA-Sec+` |
| `Data Roles (`Controller vs Processor`)` | Controller decides WHY and HOW personal data is processed (school/company); Processor processes it on behalf (`cloud SaaS`). | `CompTIA-Sec+` |
| `Data Classification & Sanitization` | Label Public/Internal/Confidential/Restricted; purge (`cryptographic erase`, overwrite, shred/degauss) media properly at End-of-Life. | `CompTIA-Sec+` |
| `KPI vs KRI Executive Metrics` | KPI tracks operational performance (`99% endpoints patched`); KRI warns of rising risk thresholds (`unpatched edge Criticals > 0`). | `CompTIA-Sec+` |
| `Effective Security Awareness Training` | Role-based simulations (coding for devs, phishing triage for finance, safe lab RoE for students) beating boring once-a-year slides. | `CompTIA-Sec+` |
| `Jeopardy vs Attack-Defense CTFs` | Jeopardy solves isolated challenge categories (Crypto, Forensics, Linux, Networking); Attack-Defense defends live services while capturing opponent flags. | `Roadmap-Cyber` |
| `Continuous Monitoring vs Point-in-Time Audit` | Automated telemetry verifies compliance posture daily rather than scrambling for binder screenshots every 12 months. | `Roadmap-Cyber` |
| `Technical-to-Business Risk Translation` | Connect `unpatched SSH` -> `downtime risk` -> `quantified $ALE + regulatory fine exposure` cleanly for executive signoff. | `CompTIA-Sec+` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 16 Chapter](../../../16-Risk-Governance-Compliance-and-Capstone/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-16/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 16 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Write both quantitative risk equations: **SLE** = `___ x ___` and **ALE** = `___ x ___`.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Spending \$40,000/yr to Protect Against a \$5,000/yr ALE Risk` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `CompTIA-Sec+`) — Dollar replacement or business value of an asset.
- **Q2:** `A` (L1, `CompTIA-Sec+`) — 0.40 EF means one incident destroys 40% of the asset's value.
- **Q3:** `C` (L1, `CompTIA-Sec+`) — Cybersecurity Framework version 2.0.
- **Q4:** `D` (L1, `CompTIA-Sec+`) — Protects investor financial reporting integrity.
- **Q5:** `D` (L1, `CompTIA-Sec+`) — Globally recognized ISMS certification framework.
- Full 50-question key: `16-Risk-Governance-Compliance-and-Capstone/quizzes/unit-test-50-answer-key.md`.
:::
