# Unit 11 — Routing Architecture, Static/Default Routes & Single-Area OSPFv2

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Volume 3: Enterprise Switching, Routing, Wireless & Perimeter Security**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** Cisco CCNA SRWE (U14–U16) + ENSA (U1–U2) -> CCNA 200-301 · Longest Prefix, Static/Floating & OSPFv2 SPF

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-11-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-11/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency

Backup ISP fiber goes live as a floating static route, yet traffic refuses to fail back cleanly—meanwhile, two core routers configured for Single-Area OSPFv2 stay stuck in `EXSTART` and never exchange routing tables because of a 1400-vs-1500 byte MTU mismatch! Today you master longest-prefix forwarding, Administrative Distance, floating static failover, and Dijkstra Shortest Path First OSPF engineering.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 11 ENGINEERING WORKFLOW                 |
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
| `11.1` | [Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF](./01-Routing-Concepts-Longest-Prefix-and-AD/readme.md) | CCNA SRWE U14 | [Plan](./01-Routing-Concepts-Longest-Prefix-and-AD/lesson-plan.md) · [Worksheet](./01-Routing-Concepts-Longest-Prefix-and-AD/student-lesson.md) · [Slides](./01-Routing-Concepts-Longest-Prefix-and-AD/slides/slides.md) |
| `11.2` | [IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes](./02-IPv4-IPv6-Static-Floating-and-Default-Routes/readme.md) | CCNA SRWE U15–U16 | [Plan](./02-IPv4-IPv6-Static-Floating-and-Default-Routes/lesson-plan.md) · [Worksheet](./02-IPv4-IPv6-Static-Floating-and-Default-Routes/student-lesson.md) · [Slides](./02-IPv4-IPv6-Static-Floating-and-Default-Routes/slides/slides.md) |
| `11.3` | [Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening](./03-Single-Area-OSPFv2-Concepts-and-Configuration/readme.md) | CCNA ENSA U1–U2 | [Plan](./03-Single-Area-OSPFv2-Concepts-and-Configuration/lesson-plan.md) · [Worksheet](./03-Single-Area-OSPFv2-Concepts-and-Configuration/student-lesson.md) · [Slides](./03-Single-Area-OSPFv2-Concepts-and-Configuration/slides/slides.md) |
| `11.4` | [Unit 11 Review, Vocabulary Terms, Bug Hunt & Routing Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA SRWE/ENSA Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `11.5` | [Applied Cases (case1–case4) & OSPF SPF Routing Solver Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA Routing Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 11.1 — Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF

**Standards:** `CCNA SRWE U14`  
**Summary:** Predict exact forwarding decisions using prefix specificity, AD hierarchy, and CEF hardware tables.

When engineers skip foundational mental models in `Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (11.1)
1. State the exact invariant or specification governing `Routing Table Anatomy, Longest-Prefix Match, Administrative Distance & CEF`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 11.2 — IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes

**Standards:** `CCNA SRWE U15–U16`  
**Summary:** Engineer deterministic branch paths, default gateways of last resort, and automatic floating backup failovers.

Building resilient systems means designing defensively at the boundary. In Lesson `11.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`11.2`)

```python
print("[Unit 11 Worked Demo] Longest Prefix Match Precedence")
candidates = [("10.0.0.0/8", 1), ("10.50.1.0/24", 110)]
print("Winner for 10.50.1.9:", max(candidates, key=lambda c: int(c[0].split("/")[1])))
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 11 Bash Demo] OSPF Passive-Default Check"
printf "passive-interface default\nrouter-id 1.1.1.1\n" | grep -q "passive-interface default" && echo "OSPF Edge Safe"
```

### Lesson 11.3 — Single-Area OSPFv2: LSDB, Dijkstra SPF, DR/BDR, Timers & Hardening

**Standards:** `CCNA ENSA U1–U2`  
**Summary:** Build multi-router dynamic OSPF topologies, tune 10Gbps reference bandwidth, secure neighbors, and suppress LAN Hellos.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 11 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-11/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 11.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 11`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Longest Prefix Match (LPM) Rule` | Routers ALWAYS pick the matching route with the longest subnet mask (`/32` -> `/24` -> `/0`) before checking AD or metric. | L1 Remember | `CCNA` | Routing |
| `Administrative Distance (AD)` | Trustworthiness rank of a routing source for identical prefixes: Connected `0`, Static `1`, eBGP `20`, OSPF `110`, RIP `120`. | L1 Remember | `CCNA` | Routing |
| `Floating Static Route` | Backup static route configured with higher AD (e.g. `ip route 0.0.0.0 0.0.0.0 203.0.113.2 150`) activated ONLY if primary OSPF/static drops. | L3 Apply | `CCNA` | Static Routing |
| `Default Route (`0.0.0.0/0` & `::/0`)` | Gateway of last resort matching all IPv4 or IPv6 destinations when no more-specific prefix exists. | L1 Remember | `CCNA` | Static Routing |
| `Host Route (`/32` or `/128`)` | Ultra-specific single-IP route winning LPM over all broader subnet prefixes. | L2 Understand | `CCNA` | Routing |
| `OSPFv2 Type & Multicast Addresses` | Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`. | L1 Remember | `CCNA` | OSPF |
| `OSPF Area 0 (`Backbone`)` | Single-area OSPFv2 places all participating routers inside backbone Area `0`. | L1 Remember | `CCNA` | OSPF |
| `OSPF Metric (`Cost = RefBW / BW`)` | Cumulative interface cost (`default RefBW = 100 Mbps`); raise `auto-cost reference-bandwidth 100000` so 1G/10G/100G differ! | L3 Apply | `CCNA` | OSPF |
| `Dijkstra Shortest Path First (SPF)` | Greedy graph algorithm computing shortest cumulative-cost path from each router to every network in the LSDB. | L2 Understand | `CCNA` | OSPF |
| `OSPF Neighbor Adjacency Prerequisites` | Must match: Area ID, Authentication, Hello/Dead intervals, IP subnet/mask, Interface MTU, and unique Router-IDs. | L4 Analyze | `CCNA` | OSPF |
| `OSPF Router-ID Election Priority` | 1) Explicit `router-id A.B.C.D`; 2) Highest active Loopback IP; 3) Highest active physical interface IP. | L2 Understand | `CCNA` | OSPF |
| `DR / BDR Election on Multiaccess LAN` | Reduces `O(N^2)` adjacencies via Designated/Backup Designated Router; highest OSPF priority (default 1) then Router-ID wins. | L2 Understand | `CCNA` | OSPF |
| ``passive-interface default` Hardening` | Stops OSPF Hello packets on access VLANs so rogue endpoints cannot inject spoofed LSAs or map topology. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| ``default-information originate`` | Advertises a router's static default route (`0.0.0.0/0`) into OSPF so internal routers learn internet exit dynamically. | L3 Apply | `CCNA` | OSPF |
| `OSPF Hello / Dead Default Timers` | Broadcast/P2P default Hello `10s`, Dead `40s` (`4x` Hello). | L1 Remember | `CCNA` | OSPF |
| `OSPF `EXSTART` Stuck Root Cause` | Usually an IP MTU mismatch between neighbors (e.g., 1500 vs 1400 on tunnel) stalling Database Description packets. | L4 Analyze | `CCNA` | OSPF |
| `Wildcard Mask (`255.255.255.255 - Netmask`)` | Inverse bitmask (`0` = must match, `1` = don't care) used in OSPF `network` commands and ACLs (e.g., `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | OSPF |
| `CEF (Cisco Express Forwarding)` | Hardware FIB + Adjacency tables forwarding packets cleanly without triggering slow per-packet CPU interrupts. | L2 Understand | `CCNA` | Routing |
| `Recursive vs Directly Connected Next-Hop` | Providing only next-hop IP requires two routing lookups; specifying exit-interface + next-hop IP resolves cleanly in 1 pass. | L2 Understand | `CCNA` | Static Routing |
| `OSPF LSA Flooding vs Distance Vector` | Each OSPF router builds an identical complete map (LSDB) and computes SPF locally, avoiding RIP counting-to-infinity loops. | L2 Understand | `CCNA` | OSPF |
| `OSPF Authentication (`MD5` / `HMAC-SHA`)` | Verifies router cryptographic signatures on OSPF packets to prevent forged route-injection attacks. | L3 Apply | `CompTIA-Sec+` | OSPF Security |
| ``show ip ospf neighbor` (`FULL` vs `2WAY`)` | `FULL` means full LSDB sync (normal with DR/P2P); `2WAY` is normal between two non-DR `DROTHER` routers. | L4 Analyze | `CCNA` | OSPF |
| `IPv6 Static Unicast (`ipv6 route`)` | Requires `ipv6 unicast-routing` enabled globally; multiaccess Ethernet links typically specify link-local next-hop + exit interface. | L3 Apply | `CCNA` | Static Routing |
| `Equal-Cost Multipath (ECMP)` | OSPF installs up to 4 (default) identical-cost paths simultaneously into the routing table for load balancing. | L2 Understand | `CCNA` | OSPF |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Distracted Boyfriend Meme — Routing Table Tie-Break**  
> - *Naive / Broken Habit:* Thinking lowest Administrative Distance beats everything in a routing table lookup.  
> - *Cyber-First Engineering Standard:* Realizing **Longest Prefix Match (`/28` beats `/24` beats `/0`) ALWAYS decides BEFORE Administrative Distance or Metric!**

### Tier 1 — Confusing Longest Prefix Match With Administrative Distance

```text
Assuming AD 1 `10.0.0.0/8` beats OSPF AD 110 `10.20.5.0/24` for `10.20.5.9`
```

> **Root Cause & Fix:** LPM wins FIRST! `/24` matches 24 bits vs `/8`, so OSPF wins every time unless both routes share the exact same prefix length.

### Tier 2 — OSPF Stalled in `INIT` / `EXSTART` State

```text
R1 MTU=1500 Hello=10  vs  R2 MTU=1400 Hello=30
```

> **Root Cause & Fix:** Hello/Dead timers and Area must match to pass INIT; MTU must match (or `mtu-ignore`) to pass EXSTART DBD exchange!

### Tier 3 — Missing `passive-interface default` on Access VLANs

```text
OSPF sends Hello multicast `224.0.0.5` out student Wi-Fi/workstation SVIs
```

> **Root Cause & Fix:** Attackers on LAN can spoof OSPF Hellos and inject rogue routes! Always enable `passive-interface default` and `no passive-interface` on router uplinks only.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-11/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 11`.

- **Question 1 Drill:** Given routes `10.10.0.0/16` (AD 1), `10.10.1.0/24` (AD 110), and `10.10.1.64/26` (AD 120), which route forwards packet `10.10.1.70`? (`_______________`)
- **Question 2 Drill:** Fill in default Cisco Administrative Distances: Connected (`_`), Static (`_`), OSPF (`___`), eBGP (`__`).
- **Question 3 Drill:** Which OSPF reference-bandwidth cost results on a 10 Gbps (`10,000 Mbps`) trunk under default `100 Mbps` (`auto-cost`) vs `100000` (`100 Gbps`)?

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-11/`):

```bash
python3 11-Routing-Static-Default-and-Single-Area-OSPFv2/01-Routing-Concepts-Longest-Prefix-and-AD/code/lesson_demo.py
bash 11-Routing-Static-Default-and-Single-Area-OSPFv2/03-Single-Area-OSPFv2-Concepts-and-Configuration/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-11/test_lab.py -v && bash 0-student_files/unit-11/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Longest-Prefix Forwarding Simulator:** Evaluate complex overlapping CIDR tables verifying LPM -> AD -> metric precedence.
- **`case2` — Dijkstra OSPF Shortest-Path Engine:** Calculate minimal cumulative link-cost trees across asymmetric multi-router topologies.
- **`case3` — OSPF Adjacency Mismatch Troubleshooter:** Diagnose stuck states across Area, Hello/Dead timers, subnet, MTU, and duplicate Router-IDs.
- **`case4` — ISP Dual-Homed Floating Static Lab:** Verify seamless failover from primary fiber AD 1 route to LTE backup AD 10 route.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-03/ch-11-unit-11.md).
