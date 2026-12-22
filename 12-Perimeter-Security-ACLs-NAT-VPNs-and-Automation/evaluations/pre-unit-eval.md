# Unit 12 Pre-Unit Baseline Diagnostic (Zero Spoilers)

> **Purpose:** Establish your Day 1 baseline before instruction begins so your growth (Hake's normalized gain `<g>`) can be measured accurately.

Answer cleanly on paper or turn-in sheet without guessing tools:

**1.** Where are Standard IPv4 ACLs (filtering Source IP ONLY) typically placed?
- A. Closest to the source
- B. Closest to the destination
- C. Only on Wi-Fi APs
- D. Inside CAM tables

**2.** What invisible line resides at the very bottom of every Cisco ACL?
- A. permit ip any any
- B. deny ip any any (implicit deny)
- C. clear counters
- D. nat overload

**3.** Why place Extended ACLs as close to the packet SOURCE as possible?
- A. Drops unwanted flows right at entry saving WAN and CPU bandwidth
- B. Extended ACLs lack port filters
- C. Source routers lack RAM
- D. Destination lacks IPs

**4.** Which NAT variant lets 200 internal RFC1918 clients share ONE public IPv4 address using unique TCP/UDP ports?
- A. Static 1:1 NAT
- B. PAT (NAT Overload)
- C. Loopback NAT
- D. Broadcast NAT

**5.** Which IPsec protocol encrypts payload confidentiality (`IP Protocol 50`), unlike AH (`Protocol 51`)?
- A. GRE
- B. ESP (Encapsulating Security Payload)
- C. ICMP
- D. CDP

**6.** Which SNMPv3 security level provides BOTH authentication AND AES encryption?
- A. noAuthNoPriv
- B. authNoPriv
- C. authPriv
- D. community public

**7. Confidence Self-Check (`1–5`):** Rate your readiness on Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation: `[ 1 | 2 | 3 | 4 | 5 ]`
