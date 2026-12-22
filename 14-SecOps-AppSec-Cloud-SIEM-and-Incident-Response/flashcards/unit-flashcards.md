# Unit 14 Master Flashcard Deck (24 Cards) — Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 14` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Defense in Depth Layers | Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. | L2 Understand | `CompTIA-Sec+` | Architecture |
| 2 | Antivirus (Signature) vs EDR/XDR (Behavioral) | Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. | L2 Understand | `CompTIA-Sec+` | SecOps |
| 3 | DLP (Data Loss Prevention) | Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. | L1 Remember | `CompTIA-Sec+` | Controls |
| 4 | WAF vs Network Firewall (NGFW) | NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. | L2 Understand | `CompTIA-Sec+` | Controls |
| 5 | OWASP SQL Injection Primary Defense | Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. | L3 Apply | `CompTIA-Sec+` | AppSec |
| 6 | OWASP XSS (`Cross-Site Scripting`) Defense | Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies. | L3 Apply | `CompTIA-Sec+` | AppSec |
| 7 | Path Traversal Defense (`realpath` Jail) | Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`. | L3 Apply | `Roadmap-Cyber` | AppSec |
| 8 | CSRF & SSRF Contrast | CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`). | L2 Understand | `Roadmap-Cyber` | AppSec |
| 9 | SAST vs DAST Application Testing | SAST scans source code white-box before build (`shift-left`); DAST probes live running web apps black-box in staging. | L2 Understand | `CompTIA-Sec+` | AppSec |
| 10 | Cloud Shared Responsibility Model | Provider secures physical cloud fabric (`Security OF Cloud`); customer configures IAM, OS patches, encryption, and S3 buckets (`Security IN Cloud`). | L2 Understand | `CompTIA-Sec+` | Cloud |
| 11 | S3 Bucket Hardening Baseline | Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access. | L3 Apply | `CompTIA-Sec+` | Cloud |
| 12 | SIEM vs SOAR | SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host). | L2 Understand | `CompTIA-Sec+` | SecOps |
| 13 | Windows Event IDs (`4624/4625/4688`) | `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| 14 | Statistical Z-Score Anomaly (`Z = (x-mu)/sigma`) | Measures how many standard deviations an egress byte count sits above normal baseline (`Z >= 2.5–3.0` flags outlier). | L3 Apply | `Roadmap-Cyber` | Threat Hunting |
| 15 | MITRE ATT&CK Tactics Focus | Categorizes adversary post-access behaviors cleanly across high-level Tactics (Initial Access, Execution, Persistence, Exfiltration). | L2 Understand | `CompTIA-Sec+` | Frameworks |
| 16 | Cyber Kill Chain vs Diamond Model | Kill Chain tracks sequential breach stages (Recon -> Actions); Diamond maps Adversary, Capability, Infrastructure, Victim. | L2 Understand | `CompTIA-Sec+` | Frameworks |
| 17 | PICERL Incident Response Phases | Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned. | L1 Remember | `CompTIA-Sec+` | IR |
| 18 | Containment: Short-Term vs Long-Term | Unplug cable / isolate EDR host immediately (short-term); block C2 + apply temporary firewall/ACL patch while preparing rebuild. | L2 Understand | `CompTIA-Sec+` | IR |
| 19 | Forensic Order of Volatility (RFC 3227) | Capture fastest-vanishing data first: CPU registers/cache -> RAM memory -> Swap/network state -> Disk drives -> Backups. | L2 Understand | `CompTIA-Sec+` | Forensics |
| 20 | Chain of Custody & Write Blockers | Documents every handler + timestamp alongside hardware write-blocker imaging and SHA-256 verification hash. | L3 Apply | `CompTIA-Sec+` | Forensics |
| 21 | Legal Hold vs Data Retention | Legal Hold suspends routine log/email deletion immediately upon litigation notice to preserve discoverable evidence. | L1 Remember | `CompTIA-Sec+` | Forensics |
| 22 | RPO vs RTO Definitions | `RPO` (Recovery Point Objective) = max acceptable data loss time (`backups every 5m`); `RTO` (Recovery Time) = max tolerable downtime. | L1 Remember | `CompTIA-Sec+` | DRP |
| 23 | Hot vs Warm vs Cold DRP Site | `Hot` (mirrored live, minutes RTO); `Warm` (hardware ready, hours RTO); `Cold` (empty room/power, days-weeks RTO). | L2 Understand | `CompTIA-Sec+` | DRP |
| 24 | MTTR vs MTBF Reliability Metrics | `MTBF` = Mean Time Between Failures (uptime); `MTTR` = Mean Time To Repair (restoration speed). | L1 Remember | `CompTIA-Sec+` | Continuity |
