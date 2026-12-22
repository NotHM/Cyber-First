# Chapter 7: Network Models, Physical Media, Ethernet Switching & ARP/ND

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** CCNA ITN v7 (U1–7, U9 -> 200-301) · cyber-security.pdf Networking Knowledge (OSI, Topologies, ARP)

## Opening Case & Architecture

A technician runs Cat6 copper 180 meters between two buildings and wonders why frames drop nonstop, while an internal switch log shows two completely different MAC addresses claiming the router's gateway IP `10.0.0.1`! Today you master the OSI 7-Layer stack, physical copper/fiber limits, Ethernet switch CAM learning, and ARP spoofing detection.

:::meme
**Spider-Man Pointing Meme — ARP Spoofing Edition**  
- *Broken Approach:* Two different MAC addresses replying to `Who has 192.168.1.1?` on the same LAN.  
- *Engineering Standard:* Inspecting switch CAM tables, verifying OUI vendor prefixes, and catching MITM ARP poisoning at Layer 2.
:::

## Lessons Overview

- **7.1 — Network Topologies, Protocols & OSI vs TCP/IP Encapsulation:** Contrast Star, Ring, Bus, Mesh, and Spine-Leaf topologies; trace all 7 OSI layers vs 4 TCP/IP layers and PDUs.
- **7.2 — Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI:** Compare Cat6a UTP, MMF, SMF, Wi-Fi/BLE; convert decimal/binary/hex; configure initial switch hostnames/passwords/banners.
- **7.3 — Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND:** Trace Ethernet 802.3 frame headers, MAC learning/flooding/forwarding, ARP broadcast vs IPv6 Neighbor Discovery, and ARP spoofing.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Which OSI Layer number (`1–7`) encapsulates **Ethernet Frames** with source/destination MAC addresses? (`__`)
2. How many total bits are in an IEEE 802.3 **MAC address** (`____`), and what do the first 24 bits identify?
3. What is the maximum standard copper run length in meters for **Cat6/Cat6a UTP** Ethernet? (`______ m`)
4. **Trace/Refactor:** Given full-mesh link formula `L = n * (n - 1) / 2`, compute links needed for `n = 5` routers (`____`) and `n = 10` routers (`____`).
5. **Proof/Rationale:** Write a 2-column trace comparing **encapsulation** (L7 Data -> L4 Segment -> L3 Packet -> L2 Frame -> L1 Bits) with why an Ethernet **switch** drops or floods unknown unicast MACs.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Exceeding 100 m UTP Copper Attenuation Limit:** `Run Cat6 UTP 250 m across campus parking lot instead of MMF/SMF fiber` — Copper suffers severe attenuation and EMI beyond 100 m; use Multi-Mode Fiber up to ~550 m or Single-Mode Fiber for km backbones.
2. **Tier 2 — Confusing L2 Switch Forwarding (MAC) vs L3 Routing (IP):** `Assume an L2 switch inspects destination IPv4 packets to pick switch ports` — Layer 2 switches forward strictly via destination **MAC** in their CAM table (flooding unknown unicasts/broadcasts); routers make L3 IP decisions.
3. **Tier 3 — Ignoring Duplicate IP->MAC Mappings in ARP Cache:** `Two MACs bind to default gateway IP during slow network performance` — Classic ARP cache poisoning MITM redirecting LAN traffic through an attacker host.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `OSI 7 Layers (Bottom-Up)` | 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application. | `CCNA` |
| `TCP/IP 4 Layers` | Network Access, Internet, Transport, Application. | `CCNA` |
| `Encapsulation vs De-encapsulation` | Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7. | `CCNA` |
| `Cat6/Cat6a UTP Max Distance` | 100 meters (328 feet) maximum horizontal copper segment; vulnerable to EMI/crosstalk. | `CCNA` |
| `Single-Mode (SMF) vs Multi-Mode Fiber (MMF)` | SMF uses laser (yellow jacket, 10+ km WAN); MMF uses LED/VCSEL (aqua/orange, <= 550 m building/campus). | `CCNA` |
| `48-Bit MAC Address Structure` | 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. | `CCNA` |
| `Broadcast MAC Address` | `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port. | `CCNA` |
| `Switch CAM (MAC) Learning Rule` | Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood. | `CCNA` |
| `Store-and-Forward vs Cut-Through` | Store-and-Forward checks full FCS CRC trailer dropping corrupt frames; Cut-Through forwards faster without full error check. | `CCNA` |
| `Duplex Mismatch Symptom` | One side full-duplex + other half-duplex triggers late collisions, FCS errors, and sluggish throughput. | `CCNA` |
| `ARP (Address Resolution Protocol)` | Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses. | `CCNA` |
| `IPv6 Neighbor Discovery (ND)` | Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms). | `CCNA` |
| `ARP Spoofing / Poisoning` | Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM). | `CompTIA-Sec+` |
| `Star vs Mesh vs Spine-Leaf Topology` | Star=central switch; Mesh=n(n-1)/2 redundant paths; Spine-Leaf=2-tier uniform-latency data center fabric. | `CCNA` |
| `Full-Mesh Link Formula` | `n * (n - 1) / 2` links for `n` interconnected nodes. | `CCNA` |
| `Straight-Through vs Auto-MDIX` | Auto-MDIX automatically senses TX/RX pairs on modern Gigabit Ethernet ports. | `CCNA` |
| `CSMA/CD Role` | Legacy half-duplex Ethernet collision detection; eliminated on modern full-duplex switched links. | `CCNA` |
| `Switch Initial Hardening Commands` | `hostname`, `enable secret`, `service password-encryption`, `banner motd`, `transport input ssh`. | `CCNA` |
| ``enable secret` vs `enable password`` | `enable secret` hashes privileged exec password (`type 5/8/9`); `enable password` stores plaintext/weak reversible. | `CCNA` |
| `Collision Domain vs Broadcast Domain` | Each switch port is its own collision domain; routers terminate broadcast domains (unless VLANs split them). | `CCNA` |
| `Frame Check Sequence (FCS)` | 4-byte CRC trailer in Ethernet frames detecting corrupted bits in transit. | `CCNA` |
| `OUI (Organizationally Unique Identifier)` | First 3 bytes (24 bits) of a MAC identifying hardware manufacturer (IEEE assigned). | `CCNA` |
| `Crosstalk vs EMI` | Crosstalk is bleed between adjacent copper pairs (reduced by twisting); EMI comes from motors/fluorescent fixtures. | `CompTIA-A+` |
| `WAN vs LAN vs MAN vs WLAN` | LAN=local building, WLAN=wireless LAN, MAN=metro city, WAN=wide-area across cities/continents. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 07 Chapter](../../../07-Network-Models-Physical-and-Ethernet-Switching/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-07/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 07 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Which OSI Layer number (`1–7`) encapsulates **Ethernet Frames** with source/destination MAC addresses? (`__`)`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Exceeding 100 m UTP Copper Attenuation Limit` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `B` (L1, `CCNA`) — Layer 1 transmits raw bits over media.
- **Q2:** `B` (L1, `CCNA`) — Layer 3 Network routes IP packets.
- **Q3:** `A` (L1, `CCNA`) — Layer 4 Transport handles segments/datagrams.
- **Q4:** `C` (L1, `CCNA`) — Layer 6 handles representation/encryption.
- **Q5:** `D` (L1, `CCNA`) — Modern switched Ethernet LANs form Star topologies.
- Full 50-question key: `07-Network-Models-Physical-and-Ethernet-Switching/quizzes/unit-test-50-answer-key.md`.
:::
