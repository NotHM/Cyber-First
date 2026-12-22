# Lesson 12.4 Flashcards — Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| NTP Importance in Forensics | Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines. | L2 Understand | `CompTIA-Sec+` | Telemetry |
| NetFlow / IPFIX Telemetry | Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| CDP vs LLDP | CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports! | L1 Remember | `CCNA` | Management |
| Spine-Leaf vs Three-Tier Design | Three-Tier splits Core/Distribution/Access vertically; Data-Center Spine-Leaf meshes every Leaf to every Spine for uniform low-latency east-west hops. | L2 Understand | `CCNA` | Design |
| SDN Separation of Planes | Decouples distributed Packet-Forwarding (`Data Plane`) from centralized programmable logic (`Control Plane`). | L2 Understand | `CCNA` | SDN |
| REST API (`GET/POST/PUT/DELETE` + JSON) | Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent. | L2 Understand | `CCNA` | Automation |
| Idempotency in Network Automation | Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates. | L2 Understand | `CCNA` | Automation |
| MPLS & SD-WAN WAN Evolution | MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G. | L2 Understand | `CCNA` | WAN |
