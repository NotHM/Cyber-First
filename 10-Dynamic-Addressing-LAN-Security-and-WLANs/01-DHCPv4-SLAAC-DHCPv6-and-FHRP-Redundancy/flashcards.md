# Lesson 10.1 Flashcards — DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| DHCPv4 DORA Sequence | Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. | L1 Remember | `CCNA` | DHCP |
| `ip helper-address` Purpose | Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. | L3 Apply | `CCNA` | DHCP |
| SLAAC (Stateless Address Autoconfig) | IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID. | L2 Understand | `CCNA` | IPv6 |
| Stateless vs Stateful DHCPv6 | Stateless (`A=1, O=1, M=0`) uses RA for IP + DHCPv6 for DNS only; Stateful (`A=0, M=1`) assigns IPv6 addresses via DHCPv6. | L2 Understand | `CCNA` | IPv6 |
| HSRP Active Election Rule | Highest priority (default 100) becomes Active router holding Virtual IP/MAC; highest IPv4 breaks ties. | L2 Understand | `CCNA` | FHRP |
| HSRP Preemption (`standby 1 preempt`) | Allows a recovered higher-priority router to reclaim the Active gateway role automatically. | L3 Apply | `CCNA` | FHRP |
| CAM Table Overflow Attack | Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| Switch Port Security (`max`, `sticky`) | Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs. | L3 Apply | `CCNA` | Security |
