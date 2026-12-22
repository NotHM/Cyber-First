# Chapter 14: Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** CompTIA Security+ (U5–U10) -> SY0-601/701 · OWASP, Cloud S3/IAM, SIEM/ATT&CK & PICERL DFIR/DRP

## Opening Case & Architecture

Within five minutes on a Sunday night, SIEM alerts correlate four failed SSH logins from `203.0.113.88` followed by a successful login as `ops`, an impossible-travel login from overseas 62 seconds later, and a 1.5 GB outbound transfer—while web logs show path-traversal `../../` attempts hitting an unencrypted public S3 staging bucket! Today you engineer OWASP defenses, Cloud S3/IAM controls, Z-score SIEM correlators, MITRE ATT&CK threat hunting, and PICERL Digital Forensics.

:::meme
**This Is Fine Dog Meme — Unmonitored Security Alerts**  
- *Broken Approach:* Forwarding 10 million daily logs into `/dev/null` with `chmod 777` forensic evidence and a Cold Site DRP for a 5-minute SLA.  
- *Engineering Standard:* Deploying correlated SIEM Z-score triggers, SOAR containment, SHA-256 chain of custody, OWASP escaping/jails, and Hot-Site DRP!
:::

## Lessons Overview

- **14.1 — Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC):** Apply OWASP parameterized queries, HTML escaping, path-traversal jails, EDR/DLP controls, and Cloud S3/IAM least privilege.
- **14.2 — SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting:** Detect credential compromise, impossible travel, and statistical egress Z-score anomalies across Windows/Linux logs.
- **14.3 — PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`):** Execute PICERL containment/eradication, preserve SHA-256 forensic chains, and size Hot/Warm/Cold DRP sites.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. List the **6 PICERL** Incident Response phases in order (`___________ - ______________ - ___________ - ___________ - ________ - _______________`).
2. Order Forensic Volatility from most volatile to least: (`_____ / ___`, `____________`, `________ / ___`, `_______`).
3. Which OWASP defense stops SQL Injection permanently even against crafted quotes? (`______________________`)
4. **Trace/Refactor:** Given `Z = (x - mean) / std_dev`, compute Z-score for `bytes_out = 220` when baseline `mean = 100` and `std_dev = 20` (`Z = ___`).
5. **Proof/Rationale:** Why does `os.path.realpath` canonicalization BEFORE checking `target.startswith(root + os.sep)` defeat `../uploads-evil/secret.txt` sibling-prefix bypasses?
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Prefix String Check Without Trailing `os.sep` (`../uploads-evil`):** `if resolved.startswith('/srv/uploads'): allow()` — `/srv/uploads-evil/x` starts with `'/srv/uploads'`! Always check `target == root or target.startswith(root + os.sep)` after `realpath`.
2. **Tier 2 — Contaminating Original Evidence Without Hashing First:** `Booting a compromised disk directly or running tools without SHA-256 chain-of-custody manifest` — Alters MAC timestamps and ruins legal admissibility! Acquire volatile RAM first, hash bit-images with SHA-256, and work ONLY on verified copies.
3. **Tier 3 — Confusing `RPO` (Data Loss Tolerance) With `RTO` (Downtime Tolerance):** `Buying a Cold Site (weeks to provision) for an ICU/payment gateway with `RTO=10 min`` — Only a synchronized Hot Site meets sub-15-min RTO and sub-5-min RPO targets cleanly.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Defense in Depth Layers` | Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. | `CompTIA-Sec+` |
| `Antivirus (Signature) vs EDR/XDR (Behavioral)` | Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. | `CompTIA-Sec+` |
| `DLP (Data Loss Prevention)` | Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. | `CompTIA-Sec+` |
| `WAF vs Network Firewall (NGFW)` | NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. | `CompTIA-Sec+` |
| `OWASP SQL Injection Primary Defense` | Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. | `CompTIA-Sec+` |
| `OWASP XSS (`Cross-Site Scripting`) Defense` | Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies. | `CompTIA-Sec+` |
| `Path Traversal Defense (`realpath` Jail)` | Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`. | `Roadmap-Cyber` |
| `CSRF & SSRF Contrast` | CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`). | `Roadmap-Cyber` |
| `SAST vs DAST Application Testing` | SAST scans source code white-box before build (`shift-left`); DAST probes live running web apps black-box in staging. | `CompTIA-Sec+` |
| `Cloud Shared Responsibility Model` | Provider secures physical cloud fabric (`Security OF Cloud`); customer configures IAM, OS patches, encryption, and S3 buckets (`Security IN Cloud`). | `CompTIA-Sec+` |
| `S3 Bucket Hardening Baseline` | Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access. | `CompTIA-Sec+` |
| `SIEM vs SOAR` | SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host). | `CompTIA-Sec+` |
| `Windows Event IDs (`4624/4625/4688`)` | `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement. | `Roadmap-Cyber` |
| `Statistical Z-Score Anomaly (`Z = (x-mu)/sigma`)` | Measures how many standard deviations an egress byte count sits above normal baseline (`Z >= 2.5–3.0` flags outlier). | `Roadmap-Cyber` |
| `MITRE ATT&CK Tactics Focus` | Categorizes adversary post-access behaviors cleanly across high-level Tactics (Initial Access, Execution, Persistence, Exfiltration). | `CompTIA-Sec+` |
| `Cyber Kill Chain vs Diamond Model` | Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim. | `CompTIA-Sec+` |
| `PICERL Incident Response Phases` | Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned. | `CompTIA-Sec+` |
| `Containment: Short-Term vs Long-Term` | Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild. | `CompTIA-Sec+` |
| `Forensic Order of Volatility (RFC 3227)` | Capture fastest-vanishing data first: CPU registers/cache -> RAM memory -> Swap/network state -> Disk drives -> Backups. | `CompTIA-Sec+` |
| `Chain of Custody & Write Blockers` | Documents every handler + timestamp alongside hardware write-blocker imaging and SHA-256 verification hash. | `CompTIA-Sec+` |
| `Legal Hold vs Data Retention` | Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence. | `CompTIA-Sec+` |
| `RPO vs RTO Definitions` | `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime. | `CompTIA-Sec+` |
| `Hot vs Warm vs Cold DRP Site` | `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO). | `CompTIA-Sec+` |
| `MTTR vs MTBF Reliability Metrics` | `MTBF` = Mean Time Between Failures (uptime); `MTTR` = Mean Time To Repair (restoration speed). | `CompTIA-Sec+` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 14 Chapter](../../../14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-14/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 14 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`List the **6 PICERL** Incident Response phases in order (`___________ - ______________ - ___________ - ___________ - ________ - _______________`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Prefix String Check Without Trailing `os.sep` (`../uploads-evil`)` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `B` (L1, `CompTIA-Sec+`) — Overlapping controls prevent single-point failure breaches.
- **Q2:** `D` (L1, `CompTIA-Sec+`) — EDR gives deep behavioral visibility and host isolation.
- **Q3:** `A` (L1, `CompTIA-Sec+`) — Escaping HTML and setting CSP stop XSS.
- **Q4:** `A` (L1, `CompTIA-Sec+`) — Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned.
- **Q5:** `D` (L1, `CompTIA-Sec+`) — Recovery Time Objective sets restoration deadline.
- Full 50-question key: `14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/quizzes/unit-test-50-answer-key.md`.
:::
