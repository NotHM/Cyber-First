# Lesson 11.1 Flashcards — Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Longest Prefix Match (LPM) Rule | Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric. | L1 Remember | `CCNA` | Routing |
| Administrative Distance (AD) | Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`. | L1 Remember | `CCNA` | Routing |
| Floating Static Route | Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops. | L3 Apply | `CCNA` | Static Routing |
| Default Route (`0.0.0.0/0` & `::/0`) | Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. | L1 Remember | `CCNA` | Static Routing |
| Host Route (`/32` or `/128`) | Ultra-specific single-IP route winning LPM over all broader subnet prefixes. | L2 Understand | `CCNA` | Routing |
| OSPFv2 Type & Multicast Addresses | Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`. | L1 Remember | `CCNA` | OSPF |
| OSPF Area 0 (`Backbone`) | Single-area OSPFv2 places all participating routers inside backbone Area `0`. | L1 Remember | `CCNA` | OSPF |
| OSPF Metric (`Cost = RefBW / BW`) | Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ! | L3 Apply | `CCNA` | OSPF |
