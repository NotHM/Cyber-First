# Chapter 9: Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** Cisco CCNA SRWE (U1–U6) -> CCNA 200-301 · IEEE 802.1Q / 802.1D / 802.1w / 802.3ad LACP

## Opening Case & Architecture

During campus maintenance, an intern connects two core distribution switches over a dual fiber uplink without configuring Spanning Tree or EtherChannel, while leaving Native VLAN 1 untouched on trunks carrying Guest and Finance traffic. Within 12 seconds, a Layer 2 switching loop pegs every CPU at 100%, and double-tagged 802.1Q frames hop straight into Finance. Today you master VLAN segmentation, Router-on-a-Stick & SVI routing, STP root election, and LACP EtherChannel.

:::meme
**Disaster Girl Meme — Switching Loop**  
- *Broken Approach:* Plugging in two redundant switch trunks before enabling RSTP / Loop Guard.  
- *Engineering Standard:* Setting core switch priority 4096, PortFast + BPDU Guard on edge ports, and LACP active trunks.
:::

## Lessons Overview

- **9.1 — Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs:** Secure switch management planes via SSH and dedicated SVIs, trace MAC learning, and isolate broadcast domains with 802.1Q VLAN trunks.
- **9.2 — Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits:** Route cleanly between segmented VLANs using 802.1Q subinterfaces and L3 switch SVIs while eliminating native and allowed-VLAN mismatches.
- **9.3 — Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel:** Prevent L2 broadcast storms via BID root election, protect edge ports, and bond redundant links cleanly with LACP EtherChannel.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Given priorities SW-A (`24576`, MAC `0011.2233.4455`), SW-B (`4096`, MAC `00aa.bbcc.ddee`), and SW-C (`32768`, MAC `0000.0000.0001`), circle the STP Root Bridge: `______`.
2. Which IEEE 802.1Q header size (`_ bytes`) inserts between Source MAC and EtherType to carry a 12-bit VLAN ID (`1–4094`)?
3. Can two switch ports both configured as LACP `passive` form an EtherChannel bundle? Write YES or NO and fix one side: `______________`.
4. **Trace/Refactor:** Given a Router-on-a-Stick interface `Gi0/0`, write the 802.1Q subinterface config lines for VLAN 10 (`10.10.10.1/24`) and Native VLAN 99.
5. **Proof/Rationale:** Draw the two-tag IEEE 802.1Q double-tagging attack packet and prove why changing the trunk Native VLAN away from VLAN 1 (unused blackhole VLAN) defeats it.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Both Sides LACP Passive (`silent port-channel down`):** `channel-group 1 mode passive  # configured on BOTH Switch A and Switch B` — Passive waits for LACP PDUs and never initiates! At least one side must use `mode active`.
2. **Tier 2 — Native VLAN Mismatch (`%CDP-4-NATIVE_VLAN_MISMATCH`):** `SW1 Gi0/1: trunk native vlan 99  vs  SW2 Gi0/1: trunk native vlan 1` — Untagged frames from VLAN 99 cross to VLAN 1 on SW2, leaking traffic across domains and breaking STP.
3. **Tier 3 — Leaving Default Priority 32768 Root Election to Old Access Switch:** `Old lobby switch has lowest MAC so all core uplinks choke across 100Mbps copper` — Always hardcode core switch `spanning-tree vlan X priority 4096` and backup core `8192`.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `IEEE 802.1Q Tag Size & Placement` | Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. | `CCNA` |
| `Broadcast Domain vs Collision Domain` | A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. | `CCNA` |
| `Native VLAN Security Best Practice` | Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. | `CCNA` |
| `Access Port vs Trunk Port` | Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. | `CCNA` |
| `Voice VLAN (`mls qos` / LLDP-MED)` | Permits one physical switchport to carry untagged PC data VLAN plus tagged VoIP frames cleanly. | `CCNA` |
| `Disable DTP (`switchport nonegotiate`)` | Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. | `CCNA` |
| `Router-on-a-Stick (ROAS)` | Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth. | `CCNA` |
| `Layer 3 Switch SVI (`interface vlan X`)` | Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable. | `CCNA` |
| `Bridge ID (BID) Structure` | 2-byte Bridge Priority + 12-bit Extended System ID (VLAN) + 48-bit MAC address; lowest BID wins Root. | `CCNA` |
| `Root Port Selection Tie-Breakers` | 1) Lowest cumulative path cost to Root; 2) Lowest neighbor BID; 3) Lowest neighbor Port ID. | `CCNA` |
| `Designated Port vs Alternate Port` | Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops. | `CCNA` |
| `Rapid PVST+ (`802.1w`) Advantage` | Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D. | `CCNA` |
| `PortFast (`spanning-tree portfast`)` | Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays. | `CCNA` |
| `BPDU Guard (`bpduguard enable`)` | Err-disables a PortFast edge port immediately if an unexpected switch BPDU arrives. | `CCNA` |
| `Root Guard` | Stops downstream switches from claiming Root Bridge superiority if they advertise a lower BID. | `CCNA` |
| `Why Ethernet Frames Have No TTL` | Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse. | `CCNA` |
| `EtherChannel (`802.3ad` LACP)` | Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks. | `CCNA` |
| `LACP `active` vs `passive` Modes` | `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails. | `CCNA` |
| `PAgP vs LACP Standards` | PAgP is Cisco-proprietary (`desirable`/`auto`); LACP (`802.3ad`) is open multi-vendor standard (`active`/`passive`). | `CCNA` |
| `EtherChannel Mandatory Matches` | All member ports MUST match speed, duplex, trunk/access mode, native VLAN, and allowed VLAN list. | `CCNA` |
| `Double-Tagging VLAN Hopping` | Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN. | `CompTIA-Sec+` |
| `Switch Management Plane Hardening` | Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2. | `CompTIA-Sec+` |
| `Layer 2 SVI `no switchport` Port` | Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface. | `CCNA` |
| `EtherChannel Load Balancing` | Distributes flows across member links using deterministic hashes (e.g., `src-dst-ip` or `src-dst-mac`) preserving frame order. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 09 Chapter](../../../09-Switched-Networks-VLANs-STP-and-EtherChannel/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-09/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 09 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Given priorities SW-A (`24576`, MAC `0011.2233.4455`), SW-B (`4096`, MAC `00aa.bbcc.ddee`), and SW-C (`32768`, MAC `0000.0000.0001`), circle the STP Root Bridge: `______`.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Both Sides LACP Passive (`silent port-channel down`)` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `CCNA`) — IEEE 802.1Q defines VLAN tagging.
- **Q2:** `D` (L1, `CCNA`) — 12 bits allow VIDs 0–4095 (1–4094 usable).
- **Q3:** `B` (L1, `CCNA`) — Content Addressable Memory maps MAC -> egress port + VLAN.
- **Q4:** `A` (L1, `CCNA`) — Priorities increment in multiples of 4096; 4096 is typical Root Core.
- **Q5:** `A` (L1, `CCNA`) — Link Aggregation Control Protocol is IEEE 802.3ad / 802.1AX.
- Full 50-question key: `09-Switched-Networks-VLANs-STP-and-EtherChannel/quizzes/unit-test-50-answer-key.md`.
:::
