# Lesson 11.4 Flashcards — Unit 11 Review, Vocabulary Terms, Bug Hunt & Routing Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OSPF `EXSTART` Stuck Root Cause | Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets. | L4 Analyze | `CCNA` | OSPF |
| Wildcard Mask (`255.255.255.255 - Netmask`) | Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | OSPF |
| CEF (Cisco Express Forwarding) | Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts. | L2 Understand | `CCNA` | Routing |
| Recursive vs Directly Connected Next-Hop | Providing only next-hop IP requires two routing lookups; specifying exit-interface + next-hop IP resolves cleanly in 1 pass. | L2 Understand | `CCNA` | Static Routing |
| OSPF LSA Flooding vs Distance Vector | Each OSPF router builds an identical complete map (LSDB) and computes SPF locally, avoiding RIP counting-to-infinity loops. | L2 Understand | `CCNA` | OSPF |
| OSPF Authentication (`MD5` / `HMAC-SHA`) | Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| `show ip ospf neighbor` (`FULL` vs `2WAY`) | `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers. | L4 Analyze | `CCNA` | OSPF |
| IPv6 Static Unicast (`ipv6 route`) | Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface. | L3 Apply | `CCNA` | Static Routing |
