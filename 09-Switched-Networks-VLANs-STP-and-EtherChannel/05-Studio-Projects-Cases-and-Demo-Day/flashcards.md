# Lesson 9.5 Flashcards — Applied Cases (case1–case4) & Core Switch Fabric Verifier Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Double-Tagging VLAN Hopping | Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN. | L4 Analyze | `CompTIA-Sec+` | Attacks |
| Switch Management Plane Hardening | Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2. | L3 Apply | `CompTIA-Sec+` | Hardening |
| Layer 2 SVI `no switchport` Port | Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface. | L3 Apply | `CCNA` | Inter-VLAN |
| EtherChannel Load Balancing | Distributes flows across member links using deterministic hashes (e.g., `src-dst-ip` or `src-dst-mac`) preserving frame order. | L2 Understand | `CCNA` | EtherChannel |
| IEEE 802.1Q Tag Size & Placement | Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. | L1 Remember | `CCNA` | VLANs |
| Broadcast Domain vs Collision Domain | A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. | L2 Understand | `CCNA` | Switching |
| Native VLAN Security Best Practice | Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. | L2 Understand | `CCNA` | Security |
| Access Port vs Trunk Port | Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. | L1 Remember | `CCNA` | VLANs |
