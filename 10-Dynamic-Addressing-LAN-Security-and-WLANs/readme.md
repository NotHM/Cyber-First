# Unit 10 — Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Volume 3: Enterprise Switching, Routing, Wireless & Perimeter Security**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** Cisco CCNA SRWE (U7–U13) -> CCNA 200-301 · DHCPv4/v6, HSRP, Port Security, DAI & WPA3-SAE

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-10-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-10/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack

Ten minutes before all-hands, laptops in the main lobby suddenly lose internet—while an unassuming USB-powered access point broadcasts `CorpWiFi` with no encryption, handing out rogue DHCP leases that point every browser through an attacker's sniffing gateway! Today you engineer resilient DHCP/SLAAC addressing, HSRP redundant gateways, Switch Port Security + DHCP Snooping + DAI, and WPA3-SAE wireless defenses.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 10 ENGINEERING WORKFLOW                 |
+-------------------------------------------------------------------------+
|  1. Pre-Unit Baseline  -->  2. Paper Worksheet (Offline Proofs/Tracing) |
|         |                                     |                         |
|         v                                     v                         |
|  3. Lessons .1 to .3   -->  4. Lesson .4 Tiered Bug Hunt & Quiz 1/2    |
|         |                                     |                         |
|         v                                     v                         |
|  5. Red -> Green TDD Labs (Python & Bash) --> 6. Lesson .5 Studio Demo  |
+-------------------------------------------------------------------------+
```

---

## 2. Five-Lesson Study Map

| Lesson | Topic & Focus | Standards | Quick Links |
|---|---|---|---|
| `10.1` | [DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy](./01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/readme.md) | CCNA SRWE U7–U9 | [Plan](./01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/lesson-plan.md) · [Worksheet](./01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/student-lesson.md) · [Slides](./01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/slides/slides.md) |
| `10.2` | [LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection](./02-LAN-Threats-Port-Security-DAI-and-DHCP-Snooping/readme.md) | CCNA SRWE U10–U11 | [Plan](./02-LAN-Threats-Port-Security-DAI-and-DHCP-Snooping/lesson-plan.md) · [Worksheet](./02-LAN-Threats-Port-Security-DAI-and-DHCP-Snooping/student-lesson.md) · [Slides](./02-LAN-Threats-Port-Security-DAI-and-DHCP-Snooping/slides/slides.md) |
| `10.3` | [WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense](./03-WLAN-Architecture-WPA3-and-Wireless-Attacks/readme.md) | CCNA SRWE U12–U13 | [Plan](./03-WLAN-Architecture-WPA3-and-Wireless-Attacks/lesson-plan.md) · [Worksheet](./03-WLAN-Architecture-WPA3-and-Wireless-Attacks/student-lesson.md) · [Slides](./03-WLAN-Architecture-WPA3-and-Wireless-Attacks/slides/slides.md) |
| `10.4` | [Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA SRWE Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `10.5` | [Applied Cases (case1–case4) & Campus LAN/WLAN Posture Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA SRWE Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 10.1 — DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy

**Standards:** `CCNA SRWE U7–U9`  
**Summary:** Automate IPv4/IPv6 client onboarding cleanly across subnets and prevent single-router gateway outages via HSRP/VRRP.

When engineers skip foundational mental models in `DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (10.1)
1. State the exact invariant or specification governing `DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 10.2 — LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection

**Standards:** `CCNA SRWE U10–U11`  
**Summary:** Contain MAC flooding, DHCP starvation/spoofing, and ARP poisoning directly at the access switch edge.

Building resilient systems means designing defensively at the boundary. In Lesson `10.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`10.2`)

```python
print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 10 Bash Demo] WLAN Security Profile Filter"
printf "security=WPA3-SAE\nwps=disabled\n" | grep -q "WPA3-SAE" && echo "WPA3 Profile Verified"
```

### Lesson 10.3 — WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense

**Standards:** `CCNA SRWE U12–U13`  
**Summary:** Design interference-free enterprise Wi-Fi channels, deploy WPA3-SAE/Enterprise auth, and hunt Evil Twin/deauth threats.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 10 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-10/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 10.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 10`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `DHCPv4 DORA Sequence` | Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. | L1 Remember | `CCNA` | DHCP |
| ``ip helper-address` Purpose` | Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. | L3 Apply | `CCNA` | DHCP |
| `SLAAC (Stateless Address Autoconfig)` | IPv6 host learns `/64` prefix from Router Advertisement (`A=1, O=0, M=0`) and builds its own 64-bit interface ID. | L2 Understand | `CCNA` | IPv6 |
| `Stateless vs Stateful DHCPv6` | Stateless (`A=1, O=1, M=0`) uses RA for IP + DHCPv6 for DNS only; Stateful (`A=0, M=1`) assigns IPv6 addresses via DHCPv6. | L2 Understand | `CCNA` | IPv6 |
| `HSRP Active Election Rule` | Highest priority (default 100) becomes Active router holding Virtual IP/MAC; highest IPv4 breaks ties. | L2 Understand | `CCNA` | FHRP |
| `HSRP Preemption (`standby 1 preempt`)` | Allows a recovered higher-priority router to reclaim the Active gateway role automatically. | L3 Apply | `CCNA` | FHRP |
| `CAM Table Overflow Attack` | Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| `Switch Port Security (`max`, `sticky`)` | Caps learned MAC addresses per access port and drops (`restrict`/`shutdown`) spoofed extra MACs. | L3 Apply | `CCNA` | Security |
| `Port Security Violation Modes` | `shutdown` (err-disable + syslog, default), `restrict` (drop + syslog + counter), `protect` (silent drop). | L2 Understand | `CCNA` | Security |
| `DHCP Starvation vs DHCP Spoofing` | Starvation exhausts pool IPs via rotating fake client MACs; Spoofing replies first with an attacker's default gateway/DNS. | L4 Analyze | `CompTIA-Sec+` | L2 Attacks |
| `DHCP Snooping Trust Boundary` | Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`. | L3 Apply | `CCNA` | Security |
| `Dynamic ARP Inspection (DAI)` | Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table. | L2 Understand | `CCNA` | Security |
| `Split-MAC CAPWAP Architecture` | Lightweight APs handle real-time RF/beacons while a central WLC handles auth, roaming, and policies over UDP 5246/5247. | L2 Understand | `CCNA` | WLAN |
| `2.4 GHz Non-Overlapping Channels` | Channels `1`, `6`, and `11` (20 MHz wide) prevent co-channel overlap in North America. | L1 Remember | `CCNA` | WLAN |
| `WPA3-Personal (`SAE` Dragonfly)` | Simultaneous Authentication of Equals defeats offline dictionary capture attacks via forward-secret PAKE. | L2 Understand | `CompTIA-Sec+` | WLAN |
| `WPA3-Enterprise (`802.1X` / RADIUS)` | Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase. | L2 Understand | `CompTIA-Sec+` | WLAN |
| `Protected Management Frames (`PMF / 802.11w`)` | Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3). | L2 Understand | `CompTIA-Sec+` | WLAN |
| `Evil Twin AP Attack` | Rogue hotspot clones a trusted corp/cafe SSID (`BSSID` mismatches vendor OUI) to lure clients into MITM traffic interception. | L4 Analyze | `EC-Council-EHE` | WLAN Attacks |
| `WPS PIN Vulnerability` | Wi-Fi Protected Setup 8-digit PIN is split for independent validation, letting attackers crack passphrases offline/online rapidly. | L4 Analyze | `EC-Council-EHE` | WLAN |
| `DAI Port Validation` | Requires `ip dhcp snooping` enabled FIRST so switches have a trusted IP-MAC binding table to inspect ARP packets against. | L3 Apply | `CCNA` | Security |
| `IPv6 Duplicate Address Detection (`DAD`)` | Host sends ICMPv6 Neighbor Solicitation for its newly formed tentative address to verify zero LAN collisions. | L2 Understand | `CCNA` | IPv6 |
| `VRRP vs GLBP` | VRRP is open-standard Active/Backup gateway redundancy; GLBP load-balances client traffic across multiple active gateways. | L1 Remember | `CCNA` | FHRP |
| `Static DAI ARP ACLs` | For servers/printers with static IPs bypassing DHCP, define manual `arp access-list` entries so DAI still permits valid ARPs. | L3 Apply | `CCNA` | Security |
| `2.4 GHz vs 5 GHz Tradeoff` | 2.4 GHz penetrates walls farther with 3 clean channels; 5 GHz travels shorter distance with >20 non-overlapping fast channels. | L2 Understand | `CCNA` | WLAN |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Drake Meme — Wi-Fi & Switch Port Defense**  
> - *Naive / Broken Habit:* Running open `WEP`/`WPS` Wi-Fi with unguarded switch access ports trusting any DHCP server.  
> - *Cyber-First Engineering Standard:* Enforcing `WPA3-SAE` + `802.1X`, Port Security + DHCP Snooping (uplink-only trusted) + Dynamic ARP Inspection.

### Tier 1 — Marking Access Ports `ip dhcp snooping trust`

```text
interface range fa0/1 - 24 -> ip dhcp snooping trust
```

> **Root Cause & Fix:** Trusting access jacks lets any rogue student router answer DHCP Offers! Mark ONLY verified server/router uplinks `trust`.

### Tier 2 — Leaving WPS PIN Enabled on Enterprise/Lab APs

```text
ssid=CorpSec  security=WPA2-PSK  wps=enabled
```

> **Root Cause & Fix:** WPS 8-digit PIN boils down to two tiny 4+3 halves (~11,000 guesses), breaking strong passphrases in hours.

### Tier 3 — Missing DHCP Relay (`ip helper-address`) Across VLANs

```text
DHCP Server sits in VLAN 100 (`10.100.0.10`), client sits in VLAN 10 (`10.10.0.x`), broadcasts die at router
```

> **Root Cause & Fix:** Routers block L2 broadcasts by default! Configure `ip helper-address 10.100.0.10` on VLAN 10's SVI/router interface.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-10/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 10`.

- **Question 1 Drill:** List the 4 steps of an IPv4 DHCP lease (`D-O-R-A`): `__________________________________`.
- **Question 2 Drill:** Which cryptographic key exchange replaces legacy PSK in **WPA3-Personal** to stop offline dictionary attacks? (`___`)
- **Question 3 Drill:** Which Layer 2 switch defense validates ARP replies against the DHCP Snooping binding database? (`_______________________`)

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-10/`):

```bash
python3 10-Dynamic-Addressing-LAN-Security-and-WLANs/01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/code/lesson_demo.py
bash 10-Dynamic-Addressing-LAN-Security-and-WLANs/03-WLAN-Architecture-WPA3-and-Wireless-Attacks/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-10/test_lab.py -v && bash 0-student_files/unit-10/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Access Switch Zero-Trust L2 Auditor:** Enforce Port Security, BPDU Guard, and untrusted access boundaries across edge ports.
- **`case2` — Rogue AP & Evil Twin Beacon Hunter:** Flag matching SSIDs advertising unapproved OUI BSSIDs, OPEN/WEP security, or WPS enabled.
- **`case3` — HSRP Gateway Failover Simulator:** Predict active/standby virtual MAC elections and preemption behavior cleanly.
- **`case4` — IPv6 SLAAC vs DHCPv6 Flag Designer:** Choose exact Router Advertisement A/O/M flag combinations per campus subnet.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-03/ch-10-unit-10.md).
