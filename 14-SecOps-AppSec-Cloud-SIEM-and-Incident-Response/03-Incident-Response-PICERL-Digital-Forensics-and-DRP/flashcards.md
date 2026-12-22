# Lesson 14.3 Flashcards — PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| S3 Bucket Hardening Baseline | Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access. | L3 Apply | `CompTIA-Sec+` | Cloud |
| SIEM vs SOAR | SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host). | L2 Understand | `CompTIA-Sec+` | SecOps |
| Windows Event IDs (`4624/4625/4688`) | `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| Statistical Z-Score Anomaly (`Z = (x-mu)/sigma`) | Measures how many standard deviations an egress byte count sits above normal baseline (`Z >= 2.5–3.0` flags outlier). | L3 Apply | `Roadmap-Cyber` | Threat Hunting |
| MITRE ATT&CK Tactics Focus | Categorizes adversary post-access behaviors cleanly across high-level Tactics (Initial Access, Execution, Persistence, Exfiltration). | L2 Understand | `CompTIA-Sec+` | Frameworks |
| Cyber Kill Chain vs Diamond Model | Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| PICERL Incident Response Phases | Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned. | L1 Remember | `CompTIA-Sec+` | IR |
| Containment: Short-Term vs Long-Term | Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild. | L2 Understand | `CompTIA-Sec+` | IR |
