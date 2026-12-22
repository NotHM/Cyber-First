# Unit 08 Master Flashcard Deck (24 Cards) — IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 08` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | RFC 1918 Private IPv4 Ranges | `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet). | L1 Remember | `CCNA` | IPv4 |
| 2 | APIPA Link-Local Range | `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply. | L1 Remember | `CCNA` | Troubleshooting |
| 3 | Loopback Address IPv4 & IPv6 | `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire. | L1 Remember | `CCNA` | Loopback |
| 4 | /26 Mask, Block Size & Usable Hosts | Mask `255.255.255.192`, block `64`, usable `62` (`64 - 2`). | L3 Apply | `CCNA` | Subnetting |
| 5 | VLSM Largest-First Rule | Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. | L2 Understand | `CCNA` | VLSM |
| 6 | Wildcard Mask Formula | Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | Subnetting |
| 7 | RFC 3021 `/31` Point-to-Point Links | Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`. | L2 Understand | `CCNA` | Subnetting |
| 8 | IPv6 Link-Local (`fe80::/10`) | Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. | L2 Understand | `CCNA` | IPv6 |
| 9 | IPv6 Global Unicast (`2000::/3`) vs ULA (`fc00::/7`) | Global Unicast routes publicly; Unique Local (`fd00::/8`) serves internal private sites. | L2 Understand | `CCNA` | IPv6 |
| 10 | IPv6 Shortening Rules | Drop leading zeros in each 16-bit hextet and replace ONE contiguous block of all-zero hextets with `::`. | L3 Apply | `CCNA` | IPv6 |
| 11 | TCP 3-Way Handshake | `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams. | L1 Remember | `CCNA` | Transport |
| 12 | TCP vs UDP Use Cases | TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP). | L2 Understand | `CCNA` | Transport |
| 13 | IANA Port Ranges (`0–65535`) | `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral. | L1 Remember | `CCNA` | Ports |
| 14 | Essential Well-Known Ports | `22` SSH/SFTP, `53` DNS, `67/68` DHCP, `80` HTTP, `123` NTP, `443` HTTPS. | L1 Remember | `CCNA` | Ports |
| 15 | Default Gateway Role | Local router IP (`0.0.0.0/0` fallback) handling packets destined outside the host's own subnet. | L2 Understand | `CCNA` | Routing |
| 16 | ICMP `ping` vs `traceroute` | `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop. | L2 Understand | `CCNA` | Diagnostics |
| 17 | IPv4 TTL / IPv6 Hop Limit | Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops. | L2 Understand | `CCNA` | Network Layer |
| 18 | DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`) | `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification. | L2 Understand | `CCNA` | Application Layer |
| 19 | NAS vs SAN Storage | NAS (Network-Attached Storage) serves file-level SMB/NFS shares; SAN provides block-level iSCSI/Fibre Channel LUNs. | L2 Understand | `Roadmap-Cyber` | Storage |
| 20 | DHCP vs Static IP | DHCP assigns dynamic leases (`IP/Mask/GW/DNS`); servers/routers use static/reserved IPs. | L1 Remember | `CCNA` | Application |
| 21 | `nslookup` / `dig` Purpose | Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues. | L2 Understand | `Roadmap-Cyber` | Troubleshooting |
| 22 | `netstat -an` / `ss -tulpn` | Lists active listening TCP/UDP ports, connection states, and owning local processes. | L2 Understand | `Roadmap-Cyber` | Diagnostics |
| 23 | Secure vs Cleartext Port Pairs | Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP. | L2 Understand | `CompTIA-Sec+` | Hardening |
| 24 | RFC 5737 Documentation IPs | `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` reserved exclusively for safe lab docs/examples. | L1 Remember | `CCNA` | Addressing |
