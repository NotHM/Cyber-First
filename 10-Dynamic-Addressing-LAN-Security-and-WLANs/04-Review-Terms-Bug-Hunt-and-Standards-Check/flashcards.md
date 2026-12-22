# Lesson 10.4 Flashcards — Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| WPA3-Enterprise (`802.1X` / RADIUS) | Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase. | L2 Understand | `CompTIA-Sec+` | WLAN |
| Protected Management Frames (`PMF / 802.11w`) | Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3). | L2 Understand | `CompTIA-Sec+` | WLAN |
| Evil Twin AP Attack | Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception. | L4 Analyze | `EC-Council-EHE` | WLAN Attacks |
| WPS PIN Vulnerability | Wi-Fi Protected Setup 8-digit PIN is split for independent validation, letting attackers crack passphrases offline/online rapidly. | L4 Analyze | `EC-Council-EHE` | WLAN |
| DAI Port Validation | Requires `ip dhcp snooping` enabled FIRST so switches have a trusted IP-MAC binding table to inspect ARP packets against. | L3 Apply | `CCNA` | Security |
| IPv6 Duplicate Address Detection (`DAD`) | Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions. | L2 Understand | `CCNA` | IPv6 |
| VRRP vs GLBP | VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways. | L1 Remember | `CCNA` | FHRP |
| Static DAI ARP ACLs | For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs. | L3 Apply | `CCNA` | Security |
