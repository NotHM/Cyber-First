# Lesson 14.4 Flashcards — Unit 14 Review, Vocabulary Terms, Bug Hunt & Security+ Ch5–10 Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Cyber Kill Chain vs Diamond Model | Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| PICERL Incident Response Phases | Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned. | L1 Remember | `CompTIA-Sec+` | IR |
| Containment: Short-Term vs Long-Term | Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild. | L2 Understand | `CompTIA-Sec+` | IR |
| Forensic Order of Volatility (RFC 3227) | Capture fastest-vanishing data first: CPU registers/cache -> RAM memory -> Swap/network state -> Disk drives -> Backups. | L2 Understand | `CompTIA-Sec+` | Forensics |
| Chain of Custody & Write Blockers | Documents every handler + timestamp alongside hardware write-blocker imaging and SHA-256 verification hash. | L3 Apply | `CompTIA-Sec+` | Forensics |
| Legal Hold vs Data Retention | Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence. | L1 Remember | `CompTIA-Sec+` | Forensics |
| RPO vs RTO Definitions | `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime. | L1 Remember | `CompTIA-Sec+` | DRP |
| Hot vs Warm vs Cold DRP Site | `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO). | L2 Understand | `CompTIA-Sec+` | DRP |
