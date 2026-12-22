# Chapter 15: Ethical Hacking, Penetration Testing, CVSS & Exploitation Countermeasures

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** EC-Council EHE (112-52 U1–U12) + NICE KSAs + CompTIA Sec+ · RoE, CVSS, Recon & GTFOBins/LOLBAS Defense

## Opening Case & Architecture

A contractor begins port-scanning a hospital subnet without signed Rules of Engagement (`RoE`), crashes an unpatched legacy MRI telemetry controller, and overlooks a production Linux server exposing SUID root privileges on `/usr/bin/find` and `/usr/bin/vim` alongside CVSS `9.8` unpatched edge services! Today you master legal RoE authorization gates, CVSS vulnerability triage, passive vs active recon defense, sniffing/credential countermeasures, and GTFOBins/LOLBAS/IoT hardening.

:::meme
**Drake / Brain Meme — Ethical Hacking Discipline**  
- *Broken Approach:* Scanning arbitrary internet targets without written Rules of Engagement.  
- *Engineering Standard:* Enforcing signed RoE CIDR scope gates, non-destructive verification, CVSS risk triage, SUID/GTFOBins cleanup, and actionable remediation reports!
:::

## Lessons Overview

- **15.1 — Ethical Hacking Ethics, Rules of Engagement, Kill Chain & CVSS Vulnerability Triage:** Enforce legal authorization scope gates, distinguish vulnerability scans vs pentests, and triage CVSS scores with SLA timelines.
- **15.2 — Footprinting/Recon, Sniffing Defenses, Credential Audits & LOLBAS/GTFOBins Hardening:** Minimize passive OSINT leaks, detect port scans, harden against credential dumping, and eliminate risky SUID/LOLBAS escalation paths.
- **15.3 — Web/API, Wireless, Mobile/IoT/OT Purdue Segmentation & Executive Pentest Reporting:** Assess IoT/OT/ICS operational constraints safely without downtime and deliver clear prioritized remediation reports.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. List the **4 Authorization Requirements** before ANY active security scan begins (`________ ___`, `_________ _____`, `______ / _____-____`, `_________ _______`).
2. Which three pentest knowledge scopes define target visibility? (`_____ Box`, `____ Box`, `_____ Box`).
3. What minimum **CVSS v3/v4** numeric base score threshold marks **Critical** severity (`___ – 10.0`) vs **High** (`7.0 – 8.9`)?
4. **Trace/Refactor:** Given SUID root binaries `/bin/passwd`, `/usr/bin/vim`, and `/usr/bin/find`, explain conceptually WHY `/bin/passwd` requires SUID safely while `/usr/bin/vim` & `find` create privilege-escalation risk.
5. **Proof/Rationale:** Explain the security difference between **LOLBAS / GTFOBins** living-off-the-land abuse versus traditional dropped malware binaries—and prove why EDR behavioral + SUID audits beat filename blacklists.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Scanning Out-of-Scope IP Without Checking `RoE` CIDR Allowlist:** `Scanning `198.51.100.5` when signed RoE only authorizes `10.90.0.0/24`` — Unauthorized scanning violates law and RoE contracts! Always gate automation strictly inside signed RoE CIDR allowlists.
2. **Tier 2 — Fixing Only Low/Cosmetic CVSS 3.1 Findings While Leaving CVSS 9.8 Edge RCE Unpatched:** `Sorting remediation backlog alphabetically instead of CVSS severity + Active Exploit exposure` — Leaves critical internet-exposed vulnerabilities open while wasting ops hours on low risks.
3. **Tier 3 — Overlooking Risky SUID (`4755`) Bits on General Interpreters/Editors (`find`, `vim`, `python3`):** `chmod +s /usr/bin/find  # left behind by legacy script troubleshooting` — Any SUID root binary capable of spawning child commands allows local users to escalate privileges; remove SUID bits cleanly with `chmod u-s`.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Rules of Engagement (RoE)` | Written legal contract defining exact authorized IPs/CIDRs, testing windows, forbidden targets, emergency contacts, and reporting rules. | `EC-Council-EHE` |
| `Scope & Target Authorization Gate` | Ethical security engineers NEVER probe or scan ANY IP unless `signed_roe` exists AND target lies strictly inside authorized CIDRs. | `EC-Council-EHE` |
| `White vs Gray vs Black Box Testing` | `White` (full architecture/source), `Gray` (partial auth/docs, real-world efficiency), `Black` (zero prior knowledge, mimics outsider). | `EC-Council-EHE` |
| `Vulnerability Assessment vs Penetration Test` | Vulnerability Assessment identifies and ranks potential flaws broadly; Penetration Test safely validates real exploitability & business impact. | `EC-Council-EHE` |
| `Coordinated Vulnerability Disclosure (CVD)` | Responsible bug-bounty practice reporting flaws privately with agreed remediation window prior to public disclosure. | `CompTIA-Sec+` |
| `CVSS v3/v4 Severity Ranges` | `Critical` (9.0–10.0), `High` (7.0–8.9), `Medium` (4.0–6.9), `Low` (0.1–3.9), `None` (0.0). | `CompTIA-Sec+` |
| `Credentialed vs Uncredentialed Scans` | Uncredentialed probes network services remotely only; Credentialed logs in locally to inspect missing OS/package patches accurately. | `CompTIA-Sec+` |
| `False Positive vs False Negative` | `False Positive` warns of a flaw that isn't actually vulnerable; `False Negative` (deadlier!) silently misses a real critical flaw. | `CompTIA-Sec+` |
| `Passive OSINT vs Active Reconnaissance` | Passive queries public records (WHOIS, DNS, cert logs) touching zero target ports; Active sends direct probes (`ICMP/TCP/banner`) hitting target logs. | `EC-Council-EHE` |
| `Banner Grabbing Hardening` | Scrubbing verbose `Server: Apache/2.4.49 Ubuntu` headers forces extra guessing work instead of handing attackers instant CVE targets. | `EC-Council-EHE` |
| `TCP Half-Open (`SYN`) vs Full Connect` | Full Connect completes 3-way handshake cleanly logged by apps; SYN stops after SYN-ACK (`RST`), still detected by stateful firewalls/IDS. | `EC-Council-EHE` |
| `Sniffing Countermeasures (ARP/DHCP/TLS)` | Combine Dynamic ARP Inspection, DHCP Snooping, switched microsegmentation, and ubiquitous TLS 1.3 to defeat passive/MITM wire sniffing. | `EC-Council-EHE` |
| `Credential Harvesting Defense (LSASS/SAM)` | Enforce Credential Guard/LSA Protection, block remote SMB admin sharing, disable NTLMv1/LM, and enforce FIDO2 MFA. | `Roadmap-Cyber` |
| `Living off the Land (`LOLBAS` / `GTFOBins`)` | Abusing legitimate pre-installed OS binaries (`PowerShell`, `certutil`, `find`, `vim`, `python3`) already trusted on hosts to evade file-hash AV. | `Roadmap-Cyber` |
| `SUID Risk Triage (`chmod u-s`)` | Necessary on tightly scoped minimal utilities (`/bin/passwd`), but catastrophic if set on general tools (`find`, `vim`, `python3`, `less`). | `RHCSA` |
| `Red Team vs Blue Team vs Purple Team` | `Red` emulates adversary objectives stealthily; `Blue` defends & hunts telemetry; `Purple` collaborates continuously to close detection gaps. | `CompTIA-Sec+` |
| `API Security (`BOLA / Broken Auth`)` | Verify object ownership, strict rate limits, schema validation, and short-lived scoped tokens on every REST/GraphQL endpoint. | `Roadmap-Cyber` |
| `Mobile App Tamper & Secret Risks` | Never hardcode API secrets or private keys inside APK/IPA client bundles—mobile binaries are easily decompiled cleanly by analysts. | `EC-Council-EHE` |
| `IoT Security Risks & Mitigations` | Default passwords, unsigned firmware, and insecure telnet interfaces demand isolated IoT VLANs, firmware signing, and ACL blocks. | `EC-Council-EHE` |
| `OT / ICS / SCADA Purdue Segmentation` | Legacy industrial controllers cannot handle aggressive port scans or abrupt reboots—prioritize Availability, DMZ conduits, and passive sensors. | `CompTIA-Sec+` |
| `Active Exploit Intelligence (`KEV` / `EPSS`)` | Pairing CVSS severity with Known Exploited Vulnerabilities (CISA KEV) prioritizes flaws actively weaponized in the wild immediately. | `CompTIA-Sec+` |
| `Pentest Report Executive vs Technical Split` | Executives need business risk impact & SLA roadmap; Engineers need reproducible impact context, affected assets, and verified config fixes. | `EC-Council-EHE` |
| `Remediation Verification (`Re-testing`)` | Vulnerability tracking is incomplete until blue-team patches land AND a confirmatory verification scan proves the flaw closed cleanly. | `CompTIA-Sec+` |
| `Rules of Engagement Emergency Stop (`Kill Switch`)` | Every test defines an immediate out-of-band phone/ticket escalation path to pause tests if unexpected instability appears. | `EC-Council-EHE` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 15 Chapter](../../../15-Ethical-Hacking-Pentesting-and-Vuln-Management/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-15/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 15 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`List the **4 Authorization Requirements** before ANY active security scan begins (`________ ___`, `_________ _____`, `______ / _____-____`, `_________ _______`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Scanning Out-of-Scope IP Without Checking `RoE` CIDR Allowlist` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `A` (L1, `EC-Council-EHE`) — Defines legal scope, windows, and boundaries.
- **Q2:** `D` (L1, `CompTIA-Sec+`) — 7.0–8.9=High; >=9.0=Critical.
- **Q3:** `C` (L1, `EC-Council-EHE`) — Black Box starts purely from external visibility.
- **Q4:** `C` (L1, `EC-Council-EHE`) — Public DNS and registrar records expose footprint metadata passively.
- **Q5:** `C` (L1, `RHCSA`) — Misplaced SUID on editors/interpreters grants root escalation.
- Full 50-question key: `15-Ethical-Hacking-Pentesting-and-Vuln-Management/quizzes/unit-test-50-answer-key.md`.
:::
