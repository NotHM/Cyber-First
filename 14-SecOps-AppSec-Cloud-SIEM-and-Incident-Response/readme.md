# Unit 14 — Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Volume 4: Zero Trust, SecOps Forensics, Ethical Hacking & GRC Capstone**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** CompTIA Security+ (U5–U10) -> SY0-601/701 · OWASP, Cloud S3/IAM, SIEM/ATT&CK & PICERL DFIR/DRP

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-14-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-14/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal

Within five minutes on a Sunday night, SIEM alerts correlate four failed SSH logins from `203.0.113.88` followed by a successful login as `ops`, an impossible-travel login from overseas 62 seconds later, and a 1.5 GB outbound transfer—while web logs show path-traversal `../../` attempts hitting an unencrypted public S3 staging bucket! Today you engineer OWASP defenses, Cloud S3/IAM controls, Z-score SIEM correlators, MITRE ATT&CK threat hunting, and PICERL Digital Forensics.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 14 ENGINEERING WORKFLOW                 |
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
| `14.1` | [Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)](./01-Defense-in-Depth-EDR-OWASP-Top-10-and-Cloud-Security/readme.md) | CompTIA Sec+ U5–U7 | [Plan](./01-Defense-in-Depth-EDR-OWASP-Top-10-and-Cloud-Security/lesson-plan.md) · [Worksheet](./01-Defense-in-Depth-EDR-OWASP-Top-10-and-Cloud-Security/student-lesson.md) · [Slides](./01-Defense-in-Depth-EDR-OWASP-Top-10-and-Cloud-Security/slides/slides.md) |
| `14.2` | [SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting](./02-SIEM-SOAR-Logs-MITRE-ATTACK-and-Threat-Hunting/readme.md) | CompTIA Sec+ U8 | [Plan](./02-SIEM-SOAR-Logs-MITRE-ATTACK-and-Threat-Hunting/lesson-plan.md) · [Worksheet](./02-SIEM-SOAR-Logs-MITRE-ATTACK-and-Threat-Hunting/student-lesson.md) · [Slides](./02-SIEM-SOAR-Logs-MITRE-ATTACK-and-Threat-Hunting/slides/slides.md) |
| `14.3` | [PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)](./03-Incident-Response-PICERL-Digital-Forensics-and-DRP/readme.md) | CompTIA Sec+ U9–U10 | [Plan](./03-Incident-Response-PICERL-Digital-Forensics-and-DRP/lesson-plan.md) · [Worksheet](./03-Incident-Response-PICERL-Digital-Forensics-and-DRP/student-lesson.md) · [Slides](./03-Incident-Response-PICERL-Digital-Forensics-and-DRP/slides/slides.md) |
| `14.4` | [Unit 14 Review, Vocabulary Terms, Bug Hunt & Security+ Ch5–10 Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | Security+ Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `14.5` | [Applied Cases (case1–case4) & SIEM/OWASP/DFIR Suite Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | Security+ Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 14.1 — Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)

**Standards:** `CompTIA Sec+ U5–U7`  
**Summary:** Apply OWASP parameterized queries, HTML escaping, path-traversal jails, EDR/DLP controls, and Cloud S3/IAM least privilege.

When engineers skip foundational mental models in `Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (14.1)
1. State the exact invariant or specification governing `Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 14.2 — SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting

**Standards:** `CompTIA Sec+ U8`  
**Summary:** Detect credential compromise, impossible travel, and statistical egress Z-score anomalies across Windows/Linux logs.

Building resilient systems means designing defensively at the boundary. In Lesson `14.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`14.2`)

```python
import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 14 Bash Demo] Portable SHA-256 Digest Helper"
if command -v shasum >/dev/null 2>&1; then printf "demo" | shasum -a 256; else printf "demo" | sha256sum; fi
```

### Lesson 14.3 — PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)

**Standards:** `CompTIA Sec+ U9–U10`  
**Summary:** Execute PICERL containment/eradication, preserve SHA-256 forensic chains, and size Hot/Warm/Cold DRP sites.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 14 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-14/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 14.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 14`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Defense in Depth Layers` | Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. | L2 Understand | `CompTIA-Sec+` | Architecture |
| `Antivirus (Signature) vs EDR/XDR (Behavioral)` | Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. | L2 Understand | `CompTIA-Sec+` | SecOps |
| `DLP (Data Loss Prevention)` | Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. | L1 Remember | `CompTIA-Sec+` | Controls |
| `WAF vs Network Firewall (NGFW)` | NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. | L2 Understand | `CompTIA-Sec+` | Controls |
| `OWASP SQL Injection Primary Defense` | Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. | L3 Apply | `CompTIA-Sec+` | AppSec |
| `OWASP XSS (`Cross-Site Scripting`) Defense` | Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies. | L3 Apply | `CompTIA-Sec+` | AppSec |
| `Path Traversal Defense (`realpath` Jail)` | Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`. | L3 Apply | `Roadmap-Cyber` | AppSec |
| `CSRF & SSRF Contrast` | CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`). | L2 Understand | `Roadmap-Cyber` | AppSec |
| `SAST vs DAST Application Testing` | SAST scans source code white-box before build (`shift-left`); DAST probes live running web apps black-box in staging. | L2 Understand | `CompTIA-Sec+` | AppSec |
| `Cloud Shared Responsibility Model` | Provider secures physical cloud fabric (`Security OF Cloud`); customer configures IAM, OS patches, encryption, and S3 buckets (`Security IN Cloud`). | L2 Understand | `CompTIA-Sec+` | Cloud |
| `S3 Bucket Hardening Baseline` | Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access. | L3 Apply | `CompTIA-Sec+` | Cloud |
| `SIEM vs SOAR` | SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host). | L2 Understand | `CompTIA-Sec+` | SecOps |
| `Windows Event IDs (`4624/4625/4688`)` | `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| `Statistical Z-Score Anomaly (`Z = (x-mu)/sigma`)` | Measures how many standard deviations an egress byte count sits above normal baseline (`Z >= 2.5–3.0` flags outlier). | L3 Apply | `Roadmap-Cyber` | Threat Hunting |
| `MITRE ATT&CK Tactics Focus` | Categorizes adversary post-access behaviors cleanly across high-level Tactics (Initial Access, Execution, Persistence, Exfiltration). | L2 Understand | `CompTIA-Sec+` | Frameworks |
| `Cyber Kill Chain vs Diamond Model` | Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| `PICERL Incident Response Phases` | Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned. | L1 Remember | `CompTIA-Sec+` | IR |
| `Containment: Short-Term vs Long-Term` | Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild. | L2 Understand | `CompTIA-Sec+` | IR |
| `Forensic Order of Volatility (RFC 3227)` | Capture fastest-vanishing data first: CPU registers/cache -> RAM memory -> Swap/network state -> Disk drives -> Backups. | L2 Understand | `CompTIA-Sec+` | Forensics |
| `Chain of Custody & Write Blockers` | Documents every handler + timestamp alongside hardware write-blocker imaging and SHA-256 verification hash. | L3 Apply | `CompTIA-Sec+` | Forensics |
| `Legal Hold vs Data Retention` | Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence. | L1 Remember | `CompTIA-Sec+` | Forensics |
| `RPO vs RTO Definitions` | `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime. | L1 Remember | `CompTIA-Sec+` | DRP |
| `Hot vs Warm vs Cold DRP Site` | `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO). | L2 Understand | `CompTIA-Sec+` | DRP |
| `MTTR vs MTBF Reliability Metrics` | `MTBF` = Mean Time Between Failures (uptime); `MTTR` = Mean Time To Repair (restoration speed). | L1 Remember | `CompTIA-Sec+` | Continuity |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **This Is Fine Dog Meme — Unmonitored Security Alerts**  
> - *Naive / Broken Habit:* Forwarding 10 million daily logs into `/dev/null` with `chmod 777` forensic evidence and a Cold Site DRP for a 5-minute SLA.  
> - *Cyber-First Engineering Standard:* Deploying correlated SIEM Z-score triggers, SOAR containment, SHA-256 chain of custody, OWASP escaping/jails, and Hot-Site DRP!

### Tier 1 — Prefix String Check Without Trailing `os.sep` (`../uploads-evil`)

```text
if resolved.startswith('/srv/uploads'): allow()
```

> **Root Cause & Fix:** `/srv/uploads-evil/x` starts with `'/srv/uploads'`! Always check `target == root or target.startswith(root + os.sep)` after `realpath`.

### Tier 2 — Contaminating Original Evidence Without Hashing First

```text
Booting a compromised disk directly or running tools without SHA-256 chain-of-custody manifest
```

> **Root Cause & Fix:** Alters MAC timestamps and ruins legal admissibility! Acquire volatile RAM first, hash bit-images with SHA-256, and work ONLY on verified copies.

### Tier 3 — Confusing `RPO` (Data Loss Tolerance) With `RTO` (Downtime Tolerance)

```text
Buying a Cold Site (weeks to provision) for an ICU/payment gateway with `RTO=10 min`
```

> **Root Cause & Fix:** Only a synchronized Hot Site meets sub-15-min RTO and sub-5-min RPO targets cleanly.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-14/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 14`.

- **Question 1 Drill:** List the **6 PICERL** Incident Response phases in order (`___________ - ______________ - ___________ - ___________ - ________ - _______________`).
- **Question 2 Drill:** Order Forensic Volatility from most volatile to least: (`_____ / ___`, `____________`, `________ / ___`, `_______`).
- **Question 3 Drill:** Which OWASP defense stops SQL Injection permanently even against crafted quotes? (`______________________`)

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-14/`):

```bash
python3 14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/02-SIEM-SOAR-Logs-MITRE-ATTACK-and-Threat-Hunting/code/lesson_demo.py
bash 14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/03-Incident-Response-PICERL-Digital-Forensics-and-DRP/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-14/test_lab.py -v && bash 0-student_files/unit-14/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Multi-Signal SIEM & Z-Score Correlator:** Correlate failed-then-success logins, impossible travel windows, and statistical egress spikes.
- **`case2` — OWASP XSS Escaper & Realpath Traversal Jail:** Neutralize script injection via HTML entity escaping and defeat `../` / sibling directory escapes.
- **`case3` — Forensic SHA-256 Chain-of-Custody Sealer:** Automate portable cryptographic evidence sealing in immutable custody manifests.
- **`case4` — Cloud S3 & RPO/RTO DRP Classifier:** Flag public/unencrypted S3 buckets and assign compliant Hot/Warm/Cold continuity tiers.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-04/ch-14-unit-14.md).
