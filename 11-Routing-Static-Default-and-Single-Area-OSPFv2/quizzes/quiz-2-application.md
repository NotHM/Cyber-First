# Unit 11 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Routing Architecture, Static/Default Routes & Single-Area OSPFv2.

---

**1.** `[L3 · CCNA]` In `lookup_longest_prefix`, routes are `10.0.0.0/8(AD 1)`, `10.50/16(110)`, `10.50.1/24(110)`. Dest `10.50.1.99`?

- **A.** 10.50.1.0/24 (highest prefixlen=24)
- **B.** 10.50.0.0/16
- **C.** None
- **D.** 10.0.0.0/8

**2.** `[L3 · CCNA]` In `lookup_longest_prefix`, both Static (`AD=1`) and OSPF (`AD=110`) match `10.50.1.0/24`. Winner?

- **A.** OSPF (ad=110)
- **B.** Static (ad=1)
- **C.** Higher metric
- **D.** Fails

**3.** `[L3 · CCNA]` Run `shortest_path_ospf` where `R1->R2=10`, `R1->R3=2`, `R3->R2=3`. Shortest distance `R1` to `R2`?

- **A.** 3
- **B.** 10
- **C.** 5 (R1->R3->R2)
- **D.** 2

**4.** `[L3 · CCNA]` Two OSPF peers share Area 0, timers 10/40, subnet, yet `mtu=1500` vs `1400`. `check_ospf_adjacency`?

- **A.** full_adjacency=True
- **B.** mismatches=['mtu']
- **C.** duplicate_router_id
- **D.** mismatches=['area']

**5.** `[L3 · CCNA]` Configure a floating static default backup via LTE `203.0.113.2` when OSPF (AD 110) provides the primary default route.

- **A.** router ospf 1 -> ad 150
- **B.** ip route 0.0.0.0 0.0.0.0 203.0.113.2 1
- **C.** ip route 0.0.0.0 0.0.0.0 203.0.113.2 150
- **D.** default-information originate 1

**6.** `[L4 · CCNA]` Why do routers `R3` and `R4` stay legitimately in state `2WAY/DROTHER` on a 4-router shared Ethernet segment?

- **A.** Both are DROTHERs syncing only via DR/BDR to stop O(N^2) flooding
- **B.** MTU mismatch
- **C.** Duplicate Router-ID
- **D.** OSPF is broken

**7.** `[L4 · CompTIA-Sec+]` Why must `audit_ospf_router_config` reject configs missing `passive-interface default`?

- **A.** Sending OSPF Hellos to PCs lets compromised hosts inject rogue routes
- **B.** Slows Dijkstra
- **C.** Syntax error in IOS
- **D.** Drops default route

**8.** `[L4 · CCNA]` Two routers both derive automatic Router-ID `192.168.10.1` via misconfigured copied startup configs. Result?

- **A.** Switches to BGP
- **B.** Twice as fast
- **C.** Works cleanly
- **D.** Duplicate Router-IDs flap neighbors and trip `duplicate_router_id`

**9.** `[L4 · CCNA]` You set `ip ospf cost 5` on R1 `Gi0/1` only while R2 `Gi0/1` stays cost `100`. Impact?

- **A.** OSPF refuses adjacency
- **B.** Drops all TCP
- **C.** Cost averages to 52
- **D.** Asymmetric routing: forward uses Gi0/1 while return picks another path!

**10.** `[L4 · CCNA]` Why does `router-id 1.1.1.1` still show old Router-ID `10.0.0.5` until you run `clear ip ospf process`?

- **A.** Missing VLAN 1
- **B.** Requires switch replacement
- **C.** OSPF locks active RID at startup to avoid unexpected topology drops
- **D.** OSPF ignores router-id command

**11.** `[L5 · CCNA]` Evaluate replacing static routing across 25 interconnected branch offices with Single-Area OSPFv2.

- **A.** Hides IP addresses
- **B.** Eliminates manual static updates and auto-reroutes around fiber cuts
- **C.** Removes LPM lookups
- **D.** Makes every link slower

**12.** `[L5 · CompTIA-Sec+]` Critique advertising OSPF on a DMZ segment facing untrusted servers WITHOUT `passive-interface` or OSPF HMAC auth.

- **A.** Breached DMZ host could inject a `/25` route hijacking corp traffic!
- **B.** TCP breaks
- **C.** Zero impact
- **D.** DMZ blocks multicast

**13.** `[L5 · CCNA]` Recommend how to ensure OSPF cleanly distinguishes `100 Mbps`, `1 Gbps`, and `10 Gbps` uplinks.

- **A.** Set uniform `auto-cost reference-bandwidth 100000` on every OSPF router
- **B.** Enable RIPv2
- **C.** Lower interface MTU
- **D.** Use default RefBW 100

**14.** `[L5 · CCNA]` Why does `shortest_path_ospf` maintain a priority queue (`heapq`) by lowest cumulative cost instead of BFS hop-count?

- **A.** Dijkstra fails on triangles
- **B.** Only BGP checks hops
- **C.** Hop count equals bandwidth
- **D.** 2-hop 10Gbps (cost 2) beats congested 1-hop 10Mbps (cost 100) path!

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L3 | `Cert: CCNA` | Domain: Lab | /24 is the longest matching prefix. |
| **Q2** | **B** | L3 | `Cert: CCNA` | Domain: Lab | Only AFTER prefix lengths tie does lower AD select the winner. |
| **Q3** | **C** | L3 | `Cert: CCNA` | Domain: Lab | Multi-hop cumulative OSPF cost 2+3=5 beats direct high-cost link 10. |
| **Q4** | **B** | L3 | `Cert: CCNA` | Domain: Lab | MTU mismatch stalls adjacency in EXSTART. |
| **Q5** | **C** | L3 | `Cert: CCNA` | SRWE U15 | Floating static AD (e.g. 150) must exceed OSPF AD 110. |
| **Q6** | **A** | L4 | `Cert: CCNA` | ENSA U1 | `2WAY/DROTHER` is healthy normal operation on broadcast networks. |
| **Q7** | **A** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Passive-interface default is core OSPF edge security. |
| **Q8** | **D** | L4 | `Cert: CCNA` | ENSA U2 | Every OSPF router requires a globally unique 32-bit Router-ID. |
| **Q9** | **D** | L4 | `Cert: CCNA` | ENSA U2 | Interface cost is NOT negotiated; asymmetric costs break stateful firewalls on return traffic! |
| **Q10** | **C** | L4 | `Cert: CCNA` | ENSA U2 | Router-ID changes apply cleanly only after `clear ip ospf process` (or reload). |
| **Q11** | **B** | L5 | `Cert: CCNA` | Architecture | Dynamic link-state routing scales resilience automatically across multi-hop topologies. |
| **Q12** | **A** | L5 | `Cert: CompTIA-Sec+` | Routing Security | Route hijacking is prevented by passive-interface + cryptographic neighbor auth. |
| **Q13** | **A** | L5 | `Cert: CCNA` | ENSA U1 | Uniform RefBW across all routers keeps Dijkstra shortest paths physically accurate. |
| **Q14** | **D** | L5 | `Cert: CCNA` | Algorithms | Bandwidth-weighted SPF avoids saturating slow backup links. |
