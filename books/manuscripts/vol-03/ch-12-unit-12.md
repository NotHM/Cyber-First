# Chapter 12: Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** Cisco CCNA ENSA (U3–U14) -> CCNA 200-301 · ACLs, NAT/PAT, IPsec, QoS, SNMPv3/Syslog & REST SDN

## Opening Case & Architecture

An engineer adds `DENY attacker_ip 443` to the bottom of a border Extended ACL, unaware that line 1 already contains `PERMIT ANY -> Web_Subnet 443`—while internal core switches broadcast `SNMP public` read/write community strings across unsegmented links! Today you master top-down ACL logic and shadow detection, NAT/PAT overload, Site-to-Site IPsec VPNs, QoS DSCP marking, SNMPv3/Syslog telemetry, and declarative REST network automation.

:::meme
**Two Buttons / Brain Meme — ACL Placement & Order**  
- *Broken Approach:* Appending `deny ip host 198.51.100.99 any` BELOW `permit tcp any 10.60.1.0 0.0.0.255 eq 443`.  
- *Engineering Standard:* Placing specific `deny` rules FIRST (`top-down first-match`), remembering the invisible `implicit deny any`, and checking shadowed lines before push!
:::

## Lessons Overview

- **12.1 — DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT:** Filter border traffic accurately with ordered top-down ACLs, eliminate dead/shadowed rules, and multiplex private IPs via PAT.
- **12.2 — WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP):** Encrypt WAN tunnels via IKEv2/IPsec ESP, prioritize voice via QoS DSCP, and harden telemetry with NTP/Syslog/SNMPv3 authPriv.
- **12.3 — Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation:** Separate SDN control vs forwarding planes and automate multi-device configs safely with REST APIs and idempotent code.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Trace Extended ACL rule order: Rule 0=`PERMIT ANY -> 10.60.1.0/24:443`, Rule 1=`DENY 198.51.100.44 -> 10.60.1.0/24:443`. Packet from `198.51.100.44` to `10.60.1.10:443` is `________`.
2. Where do Standard ACLs (`src IP only`) go (`____________________`) vs. Extended ACLs (`______________________`)?
3. Which SNMP version provides BOTH authentication AND encryption (`authPriv`) instead of cleartext community strings? (`______`)
4. **Trace/Refactor:** Given a border NAT router translating internal hosts `192.168.10.x` behind ONE public IP `203.0.113.5`, explain how `PAT (NAT Overload)` tracks 500 concurrent browser sessions.
5. **Proof/Rationale:** Explain the difference between **IPsec ESP (Protocol 50)** vs **AH (Protocol 51)** and prove why modern site-to-site VPNs choose ESP Tunnel Mode across public ISPs.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Forgetting Implicit `deny any` at Bottom of ACL:** `access-list 101 permit tcp any host 10.60.1.10 eq 443  # nothing else!` — Every ACL ends with an invisible `deny ip any any`! Putting ONLY one permit rule blocks ALL other outbound/return/DNS traffic.
2. **Tier 2 — Shadowed Deny Rule Placed After Broad Permit:** `10 permit tcp any any eq 443
20 deny tcp host 203.0.113.8 any eq 443` — ACLs match strictly TOP-DOWN and stop on first hit; line 20 is dead code (`shadowed`), letting the attacker right through!
3. **Tier 3 — Deploying Cleartext SNMPv2c `public`/`private` in Production:** `snmp-server community private RW` — SNMPv2c sends community strings in plain cleartext and `RW` lets anyone who sniffs it overwrite router configs! Enforce `SNMPv3 authPriv`.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `ACL Top-Down First-Match & Implicit Deny` | Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom. | `CCNA` |
| `Standard vs Extended ACL Numbers & Logic` | Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source). | `CCNA` |
| `Shadowed ACL Rule Defect` | A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached. | `CompTIA-Sec+` |
| `Stateful Inspection vs Stateless ACL` | Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. | `CCNA` |
| `DMZ (Screened Subnet) Purpose` | Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. | `CompTIA-Sec+` |
| `Inside Local vs Inside Global NAT Address` | `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet. | `CCNA` |
| `PAT (NAT Overload)` | Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. | `CCNA` |
| `Static 1:1 NAT vs Dynamic NAT` | Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. | `CCNA` |
| `IPsec `ESP (Proto 50)` vs `AH (Proto 51)`` | ESP provides confidentiality (encryption) + integrity/auth; AH provides integrity/auth ONLY with NO encryption. | `CompTIA-Sec+` |
| `IPsec Tunnel Mode vs Transport Mode` | Tunnel Mode encrypts original IP header + wraps a new public IP header (gateway-to-gateway VPNs); Transport encrypts payload only (host-to-host). | `CCNA` |
| `IKEv2 (`UDP 500/4500`) Phase Role` | Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`). | `CCNA` |
| `QoS Marking (`DSCP EF 46`) & Queuing` | Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups. | `CCNA` |
| `Traffic Policing vs Shaping` | `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues. | `CCNA` |
| `Syslog Severity Levels (`0–7`)` | `0` Emergency (worst), `1` Alert, `2` Critical, `3` Error, `4` Warning, `5` Notice, `6` Informational, `7` Debug. | `CCNA` |
| `SNMPv3 `authPriv` Security Level` | Enforces BOTH SHA cryptographic message authentication AND AES payload encryption, replacing cleartext v1/v2c community strings. | `CompTIA-Sec+` |
| `NTP Importance in Forensics` | Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines. | `CompTIA-Sec+` |
| `NetFlow / IPFIX Telemetry` | Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture. | `Roadmap-Cyber` |
| `CDP vs LLDP` | CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports! | `CCNA` |
| `Spine-Leaf vs Three-Tier Design` | Three-Tier splits Core/Distribution/Access vertically; Data-Center Spine-Leaf meshes every Leaf to every Spine for uniform low-latency east-west hops. | `CCNA` |
| `SDN Separation of Planes` | Decouples distributed Packet-Forwarding (`Data Plane`) from centralized programmable logic (`Control Plane`). | `CCNA` |
| `REST API (`GET/POST/PUT/DELETE` + JSON)` | Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent. | `CCNA` |
| `Idempotency in Network Automation` | Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates. | `CCNA` |
| `MPLS & SD-WAN WAN Evolution` | MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G. | `CCNA` |
| `Standard `established` Keyword Defense` | Matches return TCP packets with ACK/RST bits set so stateless ACLs permit outbound user replies without opening inbound SYN ports. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 12 Chapter](../../../12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-12/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 12 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Trace Extended ACL rule order: Rule 0=`PERMIT ANY -> 10.60.1.0/24:443`, Rule 1=`DENY 198.51.100.44 -> 10.60.1.0/24:443`. Packet from `198.51.100.44` to `10.60.1.10:443` is `________`.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Forgetting Implicit `deny any` at Bottom of ACL` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `C` (L1, `CCNA`) — First-match execution makes ordering critical.
- **Q2:** `D` (L1, `CCNA`) — Extended adds protocol, destination IP, and ports.
- **Q3:** `C` (L1, `CCNA`) — Drops forbidden packets closest to entry.
- **Q4:** `C` (L1, `CCNA`) — Translates private IPs + ports onto shared public IPs.
- **Q5:** `B` (L1, `CompTIA-Sec+`) — Encapsulating Security Payload handles confidentiality + integrity.
- Full 50-question key: `12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/quizzes/unit-test-50-answer-key.md`.
:::
