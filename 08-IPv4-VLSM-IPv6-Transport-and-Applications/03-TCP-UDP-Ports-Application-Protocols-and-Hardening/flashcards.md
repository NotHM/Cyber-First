# Lesson 8.3 Flashcards — TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| TCP 3-Way Handshake | `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams. | L1 Remember | `CCNA` | Transport |
| TCP vs UDP Use Cases | TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP). | L2 Understand | `CCNA` | Transport |
| IANA Port Ranges (`0–65535`) | `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral. | L1 Remember | `CCNA` | Ports |
| Essential Well-Known Ports | `22` SSH/SFTP, `53` DNS, `67/68` DHCP, `80` HTTP, `123` NTP, `443` HTTPS. | L1 Remember | `CCNA` | Ports |
| Default Gateway Role | Local router IP (`0.0.0.0/0` fallback) handling packets destined outside the host's own subnet. | L2 Understand | `CCNA` | Routing |
| ICMP `ping` vs `traceroute` | `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop. | L2 Understand | `CCNA` | Diagnostics |
| IPv4 TTL / IPv6 Hop Limit | Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops. | L2 Understand | `CCNA` | Network Layer |
| DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`) | `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification. | L2 Understand | `CCNA` | Application Layer |
