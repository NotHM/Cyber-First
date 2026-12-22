# Unit 11 Master Flashcard Deck (24 Cards) — Routing Architecture, Static/Default Routes & Single-Area OSPFv2

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 11` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Longest Prefix Match (LPM) Rule | Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric. | L1 Remember | `CCNA` | Routing |
| 2 | Administrative Distance (AD) | Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`. | L1 Remember | `CCNA` | Routing |
| 3 | Floating Static Route | Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops. | L3 Apply | `CCNA` | Static Routing |
| 4 | Default Route (`0.0.0.0/0` & `::/0`) | Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. | L1 Remember | `CCNA` | Static Routing |
| 5 | Host Route (`/32` or `/128`) | Ultra-specific single-IP route winning LPM over all broader subnet prefixes. | L2 Understand | `CCNA` | Routing |
| 6 | OSPFv2 Type & Multicast Addresses | Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`. | L1 Remember | `CCNA` | OSPF |
| 7 | OSPF Area 0 (`Backbone`) | Single-area OSPFv2 places all participating routers inside backbone Area `0`. | L1 Remember | `CCNA` | OSPF |
| 8 | OSPF Metric (`Cost = RefBW / BW`) | Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ! | L3 Apply | `CCNA` | OSPF |
| 9 | Dijkstra Shortest Path First (SPF) | Greedy graph algorithm computing shortest cumulative-cost path from each router to every network in the LSDB. | L2 Understand | `CCNA` | OSPF |
| 10 | OSPF Neighbor Adjacency Prerequisites | Must match: Area ID, Authentication, Hello/Dead intervals, IP subnet/mask, Interface MTU, and unique Router-IDs. | L4 Analyze | `CCNA` | OSPF |
| 11 | OSPF Router-ID Election Priority | 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP. | L2 Understand | `CCNA` | OSPF |
| 12 | DR / BDR Election on Multiaccess LAN | Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins. | L2 Understand | `CCNA` | OSPF |
| 13 | `passive-interface default` Hardening | Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| 14 | `default-information originate` | Advertises a router's static default route (`0.0.0.0/0`) into OSPF so internal routers learn internet exit dynamically. | L3 Apply | `CCNA` | OSPF |
| 15 | OSPF Hello / Dead Default Timers | Broadcast/P2P default Hello `10s`, Dead `40s` (`4x` Hello). | L1 Remember | `CCNA` | OSPF |
| 16 | OSPF `EXSTART` Stuck Root Cause | Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets. | L4 Analyze | `CCNA` | OSPF |
| 17 | Wildcard Mask (`255.255.255.255 - Netmask`) | Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | OSPF |
| 18 | CEF (Cisco Express Forwarding) | Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts. | L2 Understand | `CCNA` | Routing |
| 19 | Recursive vs Directly Connected Next-Hop | Providing only next-hop IP requires two routing lookups; specifying exit-interface + next-hop IP resolves cleanly in 1 pass. | L2 Understand | `CCNA` | Static Routing |
| 20 | OSPF LSA Flooding vs Distance Vector | Each OSPF router builds an identical complete map (LSDB) and computes SPF locally, avoiding RIP counting-to-infinity loops. | L2 Understand | `CCNA` | OSPF |
| 21 | OSPF Authentication (`MD5` / `HMAC-SHA`) | Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| 22 | `show ip ospf neighbor` (`FULL` vs `2WAY`) | `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers. | L4 Analyze | `CCNA` | OSPF |
| 23 | IPv6 Static Unicast (`ipv6 route`) | Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface. | L3 Apply | `CCNA` | Static Routing |
| 24 | Equal-Cost Multipath (ECMP) | OSPF installs up to 4 (default) identical-cost paths simultaneously into the routing table for load balancing. | L2 Understand | `CCNA` | OSPF |
