# Unit 10 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs.

---

**1.** `[L1 · CCNA]` What are the four DHCPv4 handshake messages in chronological order?

- **A.** Discover, Offer, Request, Acknowledge
- **B.** Query, Bind, Lease, Drop
- **C.** ACK, Request, Offer, Discover
- **D.** SYN, SYN-ACK, ACK, FIN

**2.** `[L1 · CCNA]` Which IOS command forwards client DHCP broadcasts across a router to central server `10.10.50.5`?

- **A.** ip default-gateway
- **B.** ip dhcp snooping trust
- **C.** switchport mode access
- **D.** ip helper-address 10.10.50.5

**3.** `[L1 · CCNA]` Which mechanism lets an IPv6 client generate its own address from a Router Advertisement without a DHCPv6 server?

- **A.** NAT
- **B.** ARP
- **C.** SLAAC
- **D.** PAgP

**4.** `[L1 · CCNA]` How does HSRP select the Active default gateway among routers on a shared subnet?

- **A.** Alphabetical name
- **B.** Lowest MAC
- **C.** Highest priority (highest IP breaks ties)
- **D.** Random timer

**5.** `[L2 · CompTIA-Sec+]` What attack fills a switch's MAC address table with thousands of fake source MACs to trigger hub-like flooding?

- **A.** DNS poisoning
- **B.** SQL injection
- **C.** CAM table overflow
- **D.** Heartbleed

**6.** `[L2 · CCNA]` On a switch with DHCP Snooping enabled, which ports MUST be marked `ip dhcp snooping trust`?

- **A.** Unused disabled ports
- **B.** Every student laptop jack
- **C.** Every wireless client
- **D.** Only uplinks leading toward legitimate DHCP servers/routers

**7.** `[L1 · CCNA]` Which switch defense drops forged ARP responses to stop man-in-the-middle LAN sniffing?

- **A.** Dynamic ARP Inspection (DAI)
- **B.** PortFast
- **C.** GLBP
- **D.** VTP

**8.** `[L1 · CCNA]` What are the three classic non-overlapping 20 MHz channels in the 2.4 GHz Wi-Fi band?

- **A.** 36, 40, 44
- **B.** 1, 6, 11
- **C.** 3, 7, 10
- **D.** 1, 2, 3

**9.** `[L1 · CompTIA-Sec+]` Which Wi-Fi security protocol replaces legacy PSK with SAE (`Dragonfly`) and mandates Management Frame Protection?

- **A.** WEP-128
- **B.** Open Hotspot
- **C.** WPA3
- **D.** WPA2-TKIP

**10.** `[L2 · CCNA]` What does CAPWAP tunnel between lightweight enterprise access points and a Wireless LAN Controller?

- **A.** SATA disk IO
- **B.** RS-232 serial
- **C.** Control/management traffic plus optional client wireless data frames
- **D.** Only SNMP traps

**11.** `[L2 · EC-Council-EHE]` Why disable WPS (`Wi-Fi Protected Setup`) on every wireless access point?

- **A.** 8-digit WPS PIN can be brute-forced cleanly to recover the Wi-Fi passphrase
- **B.** Stops WPA3
- **C.** Halves channel width
- **D.** Blocks IPv6

**12.** `[L1 · CCNA]` In Switch Port Security, which violation mode is DEFAULT and forces the interface into `err-disabled`?

- **A.** permit
- **B.** restrict
- **C.** protect
- **D.** shutdown

**13.** `[L2 · CCNA]` Which DHCPv6 configuration uses RA flags `A=1, O=1, M=0`?

- **A.** Disabled IPv6
- **B.** Stateless DHCPv6 (host generates IP via RA, queries DNS from DHCPv6)
- **C.** Stateful DHCPv6 only
- **D.** Pure SLAAC only

**14.** `[L1 · EC-Council-EHE]` What wireless attack broadcasts your company's exact SSID from a rogue laptop/AP near the building entrance?

- **A.** Evil Twin AP
- **B.** Zone Transfer
- **C.** Port Knocking
- **D.** Ping of Death

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L1 | `Cert: CCNA` | SRWE U7 | Client broadcasts Discover, server Offers, client Requests, server Acknowledges. |
| **Q2** | **D** | L1 | `Cert: CCNA` | SRWE U7 | `ip helper-address` relays UDP broadcasts to the DHCP server unicast IP. |
| **Q3** | **C** | L1 | `Cert: CCNA` | SRWE U8 | Stateless Address Autoconfiguration builds global IPv6 addresses from RA prefixes. |
| **Q4** | **C** | L1 | `Cert: CCNA` | SRWE U9 | Higher HSRP priority wins Active status. |
| **Q5** | **C** | L2 | `Cert: CompTIA-Sec+` | SRWE U10 | Switch Port Security stops CAM table overflow cleanly. |
| **Q6** | **D** | L2 | `Cert: CCNA` | SRWE U11 | Access ports stay untrusted so laptops cannot hand out rogue DHCP Offers. |
| **Q7** | **A** | L1 | `Cert: CCNA` | SRWE U11 | DAI cross-checks ARP packets against the DHCP Snooping binding database. |
| **Q8** | **B** | L1 | `Cert: CCNA` | SRWE U12 | Channels 1, 6, and 11 never overlap spectrum in 2.4 GHz. |
| **Q9** | **C** | L1 | `Cert: CompTIA-Sec+` | SRWE U12 | WPA3 defends against offline dictionary cracking and deauth spoofing. |
| **Q10** | **C** | L2 | `Cert: CCNA` | SRWE U12 | CAPWAP provides centralized AP management over UDP 5246/5247. |
| **Q11** | **A** | L2 | `Cert: EC-Council-EHE` | SRWE U13 | WPS leaks cryptographic splits allowing rapid online PIN recovery. |
| **Q12** | **D** | L1 | `Cert: CCNA` | SRWE U11 | `shutdown` immediately disables the port and increments security counters. |
| **Q13** | **B** | L2 | `Cert: CCNA` | SRWE U8 | O=1 Other flag directs clients to fetch DNS from DHCPv6. |
| **Q14** | **A** | L1 | `Cert: EC-Council-EHE` | SRWE U10 | Evil Twins impersonate trusted SSIDs to hijack user traffic. |
