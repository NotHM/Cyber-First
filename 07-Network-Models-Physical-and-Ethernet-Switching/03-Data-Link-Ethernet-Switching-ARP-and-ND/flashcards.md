# Lesson 7.3 Flashcards — Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| ARP (Address Resolution Protocol) | Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses. | L2 Understand | `CCNA` | Address Resolution |
| IPv6 Neighbor Discovery (ND) | Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms). | L2 Understand | `CCNA` | IPv6 ND |
| ARP Spoofing / Poisoning | Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM). | L4 Analyze | `CompTIA-Sec+` | L2 Threats |
| Star vs Mesh vs Spine-Leaf Topology | Star=central switch; Mesh=n(n-1)/2 redundant paths; Spine-Leaf=2-tier uniform-latency data center fabric. | L2 Understand | `CCNA` | Topologies |
| Full-Mesh Link Formula | `n * (n - 1) / 2` links for `n` interconnected nodes. | L3 Apply | `CCNA` | Topologies |
| Straight-Through vs Auto-MDIX | Auto-MDIX automatically senses TX/RX pairs on modern Gigabit Ethernet ports. | L1 Remember | `CCNA` | Cabling |
| CSMA/CD Role | Legacy half-duplex Ethernet collision detection; eliminated on modern full-duplex switched links. | L2 Understand | `CCNA` | Ethernet |
| Switch Initial Hardening Commands | `hostname`, `enable secret`, `service password-encryption`, `banner motd`, `transport input ssh`. | L3 Apply | `CCNA` | Switch Config |
