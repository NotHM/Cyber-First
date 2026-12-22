# Lesson 9.4 Flashcards — Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Why Ethernet Frames Have No TTL | Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse. | L2 Understand | `CCNA` | STP |
| EtherChannel (`802.3ad` LACP) | Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks. | L2 Understand | `CCNA` | EtherChannel |
| LACP `active` vs `passive` Modes | `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails. | L3 Apply | `CCNA` | EtherChannel |
| PAgP vs LACP Standards | PAgP is Cisco-proprietary (`desirable`/`auto`); LACP (`802.3ad`) is open multi-vendor standard (`active`/`passive`). | L1 Remember | `CCNA` | EtherChannel |
| EtherChannel Mandatory Matches | All member ports MUST match speed, duplex, trunk/access mode, native VLAN, and allowed VLAN list. | L4 Analyze | `CCNA` | EtherChannel |
| Double-Tagging VLAN Hopping | Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN. | L4 Analyze | `CompTIA-Sec+` | Attacks |
| Switch Management Plane Hardening | Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2. | L3 Apply | `CompTIA-Sec+` | Hardening |
| Layer 2 SVI `no switchport` Port | Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface. | L3 Apply | `CCNA` | Inter-VLAN |
