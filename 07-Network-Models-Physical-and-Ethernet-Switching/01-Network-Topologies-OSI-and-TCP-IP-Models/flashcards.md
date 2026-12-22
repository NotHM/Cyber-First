# Lesson 7.1 Flashcards — Network Topologies, Protocols & OSI vs TCP/IP Encapsulation

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OSI 7 Layers (Bottom-Up) | 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application. | L1 Remember | `CCNA` | OSI Model |
| TCP/IP 4 Layers | Network Access, Internet, Transport, Application. | L1 Remember | `CCNA` | TCP/IP |
| Encapsulation vs De-encapsulation | Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7. | L2 Understand | `CCNA` | Models |
| Cat6/Cat6a UTP Max Distance | 100 meters (328 feet) maximum horizontal copper segment; vulnerable to EMI/crosstalk. | L1 Remember | `CCNA` | Physical Layer |
| Single-Mode (SMF) vs Multi-Mode Fiber (MMF) | SMF uses laser (yellow jacket, 10+ km WAN); MMF uses LED/VCSEL (aqua/orange, <= 550 m building/campus). | L2 Understand | `CCNA` | Fiber Optics |
| 48-Bit MAC Address Structure | 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. | L1 Remember | `CCNA` | Data Link |
| Broadcast MAC Address | `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port. | L1 Remember | `CCNA` | Ethernet |
| Switch CAM (MAC) Learning Rule | Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood. | L2 Understand | `CCNA` | Switching |
