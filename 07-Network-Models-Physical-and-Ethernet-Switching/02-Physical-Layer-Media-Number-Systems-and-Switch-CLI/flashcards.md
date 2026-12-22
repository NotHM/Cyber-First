# Lesson 7.2 Flashcards — Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| 48-Bit MAC Address Structure | 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. | L1 Remember | `CCNA` | Data Link |
| Broadcast MAC Address | `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port. | L1 Remember | `CCNA` | Ethernet |
| Switch CAM (MAC) Learning Rule | Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood. | L2 Understand | `CCNA` | Switching |
| Store-and-Forward vs Cut-Through | Store-and-Forward checks full FCS CRC trailer dropping corrupt frames; Cut-Through forwards faster without full error check. | L2 Understand | `CCNA` | Switching |
| Duplex Mismatch Symptom | One side full-duplex + other half-duplex triggers late collisions, FCS errors, and sluggish throughput. | L4 Analyze | `CCNA` | Troubleshooting |
| ARP (Address Resolution Protocol) | Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses. | L2 Understand | `CCNA` | Address Resolution |
| IPv6 Neighbor Discovery (ND) | Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms). | L2 Understand | `CCNA` | IPv6 ND |
| ARP Spoofing / Poisoning | Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM). | L4 Analyze | `CompTIA-Sec+` | L2 Threats |
