# Lesson 8.5 Flashcards — Applied Cases (case1–case4) & Campus Network Design Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `nslookup` / `dig` Purpose | Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues. | L2 Understand | `Roadmap-Cyber` | Troubleshooting |
| `netstat -an` / `ss -tulpn` | Lists active listening TCP/UDP ports, connection states, and owning local processes. | L2 Understand | `Roadmap-Cyber` | Diagnostics |
| Secure vs Cleartext Port Pairs | Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP. | L2 Understand | `CompTIA-Sec+` | Hardening |
| RFC 5737 Documentation IPs | `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` reserved exclusively for safe lab docs/examples. | L1 Remember | `CCNA` | Addressing |
| RFC 1918 Private IPv4 Ranges | `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet). | L1 Remember | `CCNA` | IPv4 |
| APIPA Link-Local Range | `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply. | L1 Remember | `CCNA` | Troubleshooting |
| Loopback Address IPv4 & IPv6 | `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire. | L1 Remember | `CCNA` | Loopback |
| /26 Mask, Block Size & Usable Hosts | Mask `255.255.255.192`, block `64`, usable `62` (`64 - 2`). | L3 Apply | `CCNA` | Subnetting |
