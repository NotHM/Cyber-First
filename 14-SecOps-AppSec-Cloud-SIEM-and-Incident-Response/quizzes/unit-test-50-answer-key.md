# Unit 14 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CompTIA-Sec+, Roadmap-Cyber, RHCSA`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U5 | Overlapping controls prevent single-point failure breaches. |
| **Q2** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U5 | EDR gives deep behavioral visibility and host isolation. |
| **Q3** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U6 | Escaping HTML and setting CSP stop XSS. |
| **Q4** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U9 | Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned. |
| **Q5** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U10 | Recovery Time Objective sets restoration deadline. |
| **Q6** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U8 | Standardizes threat detection coverage and SOC language. |
| **Q7** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U6 | Inspects source code prior to execution. |
| **Q8** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U7 | SaaS places infrastructure patching on the provider while customer manages accounts/data. |
| **Q9** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U9 | Blocks write commands at the SATA/NVMe/USB bus level. |
| **Q10** | **C** | L1 | `Cert: Roadmap-Cyber` | Domain: Lab | Guards both browser rendering and filesystem boundaries. |
| **Q11** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U5 | Inline IPS cuts damage instantly when tuned against false positives. |
| **Q12** | **B** | L2 | `Cert: Roadmap-Cyber` | AppSec | Hardens web sessions even if third-party scripts misbehave. |
| **Q13** | **C** | L2 | `Cert: RHCSA` | Sec+ U7 | Enforce non-root UID, read-only rootfs, dropped Linux capabilities, and SELinux. |
| **Q14** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U6 | Buys engineering teams safe time to remediate source flaws properly. |
| **Q15** | **B** | L2 | `Cert: CompTIA-Sec+` | Sec+ U9 | Follow RFC 3227 Order of Volatility rigorously. |
| **Q16** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U10 | Untested online backups are routinely encrypted during ransomware attacks. |
| **Q17** | **A** | L2 | `Cert: CompTIA-Sec+` | Sec+ U10 | Scale DR drills progressively from checklists to controlled live cutovers. |
| **Q18** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U8 | Uniform UTC + NTP clocks preserve exact sequence causality. |
| **Q19** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U6 | Production secrets belong strictly out of staging environments. |
| **Q20** | **A** | L2 | `Cert: Roadmap-Cyber` | Cloud Security | Shared responsibility moves up the stack, never disappears. |
| **Q21** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Detects brute-force/stuffing followed by successful breach cleanly. |
| **Q22** | **C** | L3 | `Cert: Roadmap-Cyber` | Domain: Lab | Encodes HTML metacharacters cleanly preventing browser DOM script execution. |
| **Q23** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | 2880 minutes (> 240 min Warm cap) classifies cleanly to Cold Site. |
| **Q24** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Pre-staged servers with periodic backup restoration match Warm Site SLAs. |
| **Q25** | **B** | L3 | `Cert: Roadmap-Cyber` | SecOps | Audit-log clearing (1102) is an immediate high-priority tampering alert! |
| **Q26** | **B** | L3 | `Cert: Shell-Bash` | Domain: Lab | Compatible with standard automated `sha256sum -c` integrity checks. |
| **Q27** | **A** | L3 | `Cert: Roadmap-Cyber` | AppSec | Verifies request intentionally originated from your application UI. |
| **Q28** | **D** | L3 | `Cert: Shell-Bash` | Threat Hunting | Classic fast triage pipeline cleanly isolates top offending IPs. |
| **Q29** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Enforces private-by-default and encryption-at-rest hygiene. |
| **Q30** | **D** | L3 | `Cert: CompTIA-Sec+` | Frameworks | ATT&CK Tactics distinguish staging/collection from initial entry. |
| **Q31** | **C** | L4 | `Cert: Roadmap-Cyber` | AppSec | Canonicalize resolved path via `os.path.realpath` before asserting directory prefix. |
| **Q32** | **B** | L4 | `Cert: CompTIA-Sec+` | Sec+ U8 | High-signal correlation replaces noisy atomic log firing. |
| **Q33** | **D** | L4 | `Cert: CompTIA-Sec+` | SecOps | Context-aware tuning separates real compromise from dual-home/VPN shifts. |
| **Q34** | **B** | L4 | `Cert: CompTIA-Sec+` | Sec+ U9 | Skipping Isolation, Acquisition, and Full Eradication guarantees re-compromise. |
| **Q35** | **D** | L4 | `Cert: CompTIA-Sec+` | Sec+ U7 | Encrypt IaC state backends (`KMS`) with strict IAM least privilege. |
| **Q36** | **A** | L4 | `Cert: Roadmap-Cyber` | AppSec | Always enforce object-level ownership checks server-side on every resource ID! |
| **Q37** | **C** | L4 | `Cert: CompTIA-Sec+` | Sec+ U6 | Minimizes reconnaissance leakage cleanly. |
| **Q38** | **B** | L4 | `Cert: CompTIA-Sec+` | Sec+ U10 | Low RTO without continuous async replication leaves a huge RPO data-loss gap. |
| **Q39** | **C** | L4 | `Cert: Roadmap-Cyber` | Threat Hunting | Correlate process-execution trees (`4688`/auditd) alongside auth telemetry. |
| **Q40** | **C** | L4 | `Cert: CompTIA-Sec+` | Forensics | Cross-account immutable log sinks preserve forensic integrity after total host compromise. |
| **Q41** | **A** | L5 | `Cert: CompTIA-Sec+` | Architecture | Tightly coupled prevention, detection, response, and clean recovery pipeline. |
| **Q42** | **B** | L5 | `Cert: Roadmap-Cyber` | SecOps Engineering | Unit-tested SIEM rules match software reliability standards. |
| **Q43** | **A** | L5 | `Cert: CompTIA-Sec+` | Sec+ U8 | Risk-tiered automation maximizes speed without self-inflicted DoS. |
| **Q44** | **A** | L5 | `Cert: CompTIA-Sec+` | Sec+ U10 | Align technical DRP spend directly to quantified BIA impact. |
| **Q45** | **C** | L5 | `Cert: CompTIA-Sec+` | Sec+ U5 | Allowlisting excels on stable dedicated workloads cleanly. |
| **Q46** | **B** | L5 | `Cert: Roadmap-Cyber` | AppSec | Multi-layered web defenses prevent single-bug catastrophic account takeover. |
| **Q47** | **D** | L5 | `Cert: CompTIA-Sec+` | Operations | Lean teams win through prevention, high-signal alerts, and managed telemetry. |
| **Q48** | **B** | L5 | `Cert: Roadmap-Cyber` | Domain: Lab | Regression testing boundary flaws catches real security bypasses. |
| **Q49** | **D** | L5 | `Cert: CompTIA-Sec+` | Governance | Retention schedules balance forensic readiness with privacy compliance. |
| **Q50** | **C** | L5 | `Cert: CompTIA-Sec+` | Synthesis | Integrated SecOps creates defensible resilience under adversarial testing. |
