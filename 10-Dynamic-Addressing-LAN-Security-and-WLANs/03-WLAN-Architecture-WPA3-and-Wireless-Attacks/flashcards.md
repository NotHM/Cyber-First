# Lesson 10.3 Flashcards — WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| DHCP Snooping Trust Boundary | Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`. | L3 Apply | `CCNA` | Security |
| Dynamic ARP Inspection (DAI) | Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table. | L2 Understand | `CCNA` | Security |
| Split-MAC CAPWAP Architecture | Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247. | L2 Understand | `CCNA` | WLAN |
| 2.4 GHz Non-Overlapping Channels | Channels `1`, `6`, and `11` (20 MHz wide) prevent co-channel overlap in North America. | L1 Remember | `CCNA` | WLAN |
| WPA3-Personal (`SAE` Dragonfly) | Simultaneous Authentication of Equals defeats offline dictionary capture attacks via forward-secret PAKE. | L2 Understand | `CompTIA-Sec+` | WLAN |
| WPA3-Enterprise (`802.1X` / RADIUS) | Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase. | L2 Understand | `CompTIA-Sec+` | WLAN |
| Protected Management Frames (`PMF / 802.11w`) | Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3). | L2 Understand | `CompTIA-Sec+` | WLAN |
| Evil Twin AP Attack | Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception. | L4 Analyze | `EC-Council-EHE` | WLAN Attacks |
