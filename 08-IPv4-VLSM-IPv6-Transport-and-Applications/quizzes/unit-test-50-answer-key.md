# Unit 08 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `08-IPv4-VLSM-IPv6-Transport-and-Applications`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CCNA, CompTIA-ITF+, CompTIA-Sec+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | ITN U11 | IPv4 uses four 8-bit octets = 32 bits. |
| **Q2** | **D** | L1 | `Cert: CCNA` | ITN U11 | 24 network bits = 255.255.255.0. |
| **Q3** | **D** | L1 | `Cert: CCNA` | ITN U11 | 127.0.0.1 is standard IPv4 loopback. |
| **Q4** | **A** | L1 | `Cert: CCNA` | ITN U15 | SSH runs on TCP port 22. |
| **Q5** | **C** | L1 | `Cert: CCNA` | ITN U15 | HTTP runs on TCP 80. |
| **Q6** | **D** | L1 | `Cert: CCNA` | ITN U15 | Server 67, Client 68 over UDP. |
| **Q7** | **A** | L1 | `Cert: CCNA` | ITN U15 | Network Time Protocol uses UDP 123. |
| **Q8** | **D** | L1 | `Cert: CCNA` | ITN U14 | Synchronize & Acknowledge handshake. |
| **Q9** | **C** | L1 | `Cert: CompTIA-A+` | Ports | Microsoft RDP defaults to TCP/UDP 3389. |
| **Q10** | **B** | L1 | `Cert: CCNA` | ITN U13 | ICMP carries ping Echo Requests/Replies. |
| **Q11** | **B** | L2 | `Cert: CCNA` | ITN U11 | Multiple companies reuse identical RFC 1918 subnets internally. |
| **Q12** | **D** | L2 | `Cert: CCNA` | ITN U14 | Sliding window balances speed against buffer capacity. |
| **Q13** | **A** | L2 | `Cert: CCNA` | ITN U11 | APIPA is automatic link-local fallback. |
| **Q14** | **A** | L2 | `Cert: CCNA` | ITN U12 | Abundant global address space restores clean end-to-end addressing. |
| **Q15** | **B** | L2 | `Cert: CCNA` | ITN U12 | SLAAC leverages ICMPv6 Router Advertisements (RA). |
| **Q16** | **B** | L2 | `Cert: CCNA` | ITN U14 | Each socket tuple `(srcIP, srcPort, dstIP, dstPort)` stays unique. |
| **Q17** | **D** | L2 | `Cert: Roadmap-Cyber` | Storage | File-sharing vs dedicated block storage. |
| **Q18** | **B** | L2 | `Cert: CCNA` | ITN U15 | Hybrid transport fits both quick lookups and bulk transfers. |
| **Q19** | **D** | L2 | `Cert: CCNA` | ITN U10 | Gateways bridge local subnets to remote networks. |
| **Q20** | **C** | L2 | `Cert: CCNA` | ITN U8 | L2 headers are rewritten per hop; L3 headers cross end-to-end (absent NAT). |
| **Q21** | **C** | L3 | `Cert: CCNA` | ITN U11 | 3 host bits -> 256 - 32 = 224. |
| **Q22** | **C** | L3 | `Cert: CCNA` | ITN U11 | 128 - 2 = 126. |
| **Q23** | **C** | L3 | `Cert: CCNA` | ITN U11 | Block size 16: 64..79 contains .77. |
| **Q24** | **C** | L3 | `Cert: CCNA` | ITN U11 | 255-252 = 3 -> 0.0.3.255. |
| **Q25** | **D** | L3 | `Cert: CCNA` | ITN U11 | 55 + 2 = 57 -> smallest power of 2 >= 57 is 64 (`/26`). |
| **Q26** | **A** | L3 | `Cert: CCNA` | ITN U12 | Fills 3 missing zero hextets to reach 8 groups. |
| **Q27** | **C** | L3 | `Cert: CCNA` | ITN U11 | 172.16.0.0/12 spans 172.16.0.0–172.31.255.255. |
| **Q28** | **A** | L3 | `Cert: CCNA` | ITN U14 | 1024 <= 3306 <= 49151 -> REGISTERED. |
| **Q29** | **A** | L3 | `Cert: CCNA` | RFC 3021 | /31 point-to-point links allow 2 usable host IPs. |
| **Q30** | **A** | L3 | `Cert: Roadmap-Cyber` | Diagnostics | `ss -tulpn` replaces legacy `netstat` cleanly. |
| **Q31** | **C** | L4 | `Cert: CCNA` | ITN U10 | Default gateway MUST sit inside the host's own local subnet. |
| **Q32** | **B** | L4 | `Cert: CCNA` | ITN U11 | Overlapping subnets create ambiguous routing entries. |
| **Q33** | **C** | L4 | `Cert: CCNA` | ITN U13 | Either link failure past hop 4 or firewall rate-limiting ICMP replies. |
| **Q34** | **A** | L4 | `Cert: CCNA` | ITN U11 | Capacity check catches impossible supernet oversubscription. |
| **Q35** | **B** | L4 | `Cert: CompTIA-Sec+` | Protocol Risks | Close or restrict legacy cleartext/unauthenticated UDP services. |
| **Q36** | **D** | L4 | `Cert: CCNA` | Domain: Lab | Explicit network membership (`10/8`, `172.16/12`, `192.168/16`) distinguishes RFC 1918 cleanly. |
| **Q37** | **B** | L4 | `Cert: Roadmap-Cyber` | Packet Analysis | Silent SYN timeout implies firewall DROP or unreachable host; TCP RST means host reachable but port closed. |
| **Q38** | **A** | L4 | `Cert: CCNA` | ITN U8 | Routers are only needed for cross-subnet forwarding. |
| **Q39** | **C** | L4 | `Cert: CCNA` | ITN U11 | `/30` provides only 4-2 = 2 usable host addresses. |
| **Q40** | **C** | L4 | `Cert: CCNA` | ITN U11 | Classic Day-1 desktop connectivity symptom. |
| **Q41** | **B** | L5 | `Cert: CCNA` | ITN U11 | Packs 232 addresses cleanly with spare growth room. |
| **Q42** | **D** | L5 | `Cert: CompTIA-Sec+` | Transport Sec | Secures Data in Motion across untrusted links. |
| **Q43** | **B** | L5 | `Cert: CCNA` | Automation | Semantic network objects prevent subtle boundary errors. |
| **Q44** | **D** | L5 | `Cert: CCNA` | ITN U12 | Dual-stack maintains compatibility while ensuring IPv6 isn't an unmonitored blind spot. |
| **Q45** | **A** | L5 | `Cert: CCNA` | ITN U13 | Selectively filter dangerous redirects while keeping PMTUD/ND working. |
| **Q46** | **D** | L5 | `Cert: Roadmap-Cyber` | Storage Arch | Matches block IOPS vs shared file semantics cleanly. |
| **Q47** | **B** | L5 | `Cert: CCNA` | ITN U16 | Basic perimeter router hygiene stops trivial mass exploitation. |
| **Q48** | **D** | L5 | `Cert: CCNA` | Verification | Offline validation prevents production routing outages. |
| **Q49** | **C** | L5 | `Cert: CompTIA-Sec+` | SecOps | Port literacy anchors threat hunting and ACL engineering. |
| **Q50** | **D** | L5 | `Cert: Roadmap-Cyber` | Synthesis | Systems and networking literacy unlock enterprise defense and ethical testing. |
