# Unit 09 Master Flashcard Deck (24 Cards) — Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 09` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | IEEE 802.1Q Tag Size & Placement | Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. | L1 Remember | `CCNA` | VLANs |
| 2 | Broadcast Domain vs Collision Domain | A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. | L2 Understand | `CCNA` | Switching |
| 3 | Native VLAN Security Best Practice | Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. | L2 Understand | `CCNA` | Security |
| 4 | Access Port vs Trunk Port | Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. | L1 Remember | `CCNA` | VLANs |
| 5 | Voice VLAN (`mls qos` / LLDP-MED) | Permits one physical switchport to carry untagged PC data VLAN plus tagged VoIP frames cleanly. | L2 Understand | `CCNA` | VLANs |
| 6 | Disable DTP (`switchport nonegotiate`) | Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. | L3 Apply | `CCNA` | Security |
| 7 | Router-on-a-Stick (ROAS) | Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth. | L2 Understand | `CCNA` | Inter-VLAN |
| 8 | Layer 3 Switch SVI (`interface vlan X`) | Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable. | L2 Understand | `CCNA` | Inter-VLAN |
| 9 | Bridge ID (BID) Structure | 2-byte Bridge Priority + 12-bit Extended System ID (VLAN) + 48-bit MAC address; lowest BID wins Root. | L1 Remember | `CCNA` | STP |
| 10 | Root Port Selection Tie-Breakers | 1) Lowest cumulative path cost to Root; 2) Lowest neighbor BID; 3) Lowest neighbor Port ID. | L2 Understand | `CCNA` | STP |
| 11 | Designated Port vs Alternate Port | Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops. | L2 Understand | `CCNA` | STP |
| 12 | Rapid PVST+ (`802.1w`) Advantage | Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D. | L2 Understand | `CCNA` | STP |
| 13 | PortFast (`spanning-tree portfast`) | Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays. | L3 Apply | `CCNA` | STP |
| 14 | BPDU Guard (`bpduguard enable`) | Err-disables a PortFast edge port immediately if an unexpected switch BPDU arrives. | L3 Apply | `CCNA` | Security |
| 15 | Root Guard | Stops downstream switches from claiming Root Bridge superiority if they advertise a lower BID. | L2 Understand | `CCNA` | Security |
| 16 | Why Ethernet Frames Have No TTL | Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse. | L2 Understand | `CCNA` | STP |
| 17 | EtherChannel (`802.3ad` LACP) | Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks. | L2 Understand | `CCNA` | EtherChannel |
| 18 | LACP `active` vs `passive` Modes | `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails. | L3 Apply | `CCNA` | EtherChannel |
| 19 | PAgP vs LACP Standards | PAgP is Cisco-proprietary (`desirable`/`auto`); LACP (`802.3ad`) is open multi-vendor standard (`active`/`passive`). | L1 Remember | `CCNA` | EtherChannel |
| 20 | EtherChannel Mandatory Matches | All member ports MUST match speed, duplex, trunk/access mode, native VLAN, and allowed VLAN list. | L4 Analyze | `CCNA` | EtherChannel |
| 21 | Double-Tagging VLAN Hopping | Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN. | L4 Analyze | `CompTIA-Sec+` | Attacks |
| 22 | Switch Management Plane Hardening | Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2. | L3 Apply | `CompTIA-Sec+` | Hardening |
| 23 | Layer 2 SVI `no switchport` Port | Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface. | L3 Apply | `CCNA` | Inter-VLAN |
| 24 | EtherChannel Load Balancing | Distributes flows across member links using deterministic hashes (e.g., `src-dst-ip` or `src-dst-mac`) preserving frame order. | L2 Understand | `CCNA` | EtherChannel |
