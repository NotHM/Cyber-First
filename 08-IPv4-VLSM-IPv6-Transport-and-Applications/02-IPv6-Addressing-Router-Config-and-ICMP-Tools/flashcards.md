# Lesson 8.2 Flashcards — IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Wildcard Mask Formula | Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | Subnetting |
| RFC 3021 `/31` Point-to-Point Links | Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`. | L2 Understand | `CCNA` | Subnetting |
| IPv6 Link-Local (`fe80::/10`) | Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. | L2 Understand | `CCNA` | IPv6 |
| IPv6 Global Unicast (`2000::/3`) vs ULA (`fc00::/7`) | Global Unicast routes publicly; Unique Local (`fd00::/8`) serves internal private sites. | L2 Understand | `CCNA` | IPv6 |
| IPv6 Shortening Rules | Drop leading zeros in each 16-bit hextet and replace ONE contiguous block of all-zero hextets with `::`. | L3 Apply | `CCNA` | IPv6 |
| TCP 3-Way Handshake | `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams. | L1 Remember | `CCNA` | Transport |
| TCP vs UDP Use Cases | TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP). | L2 Understand | `CCNA` | Transport |
| IANA Port Ranges (`0–65535`) | `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral. | L1 Remember | `CCNA` | Ports |
