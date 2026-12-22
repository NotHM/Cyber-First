# Unit 12 Master Flashcard Deck (24 Cards) — Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 12` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | ACL Top-Down First-Match & Implicit Deny | Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom. | L2 Understand | `CCNA` | ACLs |
| 2 | Standard vs Extended ACL Numbers & Logic | Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source). | L1 Remember | `CCNA` | ACLs |
| 3 | Shadowed ACL Rule Defect | A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached. | L4 Analyze | `CompTIA-Sec+` | ACLs |
| 4 | Stateful Inspection vs Stateless ACL | Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. | L2 Understand | `CCNA` | Firewalls |
| 5 | DMZ (Screened Subnet) Purpose | Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. | L2 Understand | `CompTIA-Sec+` | Architecture |
| 6 | Inside Local vs Inside Global NAT Address | `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet. | L1 Remember | `CCNA` | NAT |
| 7 | PAT (NAT Overload) | Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. | L2 Understand | `CCNA` | NAT |
| 8 | Static 1:1 NAT vs Dynamic NAT | Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. | L2 Understand | `CCNA` | NAT |
| 9 | IPsec `ESP (Proto 50)` vs `AH (Proto 51)` | ESP provides confidentiality (encryption) + integrity/auth; AH provides integrity/auth ONLY with NO encryption. | L1 Remember | `CompTIA-Sec+` | VPN |
| 10 | IPsec Tunnel Mode vs Transport Mode | Tunnel Mode encrypts original IP header + wraps a new public IP header (gateway-to-gateway VPNs); Transport encrypts payload only (host-to-host). | L2 Understand | `CCNA` | VPN |
| 11 | IKEv2 (`UDP 500/4500`) Phase Role | Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`). | L2 Understand | `CCNA` | VPN |
| 12 | QoS Marking (`DSCP EF 46`) & Queuing | Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups. | L2 Understand | `CCNA` | QoS |
| 13 | Traffic Policing vs Shaping | `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues. | L2 Understand | `CCNA` | QoS |
| 14 | Syslog Severity Levels (`0–7`) | `0` Emergency (worst), `1` Alert, `2` Critical, `3` Error, `4` Warning, `5` Notice, `6` Informational, `7` Debug. | L1 Remember | `CCNA` | Telemetry |
| 15 | SNMPv3 `authPriv` Security Level | Enforces BOTH SHA cryptographic message authentication AND AES payload encryption, replacing cleartext v1/v2c community strings. | L3 Apply | `CompTIA-Sec+` | Telemetry |
| 16 | NTP Importance in Forensics | Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines. | L2 Understand | `CompTIA-Sec+` | Telemetry |
| 17 | NetFlow / IPFIX Telemetry | Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| 18 | CDP vs LLDP | CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports! | L1 Remember | `CCNA` | Management |
| 19 | Spine-Leaf vs Three-Tier Design | Three-Tier splits Core/Distribution/Access vertically; Data-Center Spine-Leaf meshes every Leaf to every Spine for uniform low-latency east-west hops. | L2 Understand | `CCNA` | Design |
| 20 | SDN Separation of Planes | Decouples distributed Packet-Forwarding (`Data Plane`) from centralized programmable logic (`Control Plane`). | L2 Understand | `CCNA` | SDN |
| 21 | REST API (`GET/POST/PUT/DELETE` + JSON) | Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent. | L2 Understand | `CCNA` | Automation |
| 22 | Idempotency in Network Automation | Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates. | L2 Understand | `CCNA` | Automation |
| 23 | MPLS & SD-WAN WAN Evolution | MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G. | L2 Understand | `CCNA` | WAN |
| 24 | Standard `established` Keyword Defense | Matches return TCP packets with ACK/RST bits set so stateless ACLs permit outbound user replies without opening inbound SYN ports. | L3 Apply | `CCNA` | ACLs |
