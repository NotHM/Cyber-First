# Unit 07 — Network Models, Physical Media, Ethernet Switching & ARP/ND

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Volume 2: Red Hat Linux Administration & CCNA Networking Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** CCNA ITN v7 (U1–7, U9 -> 200-301) · cyber-security.pdf Networking Knowledge (OSI, Topologies, ARP)

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-07-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-07/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The 180-Meter Copper Drop & The Rogue Gateway MAC

A technician runs Cat6 copper 180 meters between two buildings and wonders why frames drop nonstop, while an internal switch log shows two completely different MAC addresses claiming the router's gateway IP `10.0.0.1`! Today you master the OSI 7-Layer stack, physical copper/fiber limits, Ethernet switch CAM learning, and ARP spoofing detection.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 07 ENGINEERING WORKFLOW                 |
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
| `7.1` | [Network Topologies, Protocols & OSI vs TCP/IP Encapsulation](./01-Network-Topologies-OSI-and-TCP-IP-Models/readme.md) | CCNA ITN U1, U3 | [Plan](./01-Network-Topologies-OSI-and-TCP-IP-Models/lesson-plan.md) · [Worksheet](./01-Network-Topologies-OSI-and-TCP-IP-Models/student-lesson.md) · [Slides](./01-Network-Topologies-OSI-and-TCP-IP-Models/slides/slides.md) |
| `7.2` | [Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI](./02-Physical-Layer-Media-Number-Systems-and-Switch-CLI/readme.md) | CCNA ITN U2, U4–5 | [Plan](./02-Physical-Layer-Media-Number-Systems-and-Switch-CLI/lesson-plan.md) · [Worksheet](./02-Physical-Layer-Media-Number-Systems-and-Switch-CLI/student-lesson.md) · [Slides](./02-Physical-Layer-Media-Number-Systems-and-Switch-CLI/slides/slides.md) |
| `7.3` | [Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND](./03-Data-Link-Ethernet-Switching-ARP-and-ND/readme.md) | CCNA ITN U6–7, U9 | [Plan](./03-Data-Link-Ethernet-Switching-ARP-and-ND/lesson-plan.md) · [Worksheet](./03-Data-Link-Ethernet-Switching-ARP-and-ND/student-lesson.md) · [Slides](./03-Data-Link-Ethernet-Switching-ARP-and-ND/slides/slides.md) |
| `7.4` | [Unit 07 Review, Vocabulary Terms, Bug Hunt & Layer 1–2 Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA ITN U1–7, U9 | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `7.5` | [Applied Cases (case1–case4) & L2 Telemetry Simulator Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA ITN Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 7.1 — Network Topologies, Protocols & OSI vs TCP/IP Encapsulation

**Standards:** `CCNA ITN U1, U3`  
**Summary:** Contrast Star, Ring, Bus, Mesh, and Spine-Leaf topologies; trace all 7 OSI layers vs 4 TCP/IP layers and PDUs.

When engineers skip foundational mental models in `Network Topologies, Protocols & OSI vs TCP/IP Encapsulation`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (7.1)
1. State the exact invariant or specification governing `Network Topologies, Protocols & OSI vs TCP/IP Encapsulation`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 7.2 — Physical Media (`UTP`/`SMF`/`MMF`/RF), Number Systems & Switch CLI

**Standards:** `CCNA ITN U2, U4–5`  
**Summary:** Compare Cat6a UTP, MMF, SMF, Wi-Fi/BLE; convert decimal/binary/hex; configure initial switch hostnames/passwords/banners.

Building resilient systems means designing defensively at the boundary. In Lesson `7.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`7.2`)

```python
print("[Unit 07 Worked Demo] Ethernet OUI & CAM Learning")
mac = "00:1a:2b:cc:dd:ee"
print(f"MAC={mac.upper()} -> OUI={mac[:8].upper()} | CAM binds MAC -> IngressPort")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 07 Bash Demo] L2 Switch Banner & MAC Lint"
printf "NO Telnet / SSHv2 Enabled\n" | grep -q "SSHv2" && echo "Management Plane Hardened"
```

### Lesson 7.3 — Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND

**Standards:** `CCNA ITN U6–7, U9`  
**Summary:** Trace Ethernet 802.3 frame headers, MAC learning/flooding/forwarding, ARP broadcast vs IPv6 Neighbor Discovery, and ARP spoofing.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 07 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-07/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 07.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 07`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `OSI 7 Layers (Bottom-Up)` | 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application. | L1 Remember | `CCNA` | OSI Model |
| `TCP/IP 4 Layers` | Network Access, Internet, Transport, Application. | L1 Remember | `CCNA` | TCP/IP |
| `Encapsulation vs De-encapsulation` | Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7. | L2 Understand | `CCNA` | Models |
| `Cat6/Cat6a UTP Max Distance` | 100 meters (328 feet) maximum horizontal copper segment; vulnerable to EMI/crosstalk. | L1 Remember | `CCNA` | Physical Layer |
| `Single-Mode (SMF) vs Multi-Mode Fiber (MMF)` | SMF uses laser (yellow jacket, 10+ km WAN); MMF uses LED/VCSEL (aqua/orange, <= 550 m building/campus). | L2 Understand | `CCNA` | Fiber Optics |
| `48-Bit MAC Address Structure` | 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. | L1 Remember | `CCNA` | Data Link |
| `Broadcast MAC Address` | `FF:FF:FF:FF:FF:FF` — switches flood broadcast frames out every port in the VLAN except the source port. | L1 Remember | `CCNA` | Ethernet |
| `Switch CAM (MAC) Learning Rule` | Switches learn from **Source MAC** on incoming frames and look up **Destination MAC** to forward or flood. | L2 Understand | `CCNA` | Switching |
| `Store-and-Forward vs Cut-Through` | Store-and-Forward checks full FCS CRC trailer dropping corrupt frames; Cut-Through forwards faster without full error check. | L2 Understand | `CCNA` | Switching |
| `Duplex Mismatch Symptom` | One side full-duplex + other half-duplex triggers late collisions, FCS errors, and sluggish throughput. | L4 Analyze | `CCNA` | Troubleshooting |
| `ARP (Address Resolution Protocol)` | Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses. | L2 Understand | `CCNA` | Address Resolution |
| `IPv6 Neighbor Discovery (ND)` | Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms). | L2 Understand | `CCNA` | IPv6 ND |
| `ARP Spoofing / Poisoning` | Attacker sends forged ARP replies linking the gateway IP to attacker's MAC to intercept LAN traffic (MITM). | L4 Analyze | `CompTIA-Sec+` | L2 Threats |
| `Star vs Mesh vs Spine-Leaf Topology` | Star=central switch; Mesh=n(n-1)/2 redundant paths; Spine-Leaf=2-tier uniform-latency data center fabric. | L2 Understand | `CCNA` | Topologies |
| `Full-Mesh Link Formula` | `n * (n - 1) / 2` links for `n` interconnected nodes. | L3 Apply | `CCNA` | Topologies |
| `Straight-Through vs Auto-MDIX` | Auto-MDIX automatically senses TX/RX pairs on modern Gigabit Ethernet ports. | L1 Remember | `CCNA` | Cabling |
| `CSMA/CD Role` | Legacy half-duplex Ethernet collision detection; eliminated on modern full-duplex switched links. | L2 Understand | `CCNA` | Ethernet |
| `Switch Initial Hardening Commands` | `hostname`, `enable secret`, `service password-encryption`, `banner motd`, `transport input ssh`. | L3 Apply | `CCNA` | Switch Config |
| ``enable secret` vs `enable password`` | `enable secret` hashes privileged exec password (`type 5/8/9`); `enable password` stores plaintext/weak reversible. | L2 Understand | `CCNA` | IOS Security |
| `Collision Domain vs Broadcast Domain` | Each switch port is its own collision domain; routers terminate broadcast domains (unless VLANs split them). | L2 Understand | `CCNA` | Switching |
| `Frame Check Sequence (FCS)` | 4-byte CRC trailer in Ethernet frames detecting corrupted bits in transit. | L1 Remember | `CCNA` | Data Link |
| `OUI (Organizationally Unique Identifier)` | First 3 bytes (24 bits) of a MAC identifying hardware manufacturer (IEEE assigned). | L1 Remember | `CCNA` | MAC |
| `Crosstalk vs EMI` | Crosstalk is bleed between adjacent copper pairs (reduced by twisting); EMI comes from motors/fluorescent fixtures. | L2 Understand | `CompTIA-A+` | Physical Layer |
| `WAN vs LAN vs MAN vs WLAN` | LAN=local building, WLAN=wireless LAN, MAN=metro city, WAN=wide-area across cities/continents. | L1 Remember | `CCNA` | Network Types |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Spider-Man Pointing Meme — ARP Spoofing Edition**  
> - *Naive / Broken Habit:* Two different MAC addresses replying to `Who has 192.168.1.1?` on the same LAN.  
> - *Cyber-First Engineering Standard:* Inspecting switch CAM tables, verifying OUI vendor prefixes, and catching MITM ARP poisoning at Layer 2.

### Tier 1 — Exceeding 100 m UTP Copper Attenuation Limit

```text
Run Cat6 UTP 250 m across campus parking lot instead of MMF/SMF fiber
```

> **Root Cause & Fix:** Copper suffers severe attenuation and EMI beyond 100 m; use Multi-Mode Fiber up to ~550 m or Single-Mode Fiber for km backbones.

### Tier 2 — Confusing L2 Switch Forwarding (MAC) vs L3 Routing (IP)

```text
Assume an L2 switch inspects destination IPv4 packets to pick switch ports
```

> **Root Cause & Fix:** Layer 2 switches forward strictly via destination **MAC** in their CAM table (flooding unknown unicasts/broadcasts); routers make L3 IP decisions.

### Tier 3 — Ignoring Duplicate IP->MAC Mappings in ARP Cache

```text
Two MACs bind to default gateway IP during slow network performance
```

> **Root Cause & Fix:** Classic ARP cache poisoning MITM redirecting LAN traffic through an attacker host.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-07/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 07`.

- **Question 1 Drill:** Which OSI Layer number (`1–7`) encapsulates **Ethernet Frames** with source/destination MAC addresses? (`__`)
- **Question 2 Drill:** How many total bits are in an IEEE 802.3 **MAC address** (`____`), and what do the first 24 bits identify?
- **Question 3 Drill:** What is the maximum standard copper run length in meters for **Cat6/Cat6a UTP** Ethernet? (`______ m`)

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-07/`):

```bash
python3 07-Network-Models-Physical-and-Ethernet-Switching/03-Data-Link-Ethernet-Switching-ARP-and-ND/code/lesson_demo.py
bash 07-Network-Models-Physical-and-Ethernet-Switching/02-Physical-Layer-Media-Number-Systems-and-Switch-CLI/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-07/test_lab.py -v && bash 0-student_files/unit-07/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — OSI & TCP/IP Encapsulation Decoder:** Map L1–L7 PDUs, headers, trailers, and protocols cleanly across sender/receiver stacks.
- **`case2` — Ethernet Switch CAM Table Simulator:** Simulate source-MAC learning, unknown-unicast flooding, same-port filtering, and forwarding.
- **`case3` — ARP Cache Spoofing Detector:** Identify duplicate or conflicting MAC bindings claiming the same gateway IPv4 address.
- **`case4` — Campus Physical Media & Mesh Calculator:** Choose Cat6a vs MMF vs SMF by distance/EMI and compute mesh link scaling.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-02/ch-07-unit-07.md).
