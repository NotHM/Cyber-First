# Unit 11 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Routing Architecture, Static/Default Routes & Single-Area OSPFv2.

---

**1.** `[L1 · CCNA]` A routing table has `10.10.0.0/16` (AD 1) and `10.10.1.0/24` (AD 110). Which route forwards `10.10.1.50`?

- **A.** Load balances both
- **B.** 10.10.1.0/24 (longest prefix match /24)
- **C.** Drops packet
- **D.** 10.10.0.0/16 (lowest AD)

**2.** `[L1 · CCNA]` What is the default Administrative Distance (AD) of OSPF on Cisco IOS?

- **A.** 20
- **B.** 0
- **C.** 1
- **D.** 110

**3.** `[L1 · CCNA]` What defines a 'floating' static route?

- **A.** Route with lowest AD 0
- **B.** Backup static route given a higher AD than the primary dynamic/static route
- **C.** Broadcast route
- **D.** Route without IPv4

**4.** `[L1 · CCNA]` Which graph algorithm does OSPFv2 run against the LSDB to find shortest cost paths?

- **A.** Bellman-Ford
- **B.** Dijkstra SPF
- **C.** Round-Robin
- **D.** RSA

**5.** `[L2 · CCNA]` What OSPF reference bandwidth issue hits modern 1 Gbps and 10 Gbps links under defaults?

- **A.** Defaults set RefBW=100 Mbps, giving BOTH 1G and 10G links Cost=1!
- **B.** OSPF blocks Area 0
- **C.** 10G links get cost 0
- **D.** 1G fails to boot

**6.** `[L1 · CCNA]` What are the default OSPFv2 Hello and Dead timers on standard Ethernet broadcast links?

- **A.** 5s / 15s
- **B.** 60s / 180s
- **C.** 10s / 40s
- **D.** 30s / 120s

**7.** `[L1 · CCNA]` Which OSPF command propagates a router's static default gateway (`0.0.0.0/0`) to every other OSPF router?

- **A.** router-id 1.1.1.1
- **B.** default-information originate
- **C.** passive-interface default
- **D.** no ip routing

**8.** `[L2 · CompTIA-Sec+]` Why enable `passive-interface default` on OSPF routers with `no passive-interface` only on router links?

- **A.** Speeds up CPU clock
- **B.** Sets MTU 9000
- **C.** Disables ARP
- **D.** Suppresses OSPF Hellos on user LANs stopping rogue route injection

**9.** `[L1 · CCNA]` What is the wildcard mask equivalent to subnet mask `255.255.255.0` (`/24`)?

- **A.** 0.0.0.0
- **B.** 0.0.255.255
- **C.** 0.0.0.255
- **D.** 255.0.0.0

**10.** `[L2 · CCNA]` Why does a normal `/32` host route beat a `/24` network route even if `/32` came from OSPF (AD 110)?

- **A.** More specific 32-bit prefix always wins Longest Prefix Match
- **B.** Routers prefer longer cables
- **C.** CEF fails
- **D.** OSPF beats Static AD

**11.** `[L1 · CCNA]` What state in `show ip ospf neighbor` confirms two point-to-point routers finished synchronizing LSDBs?

- **A.** INIT
- **B.** DOWN
- **C.** EXSTART
- **D.** FULL

**12.** `[L1 · CCNA]` Which order decides OSPF Router-ID if `router-id` is manually configured vs Loopback0?

- **A.** Lowest MAC
- **B.** Random selection
- **C.** Highest physical interface
- **D.** Explicit `router-id` command overrides Loopback and physical IPs

**13.** `[L1 · CCNA]` What does `ip route 0.0.0.0 0.0.0.0 198.51.100.1` configure?

- **A.** Loopback host
- **B.** OSPF Area 0
- **C.** VLAN 1 SVI
- **D.** Default route (gateway of last resort)

**14.** `[L1 · CCNA]` What IPv6 global setting MUST be activated before an IOS router installs or forwards static IPv6 routes?

- **A.** standby 1 ipv6
- **B.** ip routing
- **C.** ipv6 unicast-routing
- **D.** ipv6 nd raguard

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: CCNA` | SRWE U14 | Longest Prefix Match ALWAYS decides before Administrative Distance. |
| **Q2** | **D** | L1 | `Cert: CCNA` | ENSA U1 | Connected=0, Static=1, eBGP=20, OSPF=110. |
| **Q3** | **B** | L1 | `Cert: CCNA` | SRWE U15 | Higher AD hides it from the RIB until the primary route drops. |
| **Q4** | **B** | L1 | `Cert: CCNA` | ENSA U1 | Shortest Path First computes shortest cumulative link cost trees. |
| **Q5** | **A** | L2 | `Cert: CCNA` | ENSA U1 | Increase `auto-cost reference-bandwidth 100000` (100G) across all OSPF routers. |
| **Q6** | **C** | L1 | `Cert: CCNA` | ENSA U1 | Dead timer defaults to 4x the 10-second Hello timer. |
| **Q7** | **B** | L1 | `Cert: CCNA` | ENSA U2 | Injects Type-5 External default route (`O*E2`) cleanly. |
| **Q8** | **D** | L2 | `Cert: CompTIA-Sec+` | ENSA U2 | Prevents endpoints from forming fake OSPF adjacencies. |
| **Q9** | **C** | L1 | `Cert: CCNA` | ENSA U2 | 255.255.255.255 minus netmask = wildcard mask. |
| **Q10** | **A** | L2 | `Cert: CCNA` | SRWE U14 | /32 matches all 32 IPv4 bits. |
| **Q11** | **D** | L1 | `Cert: CCNA` | ENSA U2 | `FULL` means complete Link-State Database synchronization. |
| **Q12** | **D** | L1 | `Cert: CCNA` | ENSA U1 | Explicit `router-id` always has top precedence. |
| **Q13** | **D** | L1 | `Cert: CCNA` | SRWE U15 | Matches any destination lacking a more specific route. |
| **Q14** | **C** | L1 | `Cert: CCNA` | SRWE U15 | Without `ipv6 unicast-routing`, Cisco IOS behaves like a non-routing host for IPv6. |
