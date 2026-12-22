# Unit 11 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `11-Routing-Static-Default-and-Single-Area-OSPFv2`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CCNA, CompTIA-Sec+, Roadmap-Cyber`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | SRWE U14 | Most specific subnet mask wins first. |
| **Q2** | **A** | L1 | `Cert: CCNA` | SRWE U14 | Directly connected interfaces have AD 0. |
| **Q3** | **D** | L1 | `Cert: CCNA` | SRWE U15 | Standard static routes have AD 1. |
| **Q4** | **C** | L1 | `Cert: CCNA` | SRWE U15 | `0.0.0.0/0` matches all 0 prefix bits as fallback. |
| **Q5** | **A** | L1 | `Cert: CCNA` | ENSA U1 | Area 0 (0.0.0.0) is the OSPF backbone. |
| **Q6** | **B** | L1 | `Cert: CCNA` | ENSA U1 | Every router in the area maintains an identical LSDB. |
| **Q7** | **B** | L1 | `Cert: CCNA` | ENSA U1 | Shortest Path First calculates minimal cost paths. |
| **Q8** | **D** | L1 | `Cert: CCNA` | ENSA U2 | `0.0.0.0` requires all 32 bits to match strictly. |
| **Q9** | **C** | L1 | `Cert: CCNA` | ENSA U2 | `router-id` sets the explicit OSPF identity. |
| **Q10** | **D** | L1 | `Cert: CCNA` | ENSA U1 | 4x default 10-second Hello interval. |
| **Q11** | **A** | L2 | `Cert: CCNA` | SRWE U14 | AD only resolves ties for identical prefixes. |
| **Q12** | **C** | L2 | `Cert: CCNA` | SRWE U15 | Floating stays dormant until primary link withdraws. |
| **Q13** | **B** | L2 | `Cert: CCNA` | ENSA U1 | Without scaling RefBW, 100Mbps vs 10Gbps skews badly. |
| **Q14** | **A** | L2 | `Cert: CCNA` | ENSA U1 | Minimizes redundant LSA flooding overhead. |
| **Q15** | **D** | L2 | `Cert: CCNA` | ENSA U2 | Reliable logical identity stabilizes DR/OSPF adjacencies. |
| **Q16** | **B** | L2 | `Cert: CCNA` | ENSA U1 | Link-state protocols see whole paths without loop risk. |
| **Q17** | **B** | L2 | `Cert: CCNA` | SRWE U14 | Hardware-speed forwarding scales multi-gigabit routing. |
| **Q18** | **D** | L2 | `Cert: CCNA` | SRWE U15 | Link-local scope applies per physical link. |
| **Q19** | **B** | L2 | `Cert: CompTIA-Sec+` | ENSA U2 | Users stay reachable while remaining powerless to peer with OSPF. |
| **Q20** | **C** | L2 | `Cert: CCNA` | ENSA U1 | Free bandwidth + resiliency across symmetric topologies. |
| **Q21** | **C** | L3 | `Cert: CCNA` | ENSA U2 | Tight `/30` wildcard `0.0.0.3` avoids accidentally matching unintended ports. |
| **Q22** | **B** | L3 | `Cert: CCNA` | ENSA U2 | Interface-level activation is cleaner and less error-prone. |
| **Q23** | **D** | L3 | `Cert: CCNA` | ENSA U2 | `100000 / 1000 = 100` (whereas 10G = 10 and 100G = 1). |
| **Q24** | **C** | L3 | `Cert: CCNA` | Domain: Lab | /16 beats /0 cleanly. |
| **Q25** | **B** | L3 | `Cert: CCNA` | Domain: Lab | 4 + 3 = 7 beats direct cost 12. |
| **Q26** | **B** | L3 | `Cert: CCNA` | Domain: Lab | Mismatched Hello prevents adjacency leaving `INIT`/`DOWN`. |
| **Q27** | **C** | L3 | `Cert: CCNA` | ENSA U2 | Pinpoints timer, network-type, and area errors instantly. |
| **Q28** | **A** | L3 | `Cert: CCNA` | SRWE U15 | Static routes use standard dotted subnet masks, NOT wildcards! |
| **Q29** | **B** | L3 | `Cert: Shell-Bash` | Domain: Lab | Enforces deterministic hardened OSPF template. |
| **Q30** | **C** | L3 | `Cert: CCNA` | ENSA U2 | Re-elects Router-ID and neighbors cleanly. |
| **Q31** | **C** | L4 | `Cert: CCNA` | ENSA U2 | Match tunnel `ip mtu` or configure `ip ospf mtu-ignore` carefully. |
| **Q32** | **D** | L4 | `Cert: CCNA` | ENSA U2 | Verify active OSPF interfaces via `show ip ospf interface brief`. |
| **Q33** | **A** | L4 | `Cert: CCNA` | SRWE U14 | Accidental exact-prefix static route overrides OSPF via lower AD. |
| **Q34** | **C** | L4 | `Cert: CCNA` | SRWE U15 | Floating backup AD MUST stay higher than primary route AD. |
| **Q35** | **D** | L4 | `Cert: CCNA` | ENSA U2 | Always pin stable explicit `router-id`. |
| **Q36** | **D** | L4 | `Cert: CCNA` | ENSA U2 | P2P links reach `FULL` seconds faster than multiaccess broadcast waits. |
| **Q37** | **D** | L4 | `Cert: CCNA` | Domain: Lab | Switches flood unknown MACs; routers DROP unroutable IPs unless default route exists. |
| **Q38** | **D** | L4 | `Cert: CCNA` | ENSA U2 | Prefer conditional `default-information originate` without `always` unless intentionally dual-homed failover. |
| **Q39** | **A** | L4 | `Cert: CompTIA-Sec+` | Routing Security | LPM ensures any attacker able to inject a more specific subnet captures flows stealthily. |
| **Q40** | **C** | L4 | `Cert: CCNA` | ENSA U1 | Unlike HSRP preempt, OSPF DR election is strictly non-preemptive to avoid disruption. |
| **Q41** | **C** | L5 | `Cert: CCNA` | Architecture | Hardened, fast-converging, deterministic routing with clean ISP failover. |
| **Q42** | **C** | L5 | `Cert: CompTIA-Sec+` | Defense in Depth | Secures both endpoint edges and transit inter-router links. |
| **Q43** | **A** | L5 | `Cert: CCNA` | ENSA U2 | Routing advertisements must reflect genuine upstream health. |
| **Q44** | **C** | L5 | `Cert: Roadmap-Cyber` | Verification | Digital twin routing verification catches costly outages offline. |
| **Q45** | **C** | L5 | `Cert: CCNA` | Firewall Design | Keep forward and return path costs identical across stateful perimeters. |
| **Q46** | **A** | L5 | `Cert: CCNA` | Automation | Interface-mode config eliminates wildcard-mask accidents. |
| **Q47** | **A** | L5 | `Cert: CCNA` | Security | Discard routes prevent routing ping-pong loops on unused IP subranges. |
| **Q48** | **B** | L5 | `Cert: CCNA` | Python Systems | Bitwise network membership prevents catastrophic prefix-parsing bugs. |
| **Q49** | **C** | L5 | `Cert: CCNA` | Diagnostics | Deterministic field-by-field diff accelerates MTTR. |
| **Q50** | **B** | L5 | `Cert: CCNA` | Architecture | Clean hierarchy from binary CIDR to L2 switches to L3 dynamic paths. |
