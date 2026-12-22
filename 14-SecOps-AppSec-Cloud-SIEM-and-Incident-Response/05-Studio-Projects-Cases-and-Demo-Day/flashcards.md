# Lesson 14.5 Flashcards — Applied Cases (case1–case4) & SIEM/OWASP/DFIR Suite Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Legal Hold vs Data Retention | Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence. | L1 Remember | `CompTIA-Sec+` | Forensics |
| RPO vs RTO Definitions | `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime. | L1 Remember | `CompTIA-Sec+` | DRP |
| Hot vs Warm vs Cold DRP Site | `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO). | L2 Understand | `CompTIA-Sec+` | DRP |
| MTTR vs MTBF Reliability Metrics | `MTBF` = Mean Time Between Failures (uptime); `MTTR` = Mean Time To Repair (restoration speed). | L1 Remember | `CompTIA-Sec+` | Continuity |
| Defense in Depth Layers | Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. | L2 Understand | `CompTIA-Sec+` | Architecture |
| Antivirus (Signature) vs EDR/XDR (Behavioral) | Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. | L2 Understand | `CompTIA-Sec+` | SecOps |
| DLP (Data Loss Prevention) | Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. | L1 Remember | `CompTIA-Sec+` | Controls |
| WAF vs Network Firewall (NGFW) | NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. | L2 Understand | `CompTIA-Sec+` | Controls |
