# Chapter 11: Routing Architecture, Static/Default Routes & Single-Area OSPFv2

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** Cisco CCNA SRWE (U14–U16) + ENSA (U1–U2) -> CCNA 200-301 · Longest Prefix, Static/Floating & OSPFv2 SPF

## Opening Case & Architecture

Backup ISP fiber goes live as a floating static route, yet traffic refuses to fail back cleanly—meanwhile, two core routers configured for Single-Area OSPFv2 stay stuck in `EXSTART` and never exchange routing tables because of a 1400-vs-1500 byte MTU mismatch! Today you master longest-prefix forwarding, Administrative Distance, floating static failover, and Dijkstra Shortest Path First OSPF engineering.

:::meme
**Distracted Boyfriend Meme — Routing Table Tie-Break**  
- *Broken Approach:* Thinking lowest Administrative Distance beats everything in a routing table lookup.  
- *Engineering Standard:* Realizing **Longest Prefix Match (`/28` beats `/24` beats `/0`) ALWAYS decides BEFORE Administrative Distance or Metric!**
:::

## Lessons Overview

- **11.1 — Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF:** Predict exact forwarding decisions using prefix specificity, AD hierarchy, and CEF hardware tables.
- **11.2 — IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes:** Engineer deterministic branch paths, default gateways of last resort, and automatic floating backup failovers.
- **11.3 — Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening:** Build multi-router dynamic OSPF topologies, tune 10Gbps reference bandwidth, secure neighbors, and suppress LAN Hellos.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Given routes `10.10.0.0/16` (AD 1), `10.10.1.0/24` (AD 110), and `10.10.1.64/26` (AD 120), which route forwards packet `10.10.1.70`? (`_______________`)
2. Fill in default Cisco Administrative Distances: Connected (`_`), Static (`_`), OSPF (`___`), eBGP (`__`).
3. Which OSPF reference-bandwidth cost results on a 10 Gbps (`10,000 Mbps`) trunk under default `100 Mbps` (`auto-cost`) vs `100000` (`100 Gbps`)?
4. **Trace/Refactor:** Given a primary default route (`AD=1`) and backup LTE static default (`AD=10`), write both Cisco IOS `ip route` commands including floating failover.
5. **Proof/Rationale:** Run Dijkstra SPF by hand on a 4-node triangle (`R1-R2:10`, `R1-R3:1`, `R3-R2:2`) and prove why `R1` selects `R1->R3->R2 (cost 3)` over direct `R1-R2 (cost 10)`.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Confusing Longest Prefix Match With Administrative Distance:** `Assuming AD 1 `10.0.0.0/8` beats OSPF AD 110 `10.20.5.0/24` for `10.20.5.9`` — LPM wins FIRST! `/24` matches 24 bits vs `/8`, so OSPF wins every time unless both routes share the exact same prefix length.
2. **Tier 2 — OSPF Stalled in `INIT` / `EXSTART` State:** `R1 MTU=1500 Hello=10  vs  R2 MTU=1400 Hello=30` — Hello/Dead timers and Area must match to pass INIT; MTU must match (or `mtu-ignore`) to pass EXSTART DBD exchange!
3. **Tier 3 — Missing `passive-interface default` on Access VLANs:** `OSPF sends Hello multicast `224.0.0.5` out student Wi-Fi/workstation SVIs` — Attackers on LAN can spoof OSPF Hellos and inject rogue routes! Always enable `passive-interface default` and `no passive-interface` on router uplinks only.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Longest Prefix Match (LPM) Rule` | Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric. | `CCNA` |
| `Administrative Distance (AD)` | Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`. | `CCNA` |
| `Floating Static Route` | Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops. | `CCNA` |
| `Default Route (`0.0.0.0/0` & `::/0`)` | Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. | `CCNA` |
| `Host Route (`/32` or `/128`)` | Ultra-specific single-IP route winning LPM over all broader subnet prefixes. | `CCNA` |
| `OSPFv2 Type & Multicast Addresses` | Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`. | `CCNA` |
| `OSPF Area 0 (`Backbone`)` | Single-area OSPFv2 places all participating routers inside backbone Area `0`. | `CCNA` |
| `OSPF Metric (`Cost = RefBW / BW`)` | Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ! | `CCNA` |
| `Dijkstra Shortest Path First (SPF)` | Greedy graph algorithm computing shortest cumulative-cost path from each router to every network in the LSDB. | `CCNA` |
| `OSPF Neighbor Adjacency Prerequisites` | Must match: Area ID, Authentication, Hello/Dead intervals, IP subnet/mask, Interface MTU, and unique Router-IDs. | `CCNA` |
| `OSPF Router-ID Election Priority` | 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP. | `CCNA` |
| `DR / BDR Election on Multiaccess LAN` | Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins. | `CCNA` |
| ``passive-interface default` Hardening` | Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology. | `CompTIA-Sec+` |
| ``default-information originate`` | Advertises a router's static default route (`0.0.0.0/0`) into OSPF so internal routers learn internet exit dynamically. | `CCNA` |
| `OSPF Hello / Dead Default Timers` | Broadcast/P2P default Hello `10s`, Dead `40s` (`4x` Hello). | `CCNA` |
| `OSPF `EXSTART` Stuck Root Cause` | Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets. | `CCNA` |
| `Wildcard Mask (`255.255.255.255 - Netmask`)` | Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`). | `CCNA` |
| `CEF (Cisco Express Forwarding)` | Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts. | `CCNA` |
| `Recursive vs Directly Connected Next-Hop` | Providing only next-hop IP requires two routing lookups; specifying exit-interface + next-hop IP resolves cleanly in 1 pass. | `CCNA` |
| `OSPF LSA Flooding vs Distance Vector` | Each OSPF router builds an identical complete map (LSDB) and computes SPF locally, avoiding RIP counting-to-infinity loops. | `CCNA` |
| `OSPF Authentication (`MD5` / `HMAC-SHA`)` | Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks. | `CompTIA-Sec+` |
| ``show ip ospf neighbor` (`FULL` vs `2WAY`)` | `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers. | `CCNA` |
| `IPv6 Static Unicast (`ipv6 route`)` | Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface. | `CCNA` |
| `Equal-Cost Multipath (ECMP)` | OSPF installs up to 4 (default) identical-cost paths simultaneously into the routing table for load balancing. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 11 Chapter](../../../11-Routing-Static-Default-and-Single-Area-OSPFv2/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-11/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 11 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Given routes `10.10.0.0/16` (AD 1), `10.10.1.0/24` (AD 110), and `10.10.1.64/26` (AD 120), which route forwards packet `10.10.1.70`? (`_______________`)`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Confusing Longest Prefix Match With Administrative Distance` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `CCNA`) — Most specific subnet mask wins first.
- **Q2:** `A` (L1, `CCNA`) — Directly connected interfaces have AD 0.
- **Q3:** `D` (L1, `CCNA`) — Standard static routes have AD 1.
- **Q4:** `C` (L1, `CCNA`) — `0.0.0.0/0` matches all 0 prefix bits as fallback.
- **Q5:** `A` (L1, `CCNA`) — Area 0 (0.0.0.0) is the OSPF backbone.
- Full 50-question key: `11-Routing-Static-Default-and-Single-Area-OSPFv2/quizzes/unit-test-50-answer-key.md`.
:::
