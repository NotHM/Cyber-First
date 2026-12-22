# Unit 11 Pre-Unit Baseline Diagnostic (Zero Spoilers)

> **Purpose:** Establish your Day 1 baseline before instruction begins so your growth (Hake's normalized gain `<g>`) can be measured accurately.

Answer cleanly on paper or turn-in sheet without guessing tools:

**1.** A routing table has `10.10.0.0/16` (AD 1) and `10.10.1.0/24` (AD 110). Which route forwards `10.10.1.50`?
- A. 10.10.0.0/16 (lowest AD)
- B. 10.10.1.0/24 (longest prefix match /24)
- C. Drops packet
- D. Load balances both

**2.** What is the default Administrative Distance (AD) of OSPF on Cisco IOS?
- A. 0
- B. 1
- C. 20
- D. 110

**3.** What defines a 'floating' static route?
- A. Route with lowest AD 0
- B. Backup static route given a higher AD than the primary dynamic/static route
- C. Route without IPv4
- D. Broadcast route

**4.** Which graph algorithm does OSPFv2 run against the LSDB to find shortest cost paths?
- A. Bellman-Ford
- B. Dijkstra SPF
- C. RSA
- D. Round-Robin

**5.** What OSPF reference bandwidth issue hits modern 1 Gbps and 10 Gbps links under defaults?
- A. Defaults set RefBW=100 Mbps, giving BOTH 1G and 10G links Cost=1!
- B. 10G links get cost 0
- C. 1G fails to boot
- D. OSPF blocks Area 0

**6.** What are the default OSPFv2 Hello and Dead timers on standard Ethernet broadcast links?
- A. 5s / 15s
- B. 10s / 40s
- C. 30s / 120s
- D. 60s / 180s

**7. Confidence Self-Check (`1–5`):** Rate your readiness on Routing Architecture, Static/Default Routes & Single-Area OSPFv2: `[ 1 | 2 | 3 | 4 | 5 ]`
