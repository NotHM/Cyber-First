# Unit 14 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics.

---

**1.** `[L1 · CompTIA-Sec+]` Which mechanism neutralizes SQL Injection reliably across nearly every database language?

- **A.** Hiding table names
- **B.** Stripping spaces manually
- **C.** Parameterized Queries (Prepared Statements)
- **D.** Client-side JavaScript check only

**2.** `[L1 · CompTIA-Sec+]` What does `RPO (Recovery Point Objective)` measure in Disaster Recovery Planning?

- **A.** Fastest CPU frequency
- **B.** Maximum acceptable data loss measured in time back to last clean backup
- **C.** Maximum VLAN count
- **D.** Maximum budget allowed

**3.** `[L1 · CompTIA-Sec+]` What are the 6 PICERL Incident Response phases in exact sequence?

- **A.** Prepare, Identify, Contain, Eradicate, Recover, Lessons Learned
- **B.** Block, Ignore, Reinstall, Wipe, Hide, Audit
- **C.** Contain, Prepare, Erase, Identify, Recover, Exit
- **D.** Patch, Scan, Delete, Reboot, Report, Sleep

**4.** `[L1 · CompTIA-Sec+]` Under RFC 3227 Forensic Order of Volatility, which artifact MUST responders capture FIRST from a live breached server?

- **A.** Printed syslog binders
- **B.** Archival LTO tape backup
- **C.** Physical Disk / SSD
- **D.** Live volatile RAM / CPU state

**5.** `[L1 · CompTIA-Sec+]` Which security platform aggregates logs centrally and correlates suspicious alerts across endpoints and firewalls?

- **A.** DHCP
- **B.** SIEM
- **C.** NAT
- **D.** VLAN

**6.** `[L2 · CompTIA-Sec+]` Under Cloud Shared Responsibility (`IaaS/SaaS`), who secures customer IAM, MFA & S3 ACLs?

- **A.** Cloud Vendor Support
- **B.** Browser Vendor
- **C.** The Customer Organization
- **D.** Local ISP Router

**7.** `[L1 · Roadmap-Cyber]` Which Windows Security Event ID logs a **failed** account logon attempt?

- **A.** 4625
- **B.** 8080
- **C.** 4688
- **D.** 4624

**8.** `[L2 · CompTIA-Sec+]` How does `SOAR` extend a traditional `SIEM`?

- **A.** Stores hardware disks
- **B.** Automates repeatable response playbooks (isolate host, block IP, ticket)
- **C.** Slows alert volume manually
- **D.** Replaces TCP/IP

**9.** `[L1 · CompTIA-Sec+]` Which DRP recovery site contains powered racks, synchronized live databases, and restores service in minutes?

- **A.** Warm Site
- **B.** Hot Site
- **C.** Cold Site
- **D.** Mobile Trailer

**10.** `[L2 · CompTIA-Sec+]` What is the difference between `SAST` and `DAST` in a secure CI/CD pipeline?

- **A.** DAST edits Python syntax
- **B.** SAST inspects static source code; DAST probes live running apps
- **C.** Identical tools
- **D.** Both scan printed PDFs

**11.** `[L1 · CompTIA-Sec+]` Which control focuses on stopping sensitive credit-card or source-code files from exiting via email or USB?

- **A.** DLP (Data Loss Prevention)
- **B.** DNSSEC
- **C.** HSRP
- **D.** PortFast

**12.** `[L2 · CompTIA-Sec+]` What does computing a `SHA-256` hash immediately upon forensic evidence collection preserve?

- **A.** Decrypts malware
- **B.** Compresses gigabytes
- **C.** Erases RAM
- **D.** Proves integrity and Chain of Custody (detects any later bit alteration)

**13.** `[L1 · Roadmap-Cyber]` Which HTTP/AppSec flaw lets attackers trick a cloud backend API into querying internal `169.254.169.254` IAM metadata?

- **A.** CSRF
- **B.** SSRF (Server-Side Request Forgery)
- **C.** DNSSEC
- **D.** ARP Spoof

**14.** `[L2 · CompTIA-Sec+]` Why put an isolated **Honeypot** inside a closely monitored DMZ segment?

- **A.** Accelerates Wi-Fi throughput
- **B.** Fixes S3 buckets
- **C.** Replaces firewalls
- **D.** Attracts unauthorized probes cleanly collecting TTPs off production

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CompTIA-Sec+` | Sec+ U6 | Keeps user inputs strictly treated as data values, never SQL grammar. |
| **Q2** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U10 | Example: 5-minute RPO demands near-continuous DB replication. |
| **Q3** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U9 | Preparation precedes everything; Lessons Learned locks in improvements. |
| **Q4** | **D** | L1 | `Cert: CompTIA-Sec+` | Sec+ U9 | RAM holds encryption keys, unlinked malware, and active network sockets lost on power-off. |
| **Q5** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U8 | Security Information and Event Management correlates cross-stack telemetry. |
| **Q6** | **C** | L2 | `Cert: CompTIA-Sec+` | Sec+ U7 | Cloud providers guard hardware; customers guard configuration and data. |
| **Q7** | **A** | L1 | `Cert: Roadmap-Cyber` | Telemetry | 4624=Success, 4625=Failure, 4688=New Process. |
| **Q8** | **B** | L2 | `Cert: CompTIA-Sec+` | Sec+ U8 | Orchestration & Automated Response accelerates SOC containment speed. |
| **Q9** | **B** | L1 | `Cert: CompTIA-Sec+` | Sec+ U10 | Hot Site provides near-zero RTO/RPO failover at highest cost. |
| **Q10** | **B** | L2 | `Cert: CompTIA-Sec+` | Sec+ U6 | Combine SAST in PR checks with DAST against staging containers. |
| **Q11** | **A** | L1 | `Cert: CompTIA-Sec+` | Sec+ U5 | Inspects content/labels across egress endpoints and gateways. |
| **Q12** | **D** | L2 | `Cert: CompTIA-Sec+` | Sec+ U9 | Tamper-evident hash proves courtroom copy matches original acquisition. |
| **Q13** | **B** | L1 | `Cert: Roadmap-Cyber` | AppSec | SSRF abuses server-initiated URL fetches to pivot internally. |
| **Q14** | **D** | L2 | `Cert: CompTIA-Sec+` | Sec+ U5 | Legitimate users never touch honeypots, creating zero-false-positive tripwires. |
