# Lesson 12.1 Flashcards — DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| ACL Top-Down First-Match & Implicit Deny | Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom. | L2 Understand | `CCNA` | ACLs |
| Standard vs Extended ACL Numbers & Logic | Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source). | L1 Remember | `CCNA` | ACLs |
| Shadowed ACL Rule Defect | A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached. | L4 Analyze | `CompTIA-Sec+` | ACLs |
| Stateful Inspection vs Stateless ACL | Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. | L2 Understand | `CCNA` | Firewalls |
| DMZ (Screened Subnet) Purpose | Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. | L2 Understand | `CompTIA-Sec+` | Architecture |
| Inside Local vs Inside Global NAT Address | `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet. | L1 Remember | `CCNA` | NAT |
| PAT (NAT Overload) | Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. | L2 Understand | `CCNA` | NAT |
| Static 1:1 NAT vs Dynamic NAT | Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. | L2 Understand | `CCNA` | NAT |
