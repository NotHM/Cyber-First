# Unit 12 — Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Volume 3: Enterprise Switching, Routing, Wireless & Perimeter Security**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** Cisco CCNA ENSA (U3–U14) -> CCNA 200-301 · ACLs, NAT/PAT, IPsec, QoS, SNMPv3/Syslog & REST SDN

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-12-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-12/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak

An engineer adds `DENY attacker_ip 443` to the bottom of a border Extended ACL, unaware that line 1 already contains `PERMIT ANY -> Web_Subnet 443`—while internal core switches broadcast `SNMP public` read/write community strings across unsegmented links! Today you master top-down ACL logic and shadow detection, NAT/PAT overload, Site-to-Site IPsec VPNs, QoS DSCP marking, SNMPv3/Syslog telemetry, and declarative REST network automation.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 12 ENGINEERING WORKFLOW                 |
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
| `12.1` | [DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT](./01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/readme.md) | CCNA ENSA U3–U7 | [Plan](./01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/lesson-plan.md) · [Worksheet](./01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/student-lesson.md) · [Slides](./01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/slides/slides.md) |
| `12.2` | [WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)](./02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/readme.md) | CCNA ENSA U8–U11 | [Plan](./02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/lesson-plan.md) · [Worksheet](./02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/student-lesson.md) · [Slides](./02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/slides/slides.md) |
| `12.3` | [Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation](./03-Enterprise-Design-SDN-and-REST-Automation/readme.md) | CCNA ENSA U12–U14 | [Plan](./03-Enterprise-Design-SDN-and-REST-Automation/lesson-plan.md) · [Worksheet](./03-Enterprise-Design-SDN-and-REST-Automation/student-lesson.md) · [Slides](./03-Enterprise-Design-SDN-and-REST-Automation/slides/slides.md) |
| `12.4` | [Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA ENSA Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `12.5` | [Applied Cases (case1–case4) & Perimeter ACL/NAT/SDN Verifier Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA ENSA Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 12.1 — DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT

**Standards:** `CCNA ENSA U3–U7`  
**Summary:** Filter border traffic accurately with ordered top-down ACLs, eliminate dead/shadowed rules, and multiplex private IPs via PAT.

When engineers skip foundational mental models in `DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (12.1)
1. State the exact invariant or specification governing `DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 12.2 — WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)

**Standards:** `CCNA ENSA U8–U11`  
**Summary:** Encrypt WAN tunnels via IKEv2/IPsec ESP, prioritize voice via QoS DSCP, and harden telemetry with NTP/Syslog/SNMPv3 authPriv.

Building resilient systems means designing defensively at the boundary. In Lesson `12.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`12.2`)

```python
print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 12 Bash Demo] SNMPv3 authPriv Policy Audit"
printf "snmp-server group SEC v3 authPriv\n" | grep -q "authPriv" && echo "SNMPv3 Encrypted Telemetry Active"
```

### Lesson 12.3 — Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation

**Standards:** `CCNA ENSA U12–U14`  
**Summary:** Separate SDN control vs forwarding planes and automate multi-device configs safely with REST APIs and idempotent code.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 12 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-12/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 12.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 12`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `ACL Top-Down First-Match & Implicit Deny` | Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom. | L2 Understand | `CCNA` | ACLs |
| `Standard vs Extended ACL Numbers & Logic` | Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source). | L1 Remember | `CCNA` | ACLs |
| `Shadowed ACL Rule Defect` | A specific `deny`/`permit` line sitting below an earlier broader `ANY` or identical match is NEVER reached. | L4 Analyze | `CompTIA-Sec+` | ACLs |
| `Stateful Inspection vs Stateless ACL` | Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. | L2 Understand | `CCNA` | Firewalls |
| `DMZ (Screened Subnet) Purpose` | Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. | L2 Understand | `CompTIA-Sec+` | Architecture |
| `Inside Local vs Inside Global NAT Address` | `Inside Local` = private RFC1918 LAN IP (`192.168.1.10`); `Inside Global` = public routable IP representing that host to the internet. | L1 Remember | `CCNA` | NAT |
| `PAT (NAT Overload)` | Maps thousands of private `(IP, source_port)` sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. | L2 Understand | `CCNA` | NAT |
| `Static 1:1 NAT vs Dynamic NAT` | Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. | L2 Understand | `CCNA` | NAT |
| `IPsec `ESP (Proto 50)` vs `AH (Proto 51)`` | ESP provides confidentiality (encryption) + integrity/auth; AH provides integrity/auth ONLY with NO encryption. | L1 Remember | `CompTIA-Sec+` | VPN |
| `IPsec Tunnel Mode vs Transport Mode` | Tunnel Mode encrypts original IP header + wraps a new public IP header (gateway-to-gateway VPNs); Transport encrypts payload only (host-to-host). | L2 Understand | `CCNA` | VPN |
| `IKEv2 (`UDP 500/4500`) Phase Role` | Negotiates IPsec security associations (SAs) and shares symmetric session keys cleanly across NAT (`NAT-T 4500`). | L2 Understand | `CCNA` | VPN |
| `QoS Marking (`DSCP EF 46`) & Queuing` | Tags latency-sensitive VoIP packets (`Expedited Forwarding`) to enter priority queues (`LLQ`) ahead of bulk file backups. | L2 Understand | `CCNA` | QoS |
| `Traffic Policing vs Shaping` | `Policing` abruptly drops excess packets above rate limits; `Shaping` buffers and delays excess bursts smoothly into queues. | L2 Understand | `CCNA` | QoS |
| `Syslog Severity Levels (`0–7`)` | `0` Emergency (worst), `1` Alert, `2` Critical, `3` Error, `4` Warning, `5` Notice, `6` Informational, `7` Debug. | L1 Remember | `CCNA` | Telemetry |
| `SNMPv3 `authPriv` Security Level` | Enforces BOTH SHA cryptographic message authentication AND AES payload encryption, replacing cleartext v1/v2c community strings. | L3 Apply | `CompTIA-Sec+` | Telemetry |
| `NTP Importance in Forensics` | Synchronizes router/switch/SIEM clocks precisely via UDP 123 so log timestamps align during multi-host incident timelines. | L2 Understand | `CompTIA-Sec+` | Telemetry |
| `NetFlow / IPFIX Telemetry` | Collects IP flow metadata (src/dst IP, ports, bytes, timestamps) to spot exfiltration spikes and C2 beacons without full packet capture. | L2 Understand | `Roadmap-Cyber` | Telemetry |
| `CDP vs LLDP` | CDP is Cisco-proprietary L2 neighbor discovery; LLDP (`802.1AB`) is vendor-neutral. Disable both on untrusted internet-facing ports! | L1 Remember | `CCNA` | Management |
| `Spine-Leaf vs Three-Tier Design` | Three-Tier splits Core/Distribution/Access vertically; Data-Center Spine-Leaf meshes every Leaf to every Spine for uniform low-latency east-west hops. | L2 Understand | `CCNA` | Design |
| `SDN Separation of Planes` | Decouples distributed Packet-Forwarding (`Data Plane`) from centralized programmable logic (`Control Plane`). | L2 Understand | `CCNA` | SDN |
| `REST API (`GET/POST/PUT/DELETE` + JSON)` | Stateless HTTPS APIs used by SDN controllers and Ansible/Python scripts to query and push structured network intent. | L2 Understand | `CCNA` | Automation |
| `Idempotency in Network Automation` | Running an Ansible/Python automation playbook 1 time or 10 times converges the network to the EXACT same compliant state with zero duplicates. | L2 Understand | `CCNA` | Automation |
| `MPLS & SD-WAN WAN Evolution` | MPLS switches ISP frames quickly via labels; SD-WAN overlays encrypted IPsec tunnels dynamically across fiber, broadband, and 5G. | L2 Understand | `CCNA` | WAN |
| `Standard `established` Keyword Defense` | Matches return TCP packets with ACK/RST bits set so stateless ACLs permit outbound user replies without opening inbound SYN ports. | L3 Apply | `CCNA` | ACLs |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Two Buttons / Brain Meme — ACL Placement & Order**  
> - *Naive / Broken Habit:* Appending `deny ip host 198.51.100.99 any` BELOW `permit tcp any 10.60.1.0 0.0.0.255 eq 443`.  
> - *Cyber-First Engineering Standard:* Placing specific `deny` rules FIRST (`top-down first-match`), remembering the invisible `implicit deny any`, and checking shadowed lines before push!

### Tier 1 — Forgetting Implicit `deny any` at Bottom of ACL

```text
access-list 101 permit tcp any host 10.60.1.10 eq 443  # nothing else!
```

> **Root Cause & Fix:** Every ACL ends with an invisible `deny ip any any`! Putting ONLY one permit rule blocks ALL other outbound/return/DNS traffic.

### Tier 2 — Shadowed Deny Rule Placed After Broad Permit

```text
10 permit tcp any any eq 443
20 deny tcp host 203.0.113.8 any eq 443
```

> **Root Cause & Fix:** ACLs match strictly TOP-DOWN and stop on first hit; line 20 is dead code (`shadowed`), letting the attacker right through!

### Tier 3 — Deploying Cleartext SNMPv2c `public`/`private` in Production

```text
snmp-server community private RW
```

> **Root Cause & Fix:** SNMPv2c sends community strings in plain cleartext and `RW` lets anyone who sniffs it overwrite router configs! Enforce `SNMPv3 authPriv`.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-12/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 12`.

- **Question 1 Drill:** Trace Extended ACL rule order: Rule 0=`PERMIT ANY -> 10.60.1.0/24:443`, Rule 1=`DENY 198.51.100.44 -> 10.60.1.0/24:443`. Packet from `198.51.100.44` to `10.60.1.10:443` is `________`.
- **Question 2 Drill:** Where do Standard ACLs (`src IP only`) go (`____________________`) vs. Extended ACLs (`______________________`)?
- **Question 3 Drill:** Which SNMP version provides BOTH authentication AND encryption (`authPriv`) instead of cleartext community strings? (`______`)

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-12/`):

```bash
python3 12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/code/lesson_demo.py
bash 12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-12/test_lab.py -v && bash 0-student_files/unit-12/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — First-Match ACL & Implicit-Deny Simulator:** Evaluate packet flows against ordered L3/L4 rules returning exact matched rule or implicit DENY.
- **`case2` — ACL Shadow-Rule Dead-Code Auditor:** Flag unreachable ACL entries masked by broader preceding `ANY` or identical rules.
- **`case3` — NAT/PAT Session Multiplex Tracker:** Map private `(inside_local, port)` pairs deterministically onto shared public PAT translations.
- **`case4` — SNMPv3, IPsec & REST SDN Policy Checker:** Enforce `authPriv` telemetry and declarative JSON/REST status validation.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-03/ch-12-unit-12.md).
