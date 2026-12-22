# Unit 09 — Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Volume 3: Enterprise Switching, Routing, Wireless & Perimeter Security**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** Cisco CCNA SRWE (U1–U6) -> CCNA 200-301 · IEEE 802.1Q / 802.1D / 802.1w / 802.3ad LACP

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-09-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-09/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Native VLAN Leap & The Broadcast Storm Meltdown

During campus maintenance, an intern connects two core distribution switches over a dual fiber uplink without configuring Spanning Tree or EtherChannel, while leaving Native VLAN 1 untouched on trunks carrying Guest and Finance traffic. Within 12 seconds, a Layer 2 switching loop pegs every CPU at 100%, and double-tagged 802.1Q frames hop straight into Finance. Today you master VLAN segmentation, Router-on-a-Stick & SVI routing, STP root election, and LACP EtherChannel.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 09 ENGINEERING WORKFLOW                 |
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
| `9.1` | [Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs](./01-Switch-Hardening-L2-Forwarding-and-8021Q-VLANs/readme.md) | CCNA SRWE U1–U3 | [Plan](./01-Switch-Hardening-L2-Forwarding-and-8021Q-VLANs/lesson-plan.md) · [Worksheet](./01-Switch-Hardening-L2-Forwarding-and-8021Q-VLANs/student-lesson.md) · [Slides](./01-Switch-Hardening-L2-Forwarding-and-8021Q-VLANs/slides/slides.md) |
| `9.2` | [Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits](./02-Inter-VLAN-Routing-and-Trunk-Diagnostics/readme.md) | CCNA SRWE U4 | [Plan](./02-Inter-VLAN-Routing-and-Trunk-Diagnostics/lesson-plan.md) · [Worksheet](./02-Inter-VLAN-Routing-and-Trunk-Diagnostics/student-lesson.md) · [Slides](./02-Inter-VLAN-Routing-and-Trunk-Diagnostics/slides/slides.md) |
| `9.3` | [Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel](./03-Spanning-Tree-Protocol-and-EtherChannel/readme.md) | CCNA SRWE U5–U6 | [Plan](./03-Spanning-Tree-Protocol-and-EtherChannel/lesson-plan.md) · [Worksheet](./03-Spanning-Tree-Protocol-and-EtherChannel/student-lesson.md) · [Slides](./03-Spanning-Tree-Protocol-and-EtherChannel/slides/slides.md) |
| `9.4` | [Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA SRWE Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `9.5` | [Applied Cases (case1–case4) & Core Switch Fabric Verifier Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA SRWE Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 9.1 — Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs

**Standards:** `CCNA SRWE U1–U3`  
**Summary:** Secure switch management planes via SSH and dedicated SVIs, trace MAC learning, and isolate broadcast domains with 802.1Q VLAN trunks.

When engineers skip foundational mental models in `Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (9.1)
1. State the exact invariant or specification governing `Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 9.2 — Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits

**Standards:** `CCNA SRWE U4`  
**Summary:** Route cleanly between segmented VLANs using 802.1Q subinterfaces and L3 switch SVIs while eliminating native and allowed-VLAN mismatches.

Building resilient systems means designing defensively at the boundary. In Lesson `9.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`9.2`)

```python
print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 09 Bash Demo] Trunk Native VLAN Sanity Check"
N1=99; N2=99
[[ "$N1" == "$N2" && "$N1" != "1" ]] && echo "Trunk Native VLAN Safe ($N1)"
```

### Lesson 9.3 — Spanning Tree Protocol (STP/RSTP), PortFast/BPDU Guard & LACP EtherChannel

**Standards:** `CCNA SRWE U5–U6`  
**Summary:** Prevent L2 broadcast storms via BID root election, protect edge ports, and bond redundant links cleanly with LACP EtherChannel.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 09 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-09/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 09.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 09`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `IEEE 802.1Q Tag Size & Placement` | Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. | L1 Remember | `CCNA` | VLANs |
| `Broadcast Domain vs Collision Domain` | A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. | L2 Understand | `CCNA` | Switching |
| `Native VLAN Security Best Practice` | Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. | L2 Understand | `CCNA` | Security |
| `Access Port vs Trunk Port` | Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. | L1 Remember | `CCNA` | VLANs |
| `Voice VLAN (`mls qos` / LLDP-MED)` | Permits one physical switchport to carry untagged PC data VLAN plus tagged VoIP frames cleanly. | L2 Understand | `CCNA` | VLANs |
| `Disable DTP (`switchport nonegotiate`)` | Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. | L3 Apply | `CCNA` | Security |
| `Router-on-a-Stick (ROAS)` | Single physical router trunk link split into virtual 802.1Q subinterfaces (`Gi0/0.10`), sharing uplink bandwidth. | L2 Understand | `CCNA` | Inter-VLAN |
| `Layer 3 Switch SVI (`interface vlan X`)` | Hardware ASIC wire-speed Switched Virtual Interface routing internally without hair-pinning traffic over a cable. | L2 Understand | `CCNA` | Inter-VLAN |
| `Bridge ID (BID) Structure` | 2-byte Bridge Priority + 12-bit Extended System ID (VLAN) + 48-bit MAC address; lowest BID wins Root. | L1 Remember | `CCNA` | STP |
| `Root Port Selection Tie-Breakers` | 1) Lowest cumulative path cost to Root; 2) Lowest neighbor BID; 3) Lowest neighbor Port ID. | L2 Understand | `CCNA` | STP |
| `Designated Port vs Alternate Port` | Designated ports forward toward leaf segments; Alternate/Blocking ports halt frames to prevent L2 loops. | L2 Understand | `CCNA` | STP |
| `Rapid PVST+ (`802.1w`) Advantage` | Converges in < 1–2 seconds via Proposal/Agreement handshake versus 30–50 seconds in legacy 802.1D. | L2 Understand | `CCNA` | STP |
| `PortFast (`spanning-tree portfast`)` | Transitions verified end-host access ports straight to Forwarding, skipping Listening/Learning delays. | L3 Apply | `CCNA` | STP |
| `BPDU Guard (`bpduguard enable`)` | Err-disables a PortFast edge port immediately if an unexpected switch BPDU arrives. | L3 Apply | `CCNA` | Security |
| `Root Guard` | Stops downstream switches from claiming Root Bridge superiority if they advertise a lower BID. | L2 Understand | `CCNA` | Security |
| `Why Ethernet Frames Have No TTL` | Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse. | L2 Understand | `CCNA` | STP |
| `EtherChannel (`802.3ad` LACP)` | Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks. | L2 Understand | `CCNA` | EtherChannel |
| `LACP `active` vs `passive` Modes` | `active` initiates LACP negotiation; `passive` responds only. Active+Active or Active+Passive succeed; Passive+Passive fails. | L3 Apply | `CCNA` | EtherChannel |
| `PAgP vs LACP Standards` | PAgP is Cisco-proprietary (`desirable`/`auto`); LACP (`802.3ad`) is open multi-vendor standard (`active`/`passive`). | L1 Remember | `CCNA` | EtherChannel |
| `EtherChannel Mandatory Matches` | All member ports MUST match speed, duplex, trunk/access mode, native VLAN, and allowed VLAN list. | L4 Analyze | `CCNA` | EtherChannel |
| `Double-Tagging VLAN Hopping` | Attacker sends frame with outer Native VLAN tag + inner victim VLAN tag; first switch strips outer tag onto victim VLAN. | L4 Analyze | `CompTIA-Sec+` | Attacks |
| `Switch Management Plane Hardening` | Move switch management IP off VLAN 1 to dedicated Management VLAN, disable Telnet/HTTP, and enable SSHv2. | L3 Apply | `CompTIA-Sec+` | Hardening |
| `Layer 2 SVI `no switchport` Port` | Converts a switch interface into a dedicated Routed Port with an IP directly on a hardware ASIC interface. | L3 Apply | `CCNA` | Inter-VLAN |
| `EtherChannel Load Balancing` | Distributes flows across member links using deterministic hashes (e.g., `src-dst-ip` or `src-dst-mac`) preserving frame order. | L2 Understand | `CCNA` | EtherChannel |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Disaster Girl Meme — Switching Loop**  
> - *Naive / Broken Habit:* Plugging in two redundant switch trunks before enabling RSTP / Loop Guard.  
> - *Cyber-First Engineering Standard:* Setting core switch priority 4096, PortFast + BPDU Guard on edge ports, and LACP active trunks.

### Tier 1 — Both Sides LACP Passive (`silent port-channel down`)

```text
channel-group 1 mode passive  # configured on BOTH Switch A and Switch B
```

> **Root Cause & Fix:** Passive waits for LACP PDUs and never initiates! At least one side must use `mode active`.

### Tier 2 — Native VLAN Mismatch (`%CDP-4-NATIVE_VLAN_MISMATCH`)

```text
SW1 Gi0/1: trunk native vlan 99  vs  SW2 Gi0/1: trunk native vlan 1
```

> **Root Cause & Fix:** Untagged frames from VLAN 99 cross to VLAN 1 on SW2, leaking traffic across domains and breaking STP.

### Tier 3 — Leaving Default Priority 32768 Root Election to Old Access Switch

```text
Old lobby switch has lowest MAC so all core uplinks choke across 100Mbps copper
```

> **Root Cause & Fix:** Always hardcode core switch `spanning-tree vlan X priority 4096` and backup core `8192`.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-09/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 09`.

- **Question 1 Drill:** Given priorities SW-A (`24576`, MAC `0011.2233.4455`), SW-B (`4096`, MAC `00aa.bbcc.ddee`), and SW-C (`32768`, MAC `0000.0000.0001`), circle the STP Root Bridge: `______`.
- **Question 2 Drill:** Which IEEE 802.1Q header size (`_ bytes`) inserts between Source MAC and EtherType to carry a 12-bit VLAN ID (`1–4094`)?
- **Question 3 Drill:** Can two switch ports both configured as LACP `passive` form an EtherChannel bundle? Write YES or NO and fix one side: `______________`.

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-09/`):

```bash
python3 09-Switched-Networks-VLANs-STP-and-EtherChannel/01-Switch-Hardening-L2-Forwarding-and-8021Q-VLANs/code/lesson_demo.py
bash 09-Switched-Networks-VLANs-STP-and-EtherChannel/03-Spanning-Tree-Protocol-and-EtherChannel/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-09/test_lab.py -v && bash 0-student_files/unit-09/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — 802.1Q Trunk & Native VLAN Linter:** Verify matching non-1 native VLANs and synchronized allowed-VLAN lists across switch uplinks.
- **`case2` — STP Root Bridge & Edge Guard Auditor:** Simulate BID ties, identify Root vs Designated vs Alternate ports, and check BPDU Guard.
- **`case3` — LACP EtherChannel Compatibility Solver:** Detect speed, duplex, VLAN, or passive/passive negotiation mismatches before port bundling.
- **`case4` — Campus Inter-VLAN Migration Plan:** Contrast Router-on-a-Stick vs L3 SVI throughput limits for high-traffic server VLANs.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-03/ch-09-unit-09.md).
