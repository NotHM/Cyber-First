# Lesson 8.1 Flashcards — IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| RFC 1918 Private IPv4 Ranges | `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet). | L1 Remember | `CCNA` | IPv4 |
| APIPA Link-Local Range | `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply. | L1 Remember | `CCNA` | Troubleshooting |
| Loopback Address IPv4 & IPv6 | `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire. | L1 Remember | `CCNA` | Loopback |
| /26 Mask, Block Size & Usable Hosts | Mask `255.255.255.192`, block `64`, usable `62` (`64 - 2`). | L3 Apply | `CCNA` | Subnetting |
| VLSM Largest-First Rule | Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. | L2 Understand | `CCNA` | VLSM |
| Wildcard Mask Formula | Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | Subnetting |
| RFC 3021 `/31` Point-to-Point Links | Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`. | L2 Understand | `CCNA` | Subnetting |
| IPv6 Link-Local (`fe80::/10`) | Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. | L2 Understand | `CCNA` | IPv6 |
