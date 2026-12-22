# Unit 09 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `09-Switched-Networks-VLANs-STP-and-EtherChannel`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CCNA, CompTIA-Sec+, Roadmap-Cyber`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | SRWE U3 | IEEE 802.1Q defines VLAN tagging. |
| **Q2** | **D** | L1 | `Cert: CCNA` | SRWE U3 | 12 bits allow VIDs 0–4095 (1–4094 usable). |
| **Q3** | **B** | L1 | `Cert: CCNA` | SRWE U2 | Content Addressable Memory maps MAC -> egress port + VLAN. |
| **Q4** | **A** | L1 | `Cert: CCNA` | SRWE U5 | Priorities increment in multiples of 4096; 4096 is typical Root Core. |
| **Q5** | **A** | L1 | `Cert: CCNA` | SRWE U6 | Link Aggregation Control Protocol is IEEE 802.3ad / 802.1AX. |
| **Q6** | **D** | L1 | `Cert: CCNA` | SRWE U3 | `vlan 40` creates the L2 VLAN; `interface vlan 40` creates an L3 SVI. |
| **Q7** | **B** | L1 | `Cert: CCNA` | SRWE U5 | Only Forwarding state sends/receives regular user frames. |
| **Q8** | **C** | L1 | `Cert: CCNA` | SRWE U3 | Dynamic Trunking Protocol should be disabled (`nonegotiate`) on access ports. |
| **Q9** | **A** | L1 | `Cert: CCNA` | SRWE U4 | `no switchport` disables L2 switching on that interface. |
| **Q10** | **C** | L1 | `Cert: CCNA` | SRWE U6 | Up to 8 active ports (plus optional standby links). |
| **Q11** | **B** | L2 | `Cert: CompTIA-Sec+` | SRWE U3 | VLANs provide logical segmentation and broadcast containment. |
| **Q12** | **C** | L2 | `Cert: CCNA` | SRWE U3 | Access faces endpoints; trunks interconnect switches/routers/APs. |
| **Q13** | **C** | L2 | `Cert: CCNA` | SRWE U5 | A single root ensures a cycle-free spanning tree. |
| **Q14** | **D** | L2 | `Cert: CCNA` | SRWE U5 | Rapid STP eliminates passive Forwarding Delay waits on point-to-point links. |
| **Q15** | **B** | L2 | `Cert: CCNA` | SRWE U5 | Without PortFast, Windows/Linux DHCP clients time out waiting for STP Forwarding. |
| **Q16** | **C** | L2 | `Cert: CompTIA-Sec+` | SRWE U5 | Pairs safely with PortFast against accidental/malicious loops. |
| **Q17** | **D** | L2 | `Cert: CCNA` | SRWE U4 | SVIs avoid the single trunk bottleneck for heavy east-west traffic. |
| **Q18** | **C** | L2 | `Cert: CCNA` | SRWE U6 | Bundling gains aggregate throughput + sub-second member failover. |
| **Q19** | **A** | L2 | `Cert: CompTIA-Sec+` | SRWE U3 | Move management SVIs and native VLANs off VLAN 1 cleanly. |
| **Q20** | **D** | L2 | `Cert: CCNA` | SRWE U3 | Dual separation lets QoS prioritize voice while keeping PC data isolated. |
| **Q21** | **D** | L3 | `Cert: CCNA` | SRWE U3/U5 | Canonical hardened access port template. |
| **Q22** | **D** | L3 | `Cert: CCNA` | SRWE U6 | At least one LACP side must actively transmit LACP PDUs. |
| **Q23** | **C** | L3 | `Cert: CCNA` | Domain: Lab | Lowest (priority, MAC) tuple wins STP Root election. |
| **Q24** | **A** | L3 | `Cert: CCNA` | SRWE U4 | SVI requires active VLAN 30 + `up/up` port + `ip routing`. |
| **Q25** | **A** | L3 | `Cert: Shell-Bash` | Domain: Lab | Enforces native VLAN match AND rejects insecure default VLAN 1. |
| **Q26** | **C** | L3 | `Cert: CCNA` | SRWE U3 | `show interfaces trunk` exposes native and allowed-VLAN mismatches immediately. |
| **Q27** | **B** | L3 | `Cert: CCNA` | SRWE U6 | Look for `(P)` flags next to member ports and `SU`/`RU` on Port-channel. |
| **Q28** | **C** | L3 | `Cert: CCNA` | Domain: Lab | Symmetric allowed-VLAN lists prevent silent blackholing of VLAN 20. |
| **Q29** | **B** | L3 | `Cert: CCNA` | SRWE U3 | Static trunk + `nonegotiate` + dedicated native VLAN. |
| **Q30** | **D** | L3 | `Cert: CCNA` | SRWE U5 | Macro lowers priority below current root automatically. |
| **Q31** | **A** | L4 | `Cert: CCNA` | SRWE U3 | Asymmetric allowed VLAN pruning silently drops VLAN 30 across trunks. |
| **Q32** | **C** | L4 | `Cert: CCNA` | Domain: Lab | Allowed VLAN lists MUST match across every EtherChannel bundle member. |
| **Q33** | **D** | L4 | `Cert: CCNA` | SRWE U3 | Verify access VLAN membership and `show interfaces status`. |
| **Q34** | **B** | L4 | `Cert: CCNA` | SRWE U5 | Leaving default priority 32768 invites unpredictable Root shifts. |
| **Q35** | **D** | L4 | `Cert: CCNA` | SRWE U5 | Same MAC arriving alternately on two trunk ports signals a forwarding loop. |
| **Q36** | **A** | L4 | `Cert: CCNA` | SRWE U4 | SVI line protocol requires the VLAN to exist AND have at least one Up forwarding port. |
| **Q37** | **D** | L4 | `Cert: CompTIA-Sec+` | VLAN Hopping | Switch only strips outer tag if outer VID matches trunk's Native VLAN. |
| **Q38** | **C** | L4 | `Cert: CCNA` | SRWE U6 | Inspect individual port configs and `show lacp neighbor`. |
| **Q39** | **A** | L4 | `Cert: CCNA` | SRWE U4 | Migrate high-volume east-west VLANs to L3 switch SVIs. |
| **Q40** | **D** | L4 | `Cert: CCNA` | SRWE U5 | Never place PortFast on inter-switch trunks (`portfast trunk` is only for router/server trunks, carefully guarded). |
| **Q41** | **B** | L5 | `Cert: CCNA` | Architecture | Deterministic Root, sub-second RSTP/LACP failover, and strict access-port hardening. |
| **Q42** | **A** | L5 | `Cert: CompTIA-Sec+` | Defense in Depth | Control/management plane isolation is mandatory security architecture. |
| **Q43** | **A** | L5 | `Cert: CCNA` | Automation | Bidirectional trunk consistency prevents silent asymmetric failures. |
| **Q44** | **D** | L5 | `Cert: CCNA` | SRWE U6 | All routed packets share the next-hop router MAC, making `src-dst-mac` leave 7/8 links idle. |
| **Q45** | **C** | L5 | `Cert: CCNA` | SRWE U5 | Defense in depth protects both user edge and distribution topology boundaries. |
| **Q46** | **B** | L5 | `Cert: Roadmap-Cyber` | Verification | Shift-left config auditing eliminates 2 A.M. L2 outages. |
| **Q47** | **C** | L5 | `Cert: CCNA` | Incident Triage | Console access bypasses congested in-band data plane to break the physical/logical loop cleanly. |
| **Q48** | **D** | L5 | `Cert: CCNA` | SRWE U6 | LACP actively verifies end-to-end cabling identity before forwarding. |
| **Q49** | **B** | L5 | `Cert: CCNA` | SRWE U5 | Universal IEEE 802.1D comparison rule. |
| **Q50** | **C** | L5 | `Cert: CCNA` | Architecture | L2 integrity underpins every L3/L7 security control above it. |
