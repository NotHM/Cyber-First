# Unit 07 Master Flashcard Deck (24 Cards) — Network Models, Physical Media, Ethernet Switching & ARP/ND

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 07` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | OSI 7 Layers (Bottom-Up) | 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application. | L1 Remember | `CCNA` | OSI Model |
| 2 | TCP/IP 4 Layers | Network Access, Internet, Transport, Application. | L1 Remember | `CCNA` | TCP/IP |
| 3 | Encapsulation vs De-encapsulation | Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7. | L2 Understand | `CCNA` | Models |
| 4 | Cat6/Cat6a UTP Max Distance | 100 meters (328 feet) maximum horizontal copper segment; vulnerable to EMI/crosstalk. | L1 Remember | `CCNA` | Physical Layer |
| 5 | Single-Mode (SMF) vs Multi-Mode Fiber (MMF) | SMF uses laser (yellow jacket, 10+ km WAN); MMF uses LED/VCSEL (aqua/orange, <= 550 m building/campus). | L2 Understand | `CCNA` | Fiber Optics |
| 6 | 48-Bit MAC Address Structure | 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. | L1 Remember | `CCNA` | Data Link |
| 7 | Broadcast MAC Address | `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port. | L1 Remember | `CCNA` | Ethernet |
| 8 | Switch CAM (MAC) Learning Rule | Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood. | L2 Understand | `CCNA` | Switching |
| 9 | Store-and-Forward vs Cut-Through | Store-and-Forward checks full FCS CRC trailer dropping corrupt frames; Cut-Through forwards faster without full error check. | L2 Understand | `CCNA` | Switching |
| 10 | Duplex Mismatch Symptom | One side full-duplex + other half-duplex triggers late collisions, FCS errors, and sluggish throughput. | L4 Analyze | `CCNA` | Troubleshooting |
| 11 | ARP (Address Resolution Protocol) | Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses. | L2 Understand | `CCNA` | Address Resolution |
| 12 | IPv6 Neighbor Discovery (ND) | Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms). | L2 Understand | `CCNA` | IPv6 ND |
| 13 | ARP Spoofing / Poisoning | Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM). | L4 Analyze | `CompTIA-Sec+` | L2 Threats |
| 14 | Star vs Mesh vs Spine-Leaf Topology | Star=central switch; Mesh=n(n-1)/2 redundant paths; Spine-Leaf=2-tier uniform-latency data center fabric. | L2 Understand | `CCNA` | Topologies |
| 15 | Full-Mesh Link Formula | `n * (n - 1) / 2` links for `n` interconnected nodes. | L3 Apply | `CCNA` | Topologies |
| 16 | Straight-Through vs Auto-MDIX | Auto-MDIX automatically senses TX/RX pairs on modern Gigabit Ethernet ports. | L1 Remember | `CCNA` | Cabling |
| 17 | CSMA/CD Role | Legacy half-duplex Ethernet collision detection; eliminated on modern full-duplex switched links. | L2 Understand | `CCNA` | Ethernet |
| 18 | Switch Initial Hardening Commands | `hostname`, `enable secret`, `service password-encryption`, `banner motd`, `transport input ssh`. | L3 Apply | `CCNA` | Switch Config |
| 19 | `enable secret` vs `enable password` | `enable secret` hashes privileged exec password (`type 5/8/9`); `enable password` stores plaintext/weak reversible. | L2 Understand | `CCNA` | IOS Security |
| 20 | Collision Domain vs Broadcast Domain | Each switch port is its own collision domain; routers terminate broadcast domains (unless VLANs split them). | L2 Understand | `CCNA` | Switching |
| 21 | Frame Check Sequence (FCS) | 4-byte CRC trailer in Ethernet frames detecting corrupted bits in transit. | L1 Remember | `CCNA` | Data Link |
| 22 | OUI (Organizationally Unique Identifier) | First 3 bytes (24 bits) of a MAC identifying hardware manufacturer (IEEE assigned). | L1 Remember | `CCNA` | MAC |
| 23 | Crosstalk vs EMI | Crosstalk is bleed between adjacent copper pairs (reduced by twisting); EMI comes from motors/fluorescent fixtures. | L2 Understand | `CompTIA-A+` | Physical Layer |
| 24 | WAN vs LAN vs MAN vs WLAN | LAN=local building, WLAN=wireless LAN, MAN=metro city, WAN=wide-area across cities/continents. | L1 Remember | `CCNA` | Network Types |
