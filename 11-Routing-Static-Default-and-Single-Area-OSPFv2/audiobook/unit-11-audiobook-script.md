# Cyber-First Audio Episode 11: Routing Architecture, Static/Default Routes & Single-Area OSPFv2

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Three, Episode Eleven! Now we step up from Layer Two switches to Layer Three routers and dynamic routing protocols, aligned to Cisco CCNA Routing Essentials and ENSA. Picture a busy Monday failover where your backup cellular ISP activates, yet packets refuse to return—and meanwhile two core OSPF routers stay frozen in EXSTART never trading a single route! [PAUSE 2s] Master the number one iron law of every router on Earth: Longest Prefix Match ALWAYS fires BEFORE Administrative Distance or Metric. A slash-twenty-six OSPF route beats a slash-sixteen static route every single time because twenty-six bits is more specific than sixteen! Use floating static routes with elevated Administrative Distance like one-fifty to back up dynamic routing cleanly. Inside Single-Area OSPFv2 Area Zero, routers build identical topology maps and run Dijkstra's Shortest Path First over bandwidth cost. Tune reference bandwidth to one-hundred gigabits so ten-gig and one-gig uplinks differ clearly, enforce passive-interface default so workstations never inject fake routes, and match Area, Hello/Dead timers, subnet masks, and MTU sizes so adjacencies lock straight into FULL state! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: Longest Prefix Match (LPM) Rule. Routers ALWAYS pick the matching route with the longest subnet mask (/32 -> /24 -> /0) before checking AD or metric. [PAUSE 2s]

Next concept: Administrative Distance (AD). Trustworthiness rank of a routing source for identical prefixes: Connected 0, Static 1, eBGP 20, OSPF 110, RIP 120. [PAUSE 2s]

Next concept: Floating Static Route. Backup static route configured with higher AD (e.g. ip route 0.0.0.0 0.0.0.0 203.0.113.2 150) activated ONLY if primary OSPF/static drops. [PAUSE 2s]

Next concept: Default Route (0.0.0.0/0 & ::/0). Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. [PAUSE 2s]

Next concept: Host Route (/32 or /128). Ultra-specific single-IP route winning LPM over all broader subnet prefixes. [PAUSE 2s]

Next concept: OSPFv2 Type & Multicast Addresses. Link-state interior gateway protocol (AD 110); Hellos use 224.0.0.5 (AllSPFRouters) and DR uses 224.0.0.6. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 11. [PAUSE 4s] You are ready to build and verify!
