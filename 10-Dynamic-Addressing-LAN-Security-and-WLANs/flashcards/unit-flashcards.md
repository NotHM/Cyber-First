# Unit 10 Master Flashcard Deck (24 Cards) — Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 10` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | DHCPv4 DORA Sequence | Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. | L1 Remember | `CCNA` | DHCP |
| 2 | `ip helper-address` Purpose | Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. | L3 Apply | `CCNA` | DHCP |
| 3 | SLAAC (Stateless Address Autoconfig) | IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID. | L2 Understand | `CCNA` | IPv6 |
| 4 | Stateless vs Stateful DHCPv6 | Stateless (`A=1, O=1, M=0`) uses RA for IP + DHCPv6 for DNS only; Stateful (`A=0, M=1`) assigns IPv6 addresses via DHCPv6. | L2 Understand | `CCNA` | IPv6 |
| 5 | HSRP Active Election Rule | Highest priority (default 100) becomes Active router holding Virtual IP/MAC; highest IPv4 breaks ties. | L2 Understand | `CCNA` | FHRP |
| 6 | HSRP Preemption (`standby 1 preempt`) | Allows a recovered higher-priority router to reclaim the Active gateway role automatically. | L3 Apply | `CCNA` | FHRP |
| 7 | CAM Table Overflow Attack | Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| 8 | Switch Port Security (`max`, `sticky`) | Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs. | L3 Apply | `CCNA` | Security |
| 9 | Port Security Violation Modes | `shutdown` (err-disable + syslog, default), `restrict` (drop + syslog + counter), `protect` (silent drop). | L2 Understand | `CCNA` | Security |
| 10 | DHCP Starvation vs DHCP Spoofing | Starvation exhausts pool IPs via rotating fake client MACs; Spoofing replies first with an attacker's default gateway/DNS. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| 11 | DHCP Snooping Trust Boundary | Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`. | L3 Apply | `CCNA` | Security |
| 12 | Dynamic ARP Inspection (DAI) | Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table. | L2 Understand | `CCNA` | Security |
| 13 | Split-MAC CAPWAP Architecture | Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247. | L2 Understand | `CCNA` | WLAN |
| 14 | 2.4 GHz Non-Overlapping Channels | Channels `1`, `6`, and `11` (20 MHz wide) prevent co-channel overlap in North America. | L1 Remember | `CCNA` | WLAN |
| 15 | WPA3-Personal (`SAE` Dragonfly) | Simultaneous Authentication of Equals defeats offline dictionary capture attacks via forward-secret PAKE. | L2 Understand | `CompTIA-Sec+` | WLAN |
| 16 | WPA3-Enterprise (`802.1X` / RADIUS) | Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase. | L2 Understand | `CompTIA-Sec+` | WLAN |
| 17 | Protected Management Frames (`PMF / 802.11w`) | Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3). | L2 Understand | `CompTIA-Sec+` | WLAN |
| 18 | Evil Twin AP Attack | Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception. | L4 Analyze | `EC-Council-EHE` | WLAN Attacks |
| 19 | WPS PIN Vulnerability | Wi-Fi Protected Setup 8-digit PIN is split for independent validation, letting attackers crack passphrases offline/online rapidly. | L4 Analyze | `EC-Council-EHE` | WLAN |
| 20 | DAI Port Validation | Requires `ip dhcp snooping` enabled FIRST so switches have a trusted IP-MAC binding table to inspect ARP packets against. | L3 Apply | `CCNA` | Security |
| 21 | IPv6 Duplicate Address Detection (`DAD`) | Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions. | L2 Understand | `CCNA` | IPv6 |
| 22 | VRRP vs GLBP | VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways. | L1 Remember | `CCNA` | FHRP |
| 23 | Static DAI ARP ACLs | For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs. | L3 Apply | `CCNA` | Security |
| 24 | 2.4 GHz vs 5 GHz Tradeoff | 2.4 GHz penetrates walls farther with 3 clean channels; 5 GHz travels shorter distance with >20 non-overlapping fast channels. | L2 Understand | `CCNA` | WLAN |
