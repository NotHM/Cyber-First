# Lesson 8.4 Flashcards — Unit 08 Review, Vocabulary Terms, Bug Hunt & CCNA ITN Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| ICMP `ping` vs `traceroute` | `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop. | L2 Understand | `CCNA` | Diagnostics |
| IPv4 TTL / IPv6 Hop Limit | Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops. | L2 Understand | `CCNA` | Network Layer |
| DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`) | `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification. | L2 Understand | `CCNA` | Application Layer |
| NAS vs SAN Storage | NAS (Network-Attached Storage) serves file-level SMB/NFS shares; SAN provides block-level iSCSI/Fibre Channel LUNs. | L2 Understand | `Roadmap-Cyber` | Storage |
| DHCP vs Static IP | DHCP assigns dynamic leases (`IP/Mask/GW/DNS`); servers/routers use static/reserved IPs. | L1 Remember | `CCNA` | Application |
| `nslookup` / `dig` Purpose | Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues. | L2 Understand | `Roadmap-Cyber` | Troubleshooting |
| `netstat -an` / `ss -tulpn` | Lists active listening TCP/UDP ports, connection states, and owning local processes. | L2 Understand | `Roadmap-Cyber` | Diagnostics |
| Secure vs Cleartext Port Pairs | Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP. | L2 Understand | `CompTIA-Sec+` | Hardening |
