# Unit 16 — Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Volume 4: Zero Trust, SecOps Forensics, Ethical Hacking & GRC Capstone**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** CompTIA Security+ (U11–U14) + ADE 15.1200.30 + CTSO/CTFs · Risk SLE/ALE, NIST CSF 2.0/RMF, ISO 27001 & Privacy Laws

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-16-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-16/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit

The CFO asks a single boardroom question: why spend \$12,000 a year on automated endpoint/SIEM hardening if a server is only worth \$100,000—meanwhile Legal warns that the new customer portal processes EU residents, payment cards, student records, and patient health notes across unmapped controls! Today you master Quantitative Risk (`SLE/ALE`), NIST CSF 2.0 & RMF, ISO 27001, GDPR/HIPAA/PCI-DSS/FERPA/SOX, CTFs, and your full 2-Year Security Engineering Capstone.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 16 ENGINEERING WORKFLOW                 |
+-------------------------------------------------------------------------+
|  1. Pre-Unit Baseline  -->  2. Paper Worksheet (Offline Proofs/Tracing) |
|         |                                     |                         |
|         v                                     v                         |
|  3. Lessons .1 to .3   -->  4. Lesson .4 Tiered Bug Hunt & Quiz 1/2    |
|         |                                     |                         |
|         v                                     v                         |
|  5. Red -> Green TDD Labs (Python & Bash) --> 6. Lesson .5 Studio Demo  |
+-------------------------------------------------------------------------+
```

---

## 2. Five-Lesson Study Map

| Lesson | Topic & Focus | Standards | Quick Links |
|---|---|---|---|
| `16.1` | [Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001](./01-Quantitative-Risk-NIST-CSF-RMF-and-ISO-27001/readme.md) | CompTIA Sec+ U11–U12 | [Plan](./01-Quantitative-Risk-NIST-CSF-RMF-and-ISO-27001/lesson-plan.md) · [Worksheet](./01-Quantitative-Risk-NIST-CSF-RMF-and-ISO-27001/student-lesson.md) · [Slides](./01-Quantitative-Risk-NIST-CSF-RMF-and-ISO-27001/slides/slides.md) |
| `16.2` | [Privacy Laws (GDPR/HIPAA/PCI/FERPA/SOX), Security Awareness & Stakeholder Briefs](./02-Privacy-Laws-Compliance-and-Stakeholder-Comms/readme.md) | CompTIA Sec+ U13–U14 | [Plan](./02-Privacy-Laws-Compliance-and-Stakeholder-Comms/lesson-plan.md) · [Worksheet](./02-Privacy-Laws-Compliance-and-Stakeholder-Comms/student-lesson.md) · [Slides](./02-Privacy-Laws-Compliance-and-Stakeholder-Comms/slides/slides.md) |
| `16.3` | [Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone](./03-Security-Automation-CTFs-and-Career-Launch/readme.md) | ADE NetSec · Roadmap-Cyber | [Plan](./03-Security-Automation-CTFs-and-Career-Launch/lesson-plan.md) · [Worksheet](./03-Security-Automation-CTFs-and-Career-Launch/student-lesson.md) · [Slides](./03-Security-Automation-CTFs-and-Career-Launch/slides/slides.md) |
| `16.4` | [Unit 16 Review, Vocabulary Terms, Bug Hunt & Final Certification Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CompTIA Sec+ Final Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `16.5` | [Applied Cases (case1–case4) & 2-Year Cyber-First Capstone Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | Cyber-First Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 16.1 — Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001

**Standards:** `CompTIA Sec+ U11–U12`  
**Summary:** Calculate SLE/ALE ROI decisions, score NIST CSF 2.0 maturity across 6 functions, and manage vendor/supply-chain SBOM risk.

When engineers skip foundational mental models in `Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (16.1)
1. State the exact invariant or specification governing `Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 16.2 — Privacy Laws (GDPR/HIPAA/PCI/FERPA/SOX), Security Awareness & Stakeholder Briefs

**Standards:** `CompTIA Sec+ U13–U14`  
**Summary:** Map data classifications to regulatory obligations, communicate KPI/KRI risk to executives, and build human security culture.

Building resilient systems means designing defensively at the boundary. In Lesson `16.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`16.2`)

```python
print("[Unit 16 Worked Demo] Quantitative Risk SLE / ALE")
av, ef, aro = 100000.0, 0.40, 0.50
sle = av * ef
ale = sle * aro
print(f"SLE=${sle:,.2f} -> ALE=${ale:,.2f}/yr")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 16 Bash Demo] Control Summary Counter"
printf "CTRL1:PASS\nCTRL2:PASS\nCTRL3:FAIL\n" | grep -c ":PASS$"
```

### Lesson 16.3 — Security Automation, Jeopardy/Attack-Defense CTFs, CTSOs & 2-Year Career Capstone

**Standards:** `ADE NetSec · Roadmap-Cyber`  
**Summary:** Automate baseline compliance reporting cleanly, compete ethically in CTFs, and package your GitHub cybersecurity portfolio.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 16 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-16/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 16.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 16`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Single Loss Expectancy (`SLE = AV * EF`)` | Expected dollar loss from ONE occurrence (`Asset Value x Exposure Factor percentage`). | L1 Remember | `CompTIA-Sec+` | Risk Math |
| `Annualized Loss Expectancy (`ALE = SLE * ARO`)` | Expected yearly dollar loss (`SLE x Annualized Rate of Occurrence`). Buy mitigation if `ALE_saving > control_cost`. | L3 Apply | `CompTIA-Sec+` | Risk Math |
| `Qualitative vs Quantitative Risk` | Qualitative scores High/Medium/Low rapidly via Likelihood x Impact matrices; Quantitative models objective dollar `ALE` cost-benefit. | L2 Understand | `CompTIA-Sec+` | Risk |
| `Four Risk Treatment Strategies` | Mitigate (add controls), Transfer (cyber insurance/contract SLA), Avoid (stop risky activity), Accept (documented signoff). | L1 Remember | `CompTIA-Sec+` | Risk |
| `Residual Risk vs Inherent Risk` | Inherent Risk = raw danger before controls; Residual Risk = remaining risk AFTER controls apply (accepted by executives). | L2 Understand | `CompTIA-Sec+` | Risk |
| `NIST CSF 2.0 Six Core Functions` | `Govern` (new top-level 2.0), `Identify`, `Protect`, `Detect`, `Respond`, `Recover`. | L1 Remember | `CompTIA-Sec+` | Frameworks |
| `NIST RMF (`SP 800-37`) Lifecycle` | Prepare -> Categorize -> Select -> Implement -> Assess -> Authorize (`ATO`) -> Monitor continuously. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| `ISO/IEC 27001 ISMS Standard` | International auditable specification for building, operating, and continually auditing an Information Security Management System (`ISMS`). | L1 Remember | `CompTIA-Sec+` | Frameworks |
| `CIS Critical Security Controls` | Prioritized practical technical safeguard checklist (Inventory, Access, Vuln Mgmt, Logs, Backups) arranged in IG1–IG3. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| `SOC 2 Type I vs Type II Audit` | Type I assesses security control design at ONE point in time; Type II audits operating effectiveness continuously across 6–12 months. | L2 Understand | `CompTIA-Sec+` | Compliance |
| `Third-Party / Supply-Chain & SBOM` | Assess vendor posture via SOC 2/ISO audits, require Software Bill of Materials (`SBOM`), and verify signed artifacts. | L2 Understand | `CompTIA-Sec+` | Supply Chain |
| `Vendor Agreements (`SLA/NDA/MOU/ISA/BPA`)` | SLA (uptime guarantee), NDA (confidentiality), MOU (intent), ISA (interconnection rules), BPA (business partnership). | L1 Remember | `CompTIA-Sec+` | Legal |
| `GDPR Scope & 72-Hour Rule` | Protects EU resident personal data globally; grants Right to Erasure/Access and demands breach reporting within 72 hours. | L2 Understand | `CompTIA-Sec+` | Privacy |
| `HIPAA (`PHI`) Compliance` | US healthcare regulation safeguarding Protected Health Information confidentiality, integrity, and electronic access security. | L1 Remember | `CompTIA-Sec+` | Privacy |
| `PCI-DSS (`Cardholder Data`)` | Payment industry standard securing credit card processing (`CDE` isolation, strong crypto, MFA, continuous vuln monitoring). | L1 Remember | `CompTIA-Sec+` | Compliance |
| `FERPA & COPPA Education/Youth Privacy` | FERPA safeguards student educational records cleanly in US schools; COPPA protects online collection from children under 13. | L1 Remember | `CompTIA-Sec+` | Privacy |
| `Sarbanes-Oxley (`SOX`) Controls` | Mandates strict financial audit integrity, Separation of Duties, and change-control logs for publicly traded corporations. | L1 Remember | `CompTIA-Sec+` | Compliance |
| `Data Roles (`Controller vs Processor`)` | Controller decides WHY and HOW personal data is processed (school/company); Processor processes it on behalf (`cloud SaaS`). | L2 Understand | `CompTIA-Sec+` | Privacy |
| `Data Classification & Sanitization` | Label Public/Internal/Confidential/Restricted; purge (`cryptographic erase`, overwrite, shred/degauss) media properly at End-of-Life. | L2 Understand | `CompTIA-Sec+` | Data Lifecycle |
| `KPI vs KRI Executive Metrics` | KPI tracks operational performance (`99% endpoints patched`); KRI warns of rising risk thresholds (`unpatched edge Criticals > 0`). | L2 Understand | `CompTIA-Sec+` | Governance |
| `Effective Security Awareness Training` | Role-based simulations (coding for devs, phishing triage for finance, safe lab RoE for students) beating boring once-a-year slides. | L2 Understand | `CompTIA-Sec+` | Human Layer |
| `Jeopardy vs Attack-Defense CTFs` | Jeopardy solves isolated challenge categories (Crypto, Forensics, Linux, Networking); Attack-Defense defends live services while capturing opponent flags. | L2 Understand | `Roadmap-Cyber` | CTFs |
| `Continuous Monitoring vs Point-in-Time Audit` | Automated telemetry verifies compliance posture daily rather than scrambling for binder screenshots every 12 months. | L3 Apply | `Roadmap-Cyber` | Automation |
| `Technical-to-Business Risk Translation` | Connect `unpatched SSH` -> `downtime risk` -> `quantified $ALE + regulatory fine exposure` cleanly for executive signoff. | L3 Apply | `CompTIA-Sec+` | Leadership |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Expanding Brain Meme — Security Risk Justification**  
> - *Naive / Broken Habit:* Saying 'Buy this firewall because hackers are scary' with zero numbers or compliance links.  
> - *Cyber-First Engineering Standard:* Calculating `SLE = AV * EF`, `ALE = SLE * ARO`, net annual savings vs control cost, and mapping `NIST CSF 2.0 + PCI/HIPAA/GDPR/FERPA` gaps cleanly!

### Tier 1 — Spending \$40,000/yr to Protect Against a \$5,000/yr ALE Risk

```text
Approving expensive controls exceeding the risk's Annualized Loss Expectancy
```

> **Root Cause & Fix:** Controls should make economic or regulatory sense (`ALE_before - ALE_after > control_cost`); otherwise consider transfer/acceptance cleanly.

### Tier 2 — Treating Compliance Checkboxes (`passed SOC 2 once`) as Permanent Security

```text
Letting patches and monitoring rot 11 months until next annual audit
```

> **Root Cause & Fix:** Compliance is an annual snapshot; security is continuous engineering (`NIST CSF` + SIEM + TDD verification).

### Tier 3 — Missing NIST CSF 2.0 `Govern` Tier & `Recover` Gaps Under Board Metrics

```text
Reporting 4/6 green functions while `Recover` sits at Tier 2 during ransomware drills
```

> **Root Cause & Fix:** Weakest continuity/governance link collapses the whole enterprise resilience posture; require uniform minimum maturity across all 6 functions.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-16/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 16`.

- **Question 1 Drill:** Write both quantitative risk equations: **SLE** = `___ x ___` and **ALE** = `___ x ___`.
- **Question 2 Drill:** List the **6 NIST CSF 2.0** Core Functions (remember the top-level 2.0 addition!): `______`, `________`, `_______`, `______`, `_______`, `_______`.
- **Question 3 Drill:** Which 4 high-level risk response strategies handle identified threats? (`_____`, `________`, `________`, `______`).

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-16/`):

```bash
python3 16-Risk-Governance-Compliance-and-Capstone/01-Quantitative-Risk-NIST-CSF-RMF-and-ISO-27001/code/lesson_demo.py
bash 16-Risk-Governance-Compliance-and-Capstone/03-Security-Automation-CTFs-and-Career-Launch/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-16/test_lab.py -v && bash 0-student_files/unit-16/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — SLE/ALE Risk Cost-Benefit Engine:** Compute Single/Annualized Loss Expectancy and net control savings for board proposals.
- **`case2` — Multi-Regulation Data Scope Mapper:** Classify data flags into exact PCI-DSS, HIPAA, GDPR, FERPA, and SOX control regimes.
- **`case3` — NIST CSF 2.0 6-Function Maturity Auditor:** Evaluate Govern, Identify, Protect, Detect, Respond, and Recover tiers against target baselines.
- **`case4` — Executive Security Posture Summarizer:** Aggregate Bash compliance check telemetry cleanly into auditable PASS/FAIL KPI summaries.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-04/ch-16-unit-16.md).
