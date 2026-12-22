# Lesson 12.2 Flashcards — WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Inside Local vs Inside Global NAT Address | `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet. | L1 Remember | `CCNA` | NAT |
| PAT (NAT Overload) | Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. | L2 Understand | `CCNA` | NAT |
| Static 1:1 NAT vs Dynamic NAT | Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. | L2 Understand | `CCNA` | NAT |
| IPsec `ESP (Proto 50)` vs `AH (Proto 51)` | ESP provides confidentiality (encryption) + integrity/auth; AH provides integrity/auth ONLY with NO encryption. | L1 Remember | `CompTIA-Sec+` | VPN |
| IPsec Tunnel Mode vs Transport Mode | Tunnel Mode encrypts original IP header + wraps a new public IP header (gateway-to-gateway VPNs); Transport encrypts payload only (host-to-host). | L2 Understand | `CCNA` | VPN |
| IKEv2 (`UDP 500/4500`) Phase Role | Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`). | L2 Understand | `CCNA` | VPN |
| QoS Marking (`DSCP EF 46`) & Queuing | Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups. | L2 Understand | `CCNA` | QoS |
| Traffic Policing vs Shaping | `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues. | L2 Understand | `CCNA` | QoS |
