# Unit 12 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CCNA, CompTIA-Sec+, Roadmap-Cyber`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CCNA` | ENSA U4 | First-match execution makes ordering critical. |
| **Q2** | **D** | L1 | `Cert: CCNA` | ENSA U5 | Extended adds protocol, destination IP, and ports. |
| **Q3** | **C** | L1 | `Cert: CCNA` | ENSA U5 | Drops forbidden packets closest to entry. |
| **Q4** | **C** | L1 | `Cert: CCNA` | ENSA U6 | Translates private IPs + ports onto shared public IPs. |
| **Q5** | **B** | L1 | `Cert: CompTIA-Sec+` | ENSA U8 | Encapsulating Security Payload handles confidentiality + integrity. |
| **Q6** | **B** | L1 | `Cert: CCNA` | ENSA U8 | IKE negotiates SAs on UDP 500 (NAT-T shifts to UDP 4500). |
| **Q7** | **B** | L1 | `Cert: CompTIA-Sec+` | ENSA U10 | Always disable v1/v2c and enforce SNMPv3. |
| **Q8** | **C** | L1 | `Cert: CCNA` | ENSA U10 | 0=Emergency ... 7=Debug. |
| **Q9** | **C** | L1 | `Cert: CCNA` | ENSA U9 | DSCP EF 46 triggers strict Low-Latency Queueing. |
| **Q10** | **C** | L1 | `Cert: CCNA` | ENSA U14 | Centralized programmatic Control Plane governs distributed forwarding Data Planes. |
| **Q11** | **C** | L2 | `Cert: CCNA` | ENSA U4 | Shadowed denies expose holes silently. |
| **Q12** | **B** | L2 | `Cert: CompTIA-Sec+` | ENSA U3 | Stateful firewalls eliminate brittle manual return-port openings. |
| **Q13** | **D** | L2 | `Cert: CompTIA-Sec+` | ENSA U3 | DMZ creates a controlled buffer perimeter. |
| **Q14** | **C** | L2 | `Cert: CCNA` | ENSA U6 | Tracking all 4 tables is core NAT troubleshooting. |
| **Q15** | **A** | L2 | `Cert: CCNA` | ENSA U6 | Port multiplexing rescues scarce IPv4 space. |
| **Q16** | **C** | L2 | `Cert: CCNA` | ENSA U8 | Choose topology matching fixed offices vs mobile laptops. |
| **Q17** | **C** | L2 | `Cert: CCNA` | ENSA U9 | Police ingress excess; shape egress toward slower ISP CIR. |
| **Q18** | **B** | L2 | `Cert: CompTIA-Sec+` | ENSA U10 | Forensic causality depends on unified UTC clocks. |
| **Q19** | **D** | L2 | `Cert: CCNA` | ENSA U12 | Modern virtualized workloads require huge east-west bandwidth. |
| **Q20** | **C** | L2 | `Cert: CCNA` | ENSA U14 | Intent-based automation scales security cleanly. |
| **Q21** | **D** | L3 | `Cert: CCNA` | ENSA U5 | `host` matches exact `/32`; `eq 443` filters TCP HTTPS. |
| **Q22** | **C** | L3 | `Cert: CCNA` | ENSA U6 | `overload` enables port multiplexing over `Gi0/1`. |
| **Q23** | **A** | L3 | `Cert: CCNA` | Domain: Lab | Mismatched protocol/port hits implicit DENY (-1). |
| **Q24** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Rule 1 repeats identical match tuple after Rule 0 -> shadowed! |
| **Q25** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Maintains stateful session mapping idempotently. |
| **Q26** | **A** | L3 | `Cert: CompTIA-Sec+` | ENSA U10 | `v3 priv` implements full `authPriv` protection. |
| **Q27** | **C** | L3 | `Cert: CCNA` | ENSA U10 | Always include `service timestamps log datetime msec` alongside `logging host`. |
| **Q28** | **C** | L3 | `Cert: Shell-Bash` | Domain: Lab | Automates SNMPv3 `authPriv` baseline enforcement. |
| **Q29** | **B** | L3 | `Cert: CCNA` | ENSA U14 | 2xx indicates REST success; 4xx client error; 5xx server failure. |
| **Q30** | **A** | L3 | `Cert: CCNA` | ENSA U6 | Verifies live private <-> public port mappings. |
| **Q31** | **A** | L4 | `Cert: CCNA` | ENSA U4 | Implicit deny blocks EVERY protocol not explicitly allowed—especially DNS and ICMP/DHCP! |
| **Q32** | **D** | L4 | `Cert: CCNA` | ENSA U6 | Inspect `inside`/`outside` tags and NAT ACL match counters. |
| **Q33** | **D** | L4 | `Cert: CompTIA-Sec+` | Defense in Depth | Never expose administrative planes globally. |
| **Q34** | **C** | L4 | `Cert: CCNA` | ENSA U8 | IPsec Phase 2 crypto ACLs on both peers must mirror identically. |
| **Q35** | **A** | L4 | `Cert: Roadmap-Cyber` | SecOps | Balanced telemetry + targeted PCAP triggers defeat storage exhaustion. |
| **Q36** | **A** | L4 | `Cert: CCNA` | ENSA U14 | Understand REST `PUT` (full replace) vs `PATCH` (partial edit) semantics. |
| **Q37** | **D** | L4 | `Cert: CompTIA-Sec+` | Hardening | Legacy SNMPv2c `RW` gives full admin config control cleanly. |
| **Q38** | **D** | L4 | `Cert: CCNA` | Diagnostics | Never run unfiltered `debug` on busy routers—filter with ACLs and set logging buffered. |
| **Q39** | **D** | L4 | `Cert: CompTIA-Sec+` | ENSA U4 | Anti-spoofing ingress filtering prevents reflection and trust-bypass tricks. |
| **Q40** | **A** | L4 | `Cert: CCNA` | ENSA U6 | Separate static DMZ IPs cleanly from PAT outbound client pools. |
| **Q41** | **A** | L5 | `Cert: CCNA` | Architecture | Unified perimeter defense uniting segmentation, crypto tunnels, and secure telemetry. |
| **Q42** | **A** | L5 | `Cert: CCNA` | Automation | Machine verification catches logical dead code before exposure occurs. |
| **Q43** | **A** | L5 | `Cert: CCNA` | ENSA U14 | Model-driven APIs give deterministic errors and clean CI/CD validation. |
| **Q44** | **D** | L5 | `Cert: CCNA` | ENSA U8 | Encrypt-and-overlay enables commodity circuits to carry enterprise traffic safely. |
| **Q45** | **B** | L5 | `Cert: CompTIA-Sec+` | Compensating Control | Compensating isolation manages unavoidable legacy constraints safely. |
| **Q46** | **C** | L5 | `Cert: CompTIA-Sec+` | Domain: Lab | Rule-level observability is essential for hit-count and shadow auditing. |
| **Q47** | **D** | L5 | `Cert: CompTIA-Sec+` | Architecture | Hierarchical NTP minimizes external attack surface on infrastructure gear. |
| **Q48** | **B** | L5 | `Cert: CCNA` | Resilience | Availability engineering aligns security filtering with queue protection. |
| **Q49** | **B** | L5 | `Cert: Roadmap-Cyber` | NetDevOps | Brings software safety engineering rigorously to enterprise networking. |
| **Q50** | **A** | L5 | `Cert: CCNA` | Volume 3 Synthesis | Every CCNA SRWE/ENSA pillar interlocks into resilient, auditable infrastructure. |
