# Lesson 10.5 Flashcards — Applied Cases (case1–case4) & Campus LAN/WLAN Posture Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| IPv6 Duplicate Address Detection (`DAD`) | Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions. | L2 Understand | `CCNA` | IPv6 |
| VRRP vs GLBP | VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways. | L1 Remember | `CCNA` | FHRP |
| Static DAI ARP ACLs | For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs. | L3 Apply | `CCNA` | Security |
| 2.4 GHz vs 5 GHz Tradeoff | 2.4 GHz penetrates walls farther with 3 clean channels; 5 GHz travels shorter distance with >20 non-overlapping fast channels. | L2 Understand | `CCNA` | WLAN |
| DHCPv4 DORA Sequence | Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. | L1 Remember | `CCNA` | DHCP |
| `ip helper-address` Purpose | Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. | L3 Apply | `CCNA` | DHCP |
| SLAAC (Stateless Address Autoconfig) | IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID. | L2 Understand | `CCNA` | IPv6 |
| Stateless vs Stateful DHCPv6 | Stateless (`A=1, O=1, M=0`) uses RA for IP + DHCPv6 for DNS only; Stateful (`A=0, M=1`) assigns IPv6 addresses via DHCPv6. | L2 Understand | `CCNA` | IPv6 |
