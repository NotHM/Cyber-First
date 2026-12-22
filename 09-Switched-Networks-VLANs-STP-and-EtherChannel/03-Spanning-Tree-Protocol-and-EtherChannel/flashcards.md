# Lesson 9.3 Flashcards — Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Designated Port vs Alternate Port | Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops. | L2 Understand | `CCNA` | STP |
| Rapid PVST+ (`802.1w`) Advantage | Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D. | L2 Understand | `CCNA` | STP |
| PortFast (`spanning-tree portfast`) | Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays. | L3 Apply | `CCNA` | STP |
| BPDU Guard (`bpduguard enable`) | Err-disables a PortFast edge port immediately if an unexpected switch BPDU arrives. | L3 Apply | `CCNA` | Security |
| Root Guard | Stops downstream switches from claiming Root Bridge superiority if they advertise a lower BID. | L2 Understand | `CCNA` | Security |
| Why Ethernet Frames Have No TTL | Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse. | L2 Understand | `CCNA` | STP |
| EtherChannel (`802.3ad` LACP) | Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks. | L2 Understand | `CCNA` | EtherChannel |
| LACP `active` vs `passive` Modes | `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails. | L3 Apply | `CCNA` | EtherChannel |
