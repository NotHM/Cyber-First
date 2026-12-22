# Lesson 11.5 Flashcards — Applied Cases (case1–case4) & OSPF SPF Routing Solver Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OSPF Authentication (`MD5` / `HMAC-SHA`) | Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| `show ip ospf neighbor` (`FULL` vs `2WAY`) | `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers. | L4 Analyze | `CCNA` | OSPF |
| IPv6 Static Unicast (`ipv6 route`) | Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface. | L3 Apply | `CCNA` | Static Routing |
| Equal-Cost Multipath (ECMP) | OSPF installs up to 4 (default) identical-cost paths simultaneously into the routing table for load balancing. | L2 Understand | `CCNA` | OSPF |
| Longest Prefix Match (LPM) Rule | Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric. | L1 Remember | `CCNA` | Routing |
| Administrative Distance (AD) | Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`. | L1 Remember | `CCNA` | Routing |
| Floating Static Route | Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops. | L3 Apply | `CCNA` | Static Routing |
| Default Route (`0.0.0.0/0` & `::/0`) | Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. | L1 Remember | `CCNA` | Static Routing |
