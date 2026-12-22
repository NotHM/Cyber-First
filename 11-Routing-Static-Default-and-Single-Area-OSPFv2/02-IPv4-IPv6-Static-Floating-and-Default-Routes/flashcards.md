# Lesson 11.2 Flashcards — IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OSPFv2 Type & Multicast Addresses | Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`. | L1 Remember | `CCNA` | OSPF |
| OSPF Area 0 (`Backbone`) | Single-area OSPFv2 places all participating routers inside backbone Area `0`. | L1 Remember | `CCNA` | OSPF |
| OSPF Metric (`Cost = RefBW / BW`) | Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ! | L3 Apply | `CCNA` | OSPF |
| Dijkstra Shortest Path First (SPF) | Greedy graph algorithm computing shortest cumulative-cost path from each router to every network in the LSDB. | L2 Understand | `CCNA` | OSPF |
| OSPF Neighbor Adjacency Prerequisites | Must match: Area ID, Authentication, Hello/Dead intervals, IP subnet/mask, Interface MTU, and unique Router-IDs. | L4 Analyze | `CCNA` | OSPF |
| OSPF Router-ID Election Priority | 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP. | L2 Understand | `CCNA` | OSPF |
| DR / BDR Election on Multiaccess LAN | Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins. | L2 Understand | `CCNA` | OSPF |
| `passive-interface default` Hardening | Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
