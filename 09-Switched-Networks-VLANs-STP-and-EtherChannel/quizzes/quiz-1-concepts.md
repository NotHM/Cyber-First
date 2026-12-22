# Unit 09 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel.

---

**1.** `[L1 · CCNA]` How many bytes does an IEEE 802.1Q VLAN tag add to an Ethernet frame?

- **A.** 16 bytes
- **B.** 2 bytes
- **C.** 8 bytes
- **D.** 4 bytes

**2.** `[L1 · CCNA]` Which protocol enables dynamic open-standard link aggregation up to 8 active ports?

- **A.** LACP (802.3ad)
- **B.** HSRP
- **C.** CDP
- **D.** VTP

**3.** `[L1 · CCNA]` What does STP elect using the lowest Bridge ID (Priority + MAC)?

- **A.** Default Gateway
- **B.** Designated VLAN
- **C.** DHCP Server
- **D.** Root Bridge

**4.** `[L1 · CCNA]` Which command prevents a switch port from negotiating a trunk via DTP?

- **A.** switchport mode dynamic
- **B.** spanning-tree portfast
- **C.** ip routing
- **D.** switchport nonegotiate

**5.** `[L2 · CCNA]` Why do switching loops without STP crash a LAN so rapidly?

- **A.** MAC addresses expire in 1 second
- **B.** Switches double IP packets
- **C.** Ethernet L2 frames have no TTL field to expire circulating broadcasts
- **D.** TCP disables sequence numbers

**6.** `[L1 · CCNA]` Which inter-VLAN method routes traffic internally inside a Layer 3 switch ASIC?

- **A.** ARP proxy
- **B.** Hub repeater
- **C.** Switched Virtual Interface (SVI)
- **D.** Router-on-a-Stick

**7.** `[L1 · CCNA]` Which STP feature immediately places an edge workstation port into Forwarding state?

- **A.** PortFast
- **B.** Root Guard
- **C.** BPDU Guard
- **D.** Loop Guard

**8.** `[L2 · CCNA]` What does BPDU Guard do if someone plugs a rogue switch into a PortFast access port?

- **A.** Copies VLAN 99
- **B.** Elects rogue switch as Root
- **C.** Enables LACP
- **D.** Transitions port to err-disabled blocking state

**9.** `[L1 · CCNA]` How do you configure an LACP EtherChannel that initiates negotiation across multi-vendor switches?

- **A.** mode passive
- **B.** mode active
- **C.** mode desirable
- **D.** mode on

**10.** `[L2 · CompTIA-Sec+]` Why should unused native traffic never share VLAN 1 on enterprise 802.1Q trunks?

- **A.** VLAN 1 supports 10Mbps only
- **B.** VLAN 1 blocks ARP
- **C.** Default VLAN 1 increases exposure to double-tagging and management leakage
- **D.** Switches cannot tag VLAN 1

**11.** `[L2 · CCNA]` What happens when Switch A uses Native VLAN 99 and Switch B uses Native VLAN 1 on a trunk?

- **A.** Untagged VLAN 99 frames bleed directly into VLAN 1 on Switch B
- **B.** EtherChannel speeds double
- **C.** Faster convergence
- **D.** TCP encrypts frames

**12.** `[L1 · CCNA]` Which Cisco IOS command enables Layer 3 routing globally on a multilayer switch?

- **A.** switchport mode trunk
- **B.** enable secret
- **C.** ip routing
- **D.** no shutdown

**13.** `[L1 · CCNA]` What default STP Bridge Priority does every unconfigured Cisco switch ship with (before Ext Sys ID)?

- **A.** 32768
- **B.** 16384
- **C.** 4096
- **D.** 65535

**14.** `[L2 · CCNA]` How do switches decide which port receives a frame when the destination MAC is unknown unicast?

- **A.** Floods out all ports in that same VLAN except the incoming port
- **B.** Drops the frame
- **C.** Broadcasts across every VLAN
- **D.** Sends ICMP error

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | SRWE U3 | 802.1Q inserts 4 bytes (TPID + TCI with 12-bit VID). |
| **Q2** | **A** | L1 | `Cert: CCNA` | SRWE U6 | LACP is the IEEE 802.3ad open link aggregation standard. |
| **Q3** | **D** | L1 | `Cert: CCNA` | SRWE U5 | Lowest BID wins Root Bridge election across the L2 topology. |
| **Q4** | **D** | L1 | `Cert: CCNA` | SRWE U3 | Setting access mode plus `nonegotiate` stops DTP trunk negotiation. |
| **Q5** | **C** | L2 | `Cert: CCNA` | SRWE U5 | Without an L3 TTL decrement, broadcast storms loop infinitely at wire speed. |
| **Q6** | **C** | L1 | `Cert: CCNA` | SRWE U4 | SVIs leverage internal ASIC routing at wire speed. |
| **Q7** | **A** | L1 | `Cert: CCNA` | SRWE U5 | PortFast bypasses 30-second Listening/Learning delays on access ports. |
| **Q8** | **D** | L2 | `Cert: CCNA` | SRWE U5 | BPDU Guard protects topology integrity by shutting down unauthorized switches. |
| **Q9** | **B** | L1 | `Cert: CCNA` | SRWE U6 | LACP `active` actively sends LACP PDUs. |
| **Q10** | **C** | L2 | `Cert: CompTIA-Sec+` | SRWE U3 | Dedicated unused Native VLANs contain double-tagging attacks. |
| **Q11** | **A** | L2 | `Cert: CCNA` | SRWE U3 | Native VLAN mismatch bridges two distinct security zones. |
| **Q12** | **C** | L1 | `Cert: CCNA` | SRWE U4 | `ip routing` activates the L3 routing engine on Catalyst MLS switches. |
| **Q13** | **A** | L1 | `Cert: CCNA` | SRWE U5 | Default STP priority is 32768 + VLAN ID. |
| **Q14** | **A** | L2 | `Cert: CCNA` | SRWE U2 | Unknown unicast stays scoped within the ingress VLAN. |
