# Unit 11 Interactive Active-Recall Coach

Prompt 1: Think carefully about Longest Prefix Match (LPM) Rule. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Routers ALWAYS pick the matching route with the longest subnet mask (/32 -> /24 -> /0) before checking AD or metric. [PAUSE 2s]

Prompt 2: Think carefully about Administrative Distance (AD). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Trustworthiness rank of a routing source for identical prefixes: Connected 0, Static 1, eBGP 20, OSPF 110, RIP 120. [PAUSE 2s]

Prompt 3: Think carefully about Floating Static Route. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Backup static route configured with higher AD (e.g. ip route 0.0.0.0 0.0.0.0 203.0.113.2 150) activated ONLY if primary OSPF/static drops. [PAUSE 2s]

Prompt 4: Think carefully about Default Route (0.0.0.0/0 & ::/0). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. [PAUSE 2s]

Prompt 5: Think carefully about Host Route (/32 or /128). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Ultra-specific single-IP route winning LPM over all broader subnet prefixes. [PAUSE 2s]

Prompt 6: Think carefully about OSPFv2 Type & Multicast Addresses. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Link-state interior gateway protocol (AD 110); Hellos use 224.0.0.5 (AllSPFRouters) and DR uses 224.0.0.6. [PAUSE 2s]

Prompt 7: Think carefully about OSPF Area 0 (Backbone). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Single-area OSPFv2 places all participating routers inside backbone Area 0. [PAUSE 2s]

Prompt 8: Think carefully about OSPF Metric (Cost = RefBW / BW). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Cumulative interface cost (default RefBW = 100 Mbps); raise auto-cost reference-bandwidth 100000 so 1G/10G/100G differ! [PAUSE 2s]
