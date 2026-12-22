# Lesson 12.5 Flashcards — Applied Cases (case1–case4) & Perimeter ACL/NAT/SDN Verifier Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| REST API (`GET/POST/PUT/DELETE` + JSON) | Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent. | L2 Understand | `CCNA` | Automation |
| Idempotency in Network Automation | Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates. | L2 Understand | `CCNA` | Automation |
| MPLS & SD-WAN WAN Evolution | MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G. | L2 Understand | `CCNA` | WAN |
| Standard `established` Keyword Defense | Matches return TCP packets with ACK/RST bits set so stateless ACLs permit outbound user replies without opening inbound SYN ports. | L3 Apply | `CCNA` | ACLs |
| ACL Top-Down First-Match & Implicit Deny | Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom. | L2 Understand | `CCNA` | ACLs |
| Standard vs Extended ACL Numbers & Logic | Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source). | L1 Remember | `CCNA` | ACLs |
| Shadowed ACL Rule Defect | A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached. | L4 Analyze | `CompTIA-Sec+` | ACLs |
| Stateful Inspection vs Stateless ACL | Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. | L2 Understand | `CCNA` | Firewalls |
