# Lesson 12.3 Flashcards — Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| IKEv2 (`UDP 500/4500`) Phase Role | Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`). | L2 Understand | `CCNA` | VPN |
| QoS Marking (`DSCP EF 46`) & Queuing | Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups. | L2 Understand | `CCNA` | QoS |
| Traffic Policing vs Shaping | `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues. | L2 Understand | `CCNA` | QoS |
| Syslog Severity Levels (`0–7`) | `0` Emergency (worst), `1` Alert, `2` Critical, `3` Error, `4` Warning, `5` Notice, `6` Informational, `7` Debug. | L1 Remember | `CCNA` | Telemetry |
| SNMPv3 `authPriv` Security Level | Enforces BOTH SHA cryptographic message authentication AND AES payload encryption, replacing cleartext v1/v2c community strings. | L3 Apply | `CompTIA-Sec+` | Telemetry |
| NTP Importance in Forensics | Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines. | L2 Understand | `CompTIA-Sec+` | Telemetry |
| NetFlow / IPFIX Telemetry | Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| CDP vs LLDP | CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports! | L1 Remember | `CCNA` | Management |
