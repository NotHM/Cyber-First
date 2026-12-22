# Lesson 10.2 Flashcards — LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| HSRP Preemption (`standby 1 preempt`) | Allows a recovered higher-priority router to reclaim the Active gateway role automatically. | L3 Apply | `CCNA` | FHRP |
| CAM Table Overflow Attack | Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| Switch Port Security (`max`, `sticky`) | Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs. | L3 Apply | `CCNA` | Security |
| Port Security Violation Modes | `shutdown` (err-disable + syslog, default), `restrict` (drop + syslog + counter), `protect` (silent drop). | L2 Understand | `CCNA` | Security |
| DHCP Starvation vs DHCP Spoofing | Starvation exhausts pool IPs via rotating fake client MACs; Spoofing replies first with an attacker's default gateway/DNS. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| DHCP Snooping Trust Boundary | Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`. | L3 Apply | `CCNA` | Security |
| Dynamic ARP Inspection (DAI) | Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table. | L2 Understand | `CCNA` | Security |
| Split-MAC CAPWAP Architecture | Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247. | L2 Understand | `CCNA` | WLAN |
