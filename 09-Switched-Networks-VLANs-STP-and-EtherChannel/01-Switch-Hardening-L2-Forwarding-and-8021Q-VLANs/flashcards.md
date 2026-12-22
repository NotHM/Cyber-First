# Lesson 9.1 Flashcards — Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| IEEE 802.1Q Tag Size & Placement | Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. | L1 Remember | `CCNA` | VLANs |
| Broadcast Domain vs Collision Domain | A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. | L2 Understand | `CCNA` | Switching |
| Native VLAN Security Best Practice | Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. | L2 Understand | `CCNA` | Security |
| Access Port vs Trunk Port | Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. | L1 Remember | `CCNA` | VLANs |
| Voice VLAN (`mls qos` / LLDP-MED) | Permits one physical switchport to carry untagged PC data VLAN plus tagged VoIP frames cleanly. | L2 Understand | `CCNA` | VLANs |
| Disable DTP (`switchport nonegotiate`) | Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. | L3 Apply | `CCNA` | Security |
| Router-on-a-Stick (ROAS) | Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth. | L2 Understand | `CCNA` | Inter-VLAN |
| Layer 3 Switch SVI (`interface vlan X`) | Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable. | L2 Understand | `CCNA` | Inter-VLAN |
