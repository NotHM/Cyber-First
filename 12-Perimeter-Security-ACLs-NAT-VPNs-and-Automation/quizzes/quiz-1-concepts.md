# Unit 12 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation.

---

**1.** `[L1 · CCNA]` Where are Standard IPv4 ACLs (filtering Source IP ONLY) typically placed?

- **A.** Only on Wi-Fi APs
- **B.** Closest to the source
- **C.** Closest to the destination
- **D.** Inside CAM tables

**2.** `[L1 · CCNA]` What invisible line resides at the very bottom of every Cisco ACL?

- **A.** permit ip any any
- **B.** deny ip any any (implicit deny)
- **C.** nat overload
- **D.** clear counters

**3.** `[L2 · CCNA]` Why place Extended ACLs as close to the packet SOURCE as possible?

- **A.** Source routers lack RAM
- **B.** Drops unwanted flows right at entry saving WAN and CPU bandwidth
- **C.** Destination lacks IPs
- **D.** Extended ACLs lack port filters

**4.** `[L1 · CCNA]` Which NAT variant lets 200 internal RFC1918 clients share ONE public IPv4 address using unique TCP/UDP ports?

- **A.** Loopback NAT
- **B.** Broadcast NAT
- **C.** PAT (NAT Overload)
- **D.** Static 1:1 NAT

**5.** `[L1 · CompTIA-Sec+]` Which IPsec protocol encrypts payload confidentiality (`IP Protocol 50`), unlike AH (`Protocol 51`)?

- **A.** CDP
- **B.** ICMP
- **C.** GRE
- **D.** ESP (Encapsulating Security Payload)

**6.** `[L1 · CompTIA-Sec+]` Which SNMPv3 security level provides BOTH authentication AND AES encryption?

- **A.** authPriv
- **B.** authNoPriv
- **C.** community public
- **D.** noAuthNoPriv

**7.** `[L1 · CCNA]` What does SDN move out of individual router CPUs into a centralized software controller?

- **A.** Patch panels
- **B.** Power supplies
- **C.** The Control Plane
- **D.** Physical RJ-45 jacks

**8.** `[L2 · CCNA]` Which QoS action drops excess bursts immediately instead of queueing/delaying them cleanly?

- **A.** Shaping
- **B.** Policing
- **C.** DSCP Trust
- **D.** LLQ VoIP

**9.** `[L1 · CCNA]` Which protocol synchronizes exact log timestamps across routers, firewalls, and SIEM servers?

- **A.** NTP (UDP 123)
- **B.** SNMP
- **C.** FTP
- **D.** LLDP

**10.** `[L1 · CCNA]` Which REST HTTP method retrieves current VLAN/interface state from an SDN controller without modifying config?

- **A.** POST
- **B.** DELETE
- **C.** GET
- **D.** PATCH

**11.** `[L2 · CompTIA-Sec+]` Why disable `CDP` and `LLDP` on ISP-facing untrusted router interfaces?

- **A.** Stops IPv4 routing
- **B.** Halves Mbps
- **C.** CDP/LLDP broadcast OS version, device model & mgmt IP to neighbors!
- **D.** Breaks SSH

**12.** `[L1 · CCNA]` In NAT terminology, what is the `Inside Global` address?

- **A.** Switch loopback
- **B.** ISP DNS IP
- **C.** Private laptop IP `192.168.1.5`
- **D.** Public routable IP representing the internal host on the internet

**13.** `[L2 · CCNA]` Which IPsec mode wraps encrypted packets inside a brand-new public IP header for gateway-to-gateway branch VPNs?

- **A.** Transport mode
- **B.** Promiscuous mode
- **C.** Monitor mode
- **D.** Tunnel mode

**14.** `[L1 · CCNA]` In Syslog severity levels (`0–7`), which numeric level indicates the MOST critical emergency?

- **A.** 3 (Error)
- **B.** 6 (Info)
- **C.** 0 (Emergency)
- **D.** 7 (Debug)

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CCNA` | ENSA U5 | Placing Standard ACLs near source would block all destinations prematurely. |
| **Q2** | **B** | L1 | `Cert: CCNA` | ENSA U4 | Packets failing all explicit lines are silently dropped. |
| **Q3** | **B** | L2 | `Cert: CCNA` | ENSA U5 | Drops forbidden TCP/UDP flows early cleanly. |
| **Q4** | **C** | L1 | `Cert: CCNA` | ENSA U6 | Port Address Translation tracks sessions by translated L4 port numbers. |
| **Q5** | **D** | L1 | `Cert: CompTIA-Sec+` | ENSA U8 | AH authenticates integrity ONLY; ESP adds AES encryption. |
| **Q6** | **A** | L1 | `Cert: CompTIA-Sec+` | ENSA U10 | Avoid cleartext SNMPv1/v2c completely in production. |
| **Q7** | **C** | L1 | `Cert: CCNA` | ENSA U14 | Routers retain hardware Data Plane forwarding while SDN centralizes Control Plane policy. |
| **Q8** | **B** | L2 | `Cert: CCNA` | ENSA U9 | Policing drops/re-marks spikes; Shaping buffers outbound bursts. |
| **Q9** | **A** | L1 | `Cert: CCNA` | ENSA U10 | Uniform NTP clocks are vital for DFIR correlation. |
| **Q10** | **C** | L1 | `Cert: CCNA` | ENSA U14 | `GET` performs read-only API queries. |
| **Q11** | **C** | L2 | `Cert: CompTIA-Sec+` | ENSA U10 | Prevents passive OS/model reconnaissance on external ports. |
| **Q12** | **D** | L1 | `Cert: CCNA` | ENSA U6 | Inside Global translates internal private IPs into public space. |
| **Q13** | **D** | L2 | `Cert: CCNA` | ENSA U8 | Tunnel mode hides internal private IP headers across the internet. |
| **Q14** | **C** | L1 | `Cert: CCNA` | ENSA U10 | Lower Syslog numbers mean higher severity (`0` worst). |
