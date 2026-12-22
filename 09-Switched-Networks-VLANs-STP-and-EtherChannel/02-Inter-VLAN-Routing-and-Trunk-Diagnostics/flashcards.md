# Lesson 9.2 Flashcards — Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Disable DTP (`switchport nonegotiate`) | Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. | L3 Apply | `CCNA` | Security |
| Router-on-a-Stick (ROAS) | Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth. | L2 Understand | `CCNA` | Inter-VLAN |
| Layer 3 Switch SVI (`interface vlan X`) | Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable. | L2 Understand | `CCNA` | Inter-VLAN |
| Bridge ID (BID) Structure | 2-byte Bridge Priority + 12-bit Extended System ID (VLAN) + 48-bit MAC address; lowest BID wins Root. | L1 Remember | `CCNA` | STP |
| Root Port Selection Tie-Breakers | 1) Lowest cumulative path cost to Root; 2) Lowest neighbor BID; 3) Lowest neighbor Port ID. | L2 Understand | `CCNA` | STP |
| Designated Port vs Alternate Port | Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops. | L2 Understand | `CCNA` | STP |
| Rapid PVST+ (`802.1w`) Advantage | Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D. | L2 Understand | `CCNA` | STP |
| PortFast (`spanning-tree portfast`) | Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays. | L3 Apply | `CCNA` | STP |
