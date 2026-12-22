# Unit 07 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Network Models, Physical Media, Ethernet Switching & ARP/ND.

---

**1.** `[L1 · CCNA]` Which OSI layer wraps packets into Ethernet Frames with MAC addresses?

- **A.** Layer 4 Transport
- **B.** Layer 1 Physical
- **C.** Layer 3 Network
- **D.** Layer 2 Data Link

**2.** `[L1 · CCNA]` What is the PDU name at OSI Layer 3 (Network)?

- **A.** Packet
- **B.** Bits
- **C.** Frame
- **D.** Segment

**3.** `[L1 · CCNA]` How many bits are in an IEEE 802.3 Ethernet MAC address?

- **A.** 128 bits
- **B.** 64 bits
- **C.** 32 bits
- **D.** 48 bits

**4.** `[L1 · CCNA]` What is the maximum standard cable length for Cat6/Cat6a UTP copper?

- **A.** 10 km
- **B.** 100 m
- **C.** 50 m
- **D.** 550 m

**5.** `[L1 · CCNA]` Which fiber type uses precision lasers for multi-kilometer WAN backbones?

- **A.** Single-Mode Fiber
- **B.** Coax RG-6
- **C.** Multi-Mode Fiber
- **D.** Cat5e UTP

**6.** `[L2 · CCNA]` How does an Ethernet switch learn which port a host sits on?

- **A.** Inspects Source MAC of incoming frames
- **B.** Reads DNS
- **C.** Pings all ports
- **D.** Inspects Destination IP

**7.** `[L2 · CCNA]` What does a switch do with a frame addressed to `FF:FF:FF:FF:FF:FF`?

- **A.** Routes to ISP
- **B.** Drops it
- **C.** Floods out all ports in the VLAN except incoming port
- **D.** Sends only to Gi0/1

**8.** `[L1 · CCNA]` Which protocol resolves a known IPv4 address to an unknown local MAC address?

- **A.** DHCP
- **B.** DNS
- **C.** SSH
- **D.** ARP

**9.** `[L1 · CCNA]` Which IOS command stores the privileged EXEC password using strong hashing?

- **A.** enable password
- **B.** enable secret
- **C.** line vty 0 4
- **D.** banner motd

**10.** `[L2 · CCNA]` How does IPv6 Neighbor Discovery eliminate IPv4 ARP broadcast storms?

- **A.** Uses ICMPv6 multicast groups instead of all-host broadcasts
- **B.** Disables switches
- **C.** Runs over TCP
- **D.** Uses MAC 00:00:00

**11.** `[L1 · CCNA]` Which data-center topology gives every leaf switch equal hops to every spine switch?

- **A.** Spine-Leaf (Clos)
- **B.** Daisy Chain
- **C.** Token Ring
- **D.** Bus

**12.** `[L2 · CCNA]` What separates two Ethernet broadcast domains by default?

- **A.** Router (Layer 3 boundary)
- **B.** Repeater
- **C.** Hub
- **D.** Switch (single VLAN)

**13.** `[L2 · CCNA]` Which Ethernet switching method validates the entire FCS checksum before forwarding?

- **A.** Cut-Through
- **B.** Fast-Forward
- **C.** Flood-Only
- **D.** Store-and-Forward

**14.** `[L1 · CCNA]` What do the first 24 bits of a MAC address (`AA:BB:CC`) represent?

- **A.** TCP port
- **B.** Vendor OUI
- **C.** VLAN tag
- **D.** Subnet mask

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | ITN U3 | Data Link (L2) frames carry source/destination MACs. |
| **Q2** | **A** | L1 | `Cert: CCNA` | ITN U3 | L1=Bits, L2=Frame, L3=Packet, L4=Segment. |
| **Q3** | **D** | L1 | `Cert: CCNA` | ITN U7 | MAC addresses are 48 bits (6 hex bytes). |
| **Q4** | **B** | L1 | `Cert: CCNA` | ITN U4 | Standard Ethernet horizontal UTP maxes at 100 meters. |
| **Q5** | **A** | L1 | `Cert: CCNA` | ITN U4 | SMF carries single light paths up to 10-80+ km. |
| **Q6** | **A** | L2 | `Cert: CCNA` | ITN U7 | Switches populate CAM tables from incoming Source MACs. |
| **Q7** | **C** | L2 | `Cert: CCNA` | ITN U7 | Broadcast frames flood the entire L2 broadcast domain. |
| **Q8** | **D** | L1 | `Cert: CCNA` | ITN U9 | ARP maps IPv4 -> MAC on the local subnet. |
| **Q9** | **B** | L1 | `Cert: CCNA` | ITN U2 | `enable secret` hashes rather than storing weak reversible text. |
| **Q10** | **A** | L2 | `Cert: CCNA` | ITN U9 | Solicited-node multicast targets only matching suffix hosts. |
| **Q11** | **A** | L1 | `Cert: CCNA` | ITN U1 | Spine-Leaf minimizes east-west latency predictably. |
| **Q12** | **A** | L2 | `Cert: CCNA` | ITN U7 | Switches break collision domains; routers separate broadcast domains. |
| **Q13** | **D** | L2 | `Cert: CCNA` | ITN U7 | Store-and-Forward drops runt/corrupt frames. |
| **Q14** | **B** | L1 | `Cert: CCNA` | ITN U7 | IEEE allocates 24-bit OUIs to NIC manufacturers. |
