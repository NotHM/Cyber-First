# Lesson 11.3 Flashcards — Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OSPF Router-ID Election Priority | 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP. | L2 Understand | `CCNA` | OSPF |
| DR / BDR Election on Multiaccess LAN | Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins. | L2 Understand | `CCNA` | OSPF |
| `passive-interface default` Hardening | Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| `default-information originate` | Advertises a router's static default route (`0.0.0.0/0`) into OSPF so internal routers learn internet exit dynamically. | L3 Apply | `CCNA` | OSPF |
| OSPF Hello / Dead Default Timers | Broadcast/P2P default Hello `10s`, Dead `40s` (`4x` Hello). | L1 Remember | `CCNA` | OSPF |
| OSPF `EXSTART` Stuck Root Cause | Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets. | L4 Analyze | `CCNA` | OSPF |
| Wildcard Mask (`255.255.255.255 - Netmask`) | Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | OSPF |
| CEF (Cisco Express Forwarding) | Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts. | L2 Understand | `CCNA` | Routing |
