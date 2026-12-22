# Chapter 10: Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** Cisco CCNA SRWE (U7–U13) -> CCNA 200-301 · DHCPv4/v6, HSRP, Port Security, DAI & WPA3-SAE

## Opening Case & Architecture

Ten minutes before all-hands, laptops in the main lobby suddenly lose internet—while an unassuming USB-powered access point broadcasts `CorpWiFi` with no encryption, handing out rogue DHCP leases that point every browser through an attacker's sniffing gateway! Today you engineer resilient DHCP/SLAAC addressing, HSRP redundant gateways, Switch Port Security + DHCP Snooping + DAI, and WPA3-SAE wireless defenses.

:::meme
**Drake Meme — Wi-Fi & Switch Port Defense**  
- *Broken Approach:* Running open `WEP`/`WPS` Wi-Fi with unguarded switch access ports trusting any DHCP server.  
- *Engineering Standard:* Enforcing `WPA3-SAE` + `802.1X`, Port Security + DHCP Snooping (uplink-only trusted) + Dynamic ARP Inspection.
:::

## Lessons Overview

- **10.1 — DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy:** Automate IPv4/IPv6 client onboarding cleanly across subnets and prevent single-router gateway outages via HSRP/VRRP.
- **10.2 — LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection:** Contain MAC flooding, DHCP starvation/spoofing, and ARP poisoning directly at the access switch edge.
- **10.3 — WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense:** Design interference-free enterprise Wi-Fi channels, deploy WPA3-SAE/Enterprise auth, and hunt Evil Twin/deauth threats.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. List the 4 steps of an IPv4 DHCP lease (`D-O-R-A`): `__________________________________`.
2. Which cryptographic key exchange replaces legacy PSK in **WPA3-Personal** to stop offline dictionary attacks? (`___`)
3. Which Layer 2 switch defense validates ARP replies against the DHCP Snooping binding database? (`_______________________`)
4. **Trace/Refactor:** Given a switch with access ports `Fa0/1–20` and router uplink `Gi0/1`, write which port is `ip dhcp snooping trust` and why `Fa0/1–20` must stay untrusted.
5. **Proof/Rationale:** Explain why combining **Port Security + DHCP Snooping + DAI** eliminates CAM overflow, rogue DHCP gateways, AND ARP cache poisoning together.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Marking Access Ports `ip dhcp snooping trust`:** `interface range fa0/1 - 24 -> ip dhcp snooping trust` — Trusting access jacks lets any rogue student router answer DHCP Offers! Mark ONLY verified server/router uplinks `trust`.
2. **Tier 2 — Leaving WPS PIN Enabled on Enterprise/Lab APs:** `ssid=CorpSec  security=WPA2-PSK  wps=enabled` — WPS 8-digit PIN boils down to two tiny 4+3 halves (~11,000 guesses), breaking strong passphrases in hours.
3. **Tier 3 — Missing DHCP Relay (`ip helper-address`) Across VLANs:** `DHCP Server sits in VLAN 100 (`10.100.0.10`), client sits in VLAN 10 (`10.10.0.x`), broadcasts die at router` — Routers block L2 broadcasts by default! Configure `ip helper-address 10.100.0.10` on VLAN 10's SVI/router interface.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `DHCPv4 DORA Sequence` | Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. | `CCNA` |
| ``ip helper-address` Purpose` | Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. | `CCNA` |
| `SLAAC (Stateless Address Autoconfig)` | IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID. | `CCNA` |
| `Stateless vs Stateful DHCPv6` | Stateless (`A=1, O=1, M=0`) uses RA for IP + DHCPv6 for DNS only; Stateful (`A=0, M=1`) assigns IPv6 addresses via DHCPv6. | `CCNA` |
| `HSRP Active Election Rule` | Highest priority (default 100) becomes Active router holding Virtual IP/MAC; highest IPv4 breaks ties. | `CCNA` |
| `HSRP Preemption (`standby 1 preempt`)` | Allows a recovered higher-priority router to reclaim the Active gateway role automatically. | `CCNA` |
| `CAM Table Overflow Attack` | Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports. | `CompTIA-Sec+` |
| `Switch Port Security (`max`, `sticky`)` | Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs. | `CCNA` |
| `Port Security Violation Modes` | `shutdown` (err-disable + syslog, default), `restrict` (drop + syslog + counter), `protect` (silent drop). | `CCNA` |
| `DHCP Starvation vs DHCP Spoofing` | Starvation exhausts pool IPs via rotating fake client MACs; Spoofing replies first with an attacker's default gateway/DNS. | `CompTIA-Sec+` |
| `DHCP Snooping Trust Boundary` | Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`. | `CCNA` |
| `Dynamic ARP Inspection (DAI)` | Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table. | `CCNA` |
| `Split-MAC CAPWAP Architecture` | Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247. | `CCNA` |
| `2.4 GHz Non-Overlapping Channels` | Channels `1`, `6`, and `11` (20 MHz wide) prevent co-channel overlap in North America. | `CCNA` |
| `WPA3-Personal (`SAE` Dragonfly)` | Simultaneous Authentication of Equals defeats offline dictionary capture attacks via forward-secret PAKE. | `CompTIA-Sec+` |
| `WPA3-Enterprise (`802.1X` / RADIUS)` | Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase. | `CompTIA-Sec+` |
| `Protected Management Frames (`PMF / 802.11w`)` | Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3). | `CompTIA-Sec+` |
| `Evil Twin AP Attack` | Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception. | `EC-Council-EHE` |
| `WPS PIN Vulnerability` | Wi-Fi Protected Setup 8-digit PIN is split for independent validation, letting attackers crack passphrases offline/online rapidly. | `EC-Council-EHE` |
| `DAI Port Validation` | Requires `ip dhcp snooping` enabled FIRST so switches have a trusted IP-MAC binding table to inspect ARP packets against. | `CCNA` |
| `IPv6 Duplicate Address Detection (`DAD`)` | Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions. | `CCNA` |
| `VRRP vs GLBP` | VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways. | `CCNA` |
| `Static DAI ARP ACLs` | For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs. | `CCNA` |
| `2.4 GHz vs 5 GHz Tradeoff` | 2.4 GHz penetrates walls farther with 3 clean channels; 5 GHz travels shorter distance with >20 non-overlapping fast channels. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 10 Chapter](../../../10-Dynamic-Addressing-LAN-Security-and-WLANs/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-10/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 10 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`List the 4 steps of an IPv4 DHCP lease (`D-O-R-A`): `__________________________________`.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Marking Access Ports `ip dhcp snooping trust`` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `CCNA`) — Server listens UDP 67; client receives UDP 68.
- **Q2:** `D` (L1, `CompTIA-A+`) — Automatic Private IP Addressing activates when DHCP times out.
- **Q3:** `B` (L1, `CCNA`) — The 4-packet DHCPv4 lease sequence.
- **Q4:** `C` (L1, `CCNA`) — Hot Standby Router Protocol provides Cisco FHRP redundancy.
- **Q5:** `B` (L1, `CCNA`) — Port Security binds/limits allowed MACs per port.
- Full 50-question key: `10-Dynamic-Addressing-LAN-Security-and-WLANs/quizzes/unit-test-50-answer-key.md`.
:::
