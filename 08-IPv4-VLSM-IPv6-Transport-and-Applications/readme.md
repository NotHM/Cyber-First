# Unit 08 — IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Volume 2: Red Hat Linux Administration & CCNA Networking Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** CCNA ITN v7 (U8, U10–17 -> 200-301) · cyber-security.pdf Subnetting, IP Terminology, Network Protocols, NAS/SAN

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-08-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-08/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Overlapping Subnet Collision & The `169.254` Mystery

Two branches get assigned overlapping `/24` blocks and drop half their traffic, while every workstation on Floor 3 suddenly shows `169.254.x.x`! Today you master binary CIDR masks, largest-first VLSM subnetting, IPv6 addressing, TCP vs UDP transport, IANA ports, and DNS/DHCP/HTTP/NAS/SAN fundamentals.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 08 ENGINEERING WORKFLOW                 |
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
| `8.1` | [IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting](./01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/readme.md) | CCNA ITN U8, U11 | [Plan](./01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/lesson-plan.md) · [Worksheet](./01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/student-lesson.md) · [Slides](./01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/slides/slides.md) |
| `8.2` | [IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)](./02-IPv6-Addressing-Router-Config-and-ICMP-Tools/readme.md) | CCNA ITN U10, U12–13 | [Plan](./02-IPv6-Addressing-Router-Config-and-ICMP-Tools/lesson-plan.md) · [Worksheet](./02-IPv6-Addressing-Router-Config-and-ICMP-Tools/student-lesson.md) · [Slides](./02-IPv6-Addressing-Router-Config-and-ICMP-Tools/slides/slides.md) |
| `8.3` | [TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening](./03-TCP-UDP-Ports-Application-Protocols-and-Hardening/readme.md) | CCNA ITN U14–17 | [Plan](./03-TCP-UDP-Ports-Application-Protocols-and-Hardening/lesson-plan.md) · [Worksheet](./03-TCP-UDP-Ports-Application-Protocols-and-Hardening/student-lesson.md) · [Slides](./03-TCP-UDP-Ports-Application-Protocols-and-Hardening/slides/slides.md) |
| `8.4` | [Unit 08 Review, Vocabulary Terms, Bug Hunt & CCNA ITN Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | CCNA ITN Comprehensive | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `8.5` | [Applied Cases (case1–case4) & Campus Network Design Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | CCNA ITN U17 Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 8.1 — IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting

**Standards:** `CCNA ITN U8, U11`  
**Summary:** Calculate CIDR network/broadcast/wildcard/usable ranges and pack largest-first VLSM blocks without overlap.

When engineers skip foundational mental models in `IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (8.1)
1. State the exact invariant or specification governing `IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 8.2 — IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)

**Standards:** `CCNA ITN U10, U12–13`  
**Summary:** Compress/expand 128-bit IPv6 addresses, distinguish `2000::/3` vs `fe80::/10`, configure basic router interfaces, and run `ping`/`traceroute`.

Building resilient systems means designing defensively at the boundary. In Lesson `8.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`8.2`)

```python
import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 08 Bash Demo] Exposed Port Inventory Filter"
printf "22/tcp SSH\n23/tcp Telnet\n443/tcp HTTPS\n" | grep -E "^(23)/" || true
```

### Lesson 8.3 — TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening

**Standards:** `CCNA ITN U14–17`  
**Summary:** Compare TCP 3-way handshake vs UDP, classify IANA port ranges, contrast NAS vs SAN storage, and harden small office routers.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 08 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-08/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 08.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 08`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `RFC 1918 Private IPv4 Ranges` | `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet). | L1 Remember | `CCNA` | IPv4 |
| `APIPA Link-Local Range` | `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply. | L1 Remember | `CCNA` | Troubleshooting |
| `Loopback Address IPv4 & IPv6` | `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire. | L1 Remember | `CCNA` | Loopback |
| `/26 Mask, Block Size & Usable Hosts` | Mask `255.255.255.192`, block `64`, usable `62` (`64 - 2`). | L3 Apply | `CCNA` | Subnetting |
| `VLSM Largest-First Rule` | Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. | L2 Understand | `CCNA` | VLSM |
| `Wildcard Mask Formula` | Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`). | L3 Apply | `CCNA` | Subnetting |
| `RFC 3021 `/31` Point-to-Point Links` | Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`. | L2 Understand | `CCNA` | Subnetting |
| `IPv6 Link-Local (`fe80::/10`)` | Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. | L2 Understand | `CCNA` | IPv6 |
| `IPv6 Global Unicast (`2000::/3`) vs ULA (`fc00::/7`)` | Global Unicast routes publicly; Unique Local (`fd00::/8`) serves internal private sites. | L2 Understand | `CCNA` | IPv6 |
| `IPv6 Shortening Rules` | Drop leading zeros in each 16-bit hextet and replace ONE contiguous block of all-zero hextets with `::`. | L3 Apply | `CCNA` | IPv6 |
| `TCP 3-Way Handshake` | `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams. | L1 Remember | `CCNA` | Transport |
| `TCP vs UDP Use Cases` | TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP). | L2 Understand | `CCNA` | Transport |
| `IANA Port Ranges (`0–65535`)` | `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral. | L1 Remember | `CCNA` | Ports |
| `Essential Well-Known Ports` | `22` SSH/SFTP, `53` DNS, `67/68` DHCP, `80` HTTP, `123` NTP, `443` HTTPS. | L1 Remember | `CCNA` | Ports |
| `Default Gateway Role` | Local router IP (`0.0.0.0/0` fallback) handling packets destined outside the host's own subnet. | L2 Understand | `CCNA` | Routing |
| `ICMP `ping` vs `traceroute`` | `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop. | L2 Understand | `CCNA` | Diagnostics |
| `IPv4 TTL / IPv6 Hop Limit` | Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops. | L2 Understand | `CCNA` | Network Layer |
| `DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`)` | `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification. | L2 Understand | `CCNA` | Application Layer |
| `NAS vs SAN Storage` | NAS (Network-Attached Storage) serves file-level SMB/NFS shares; SAN provides block-level iSCSI/Fibre Channel LUNs. | L2 Understand | `Roadmap-Cyber` | Storage |
| `DHCP vs Static IP` | DHCP assigns dynamic leases (`IP/Mask/GW/DNS`); servers/routers use static/reserved IPs. | L1 Remember | `CCNA` | Application |
| ``nslookup` / `dig` Purpose` | Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues. | L2 Understand | `Roadmap-Cyber` | Troubleshooting |
| ``netstat -an` / `ss -tulpn`` | Lists active listening TCP/UDP ports, connection states, and owning local processes. | L2 Understand | `Roadmap-Cyber` | Diagnostics |
| `Secure vs Cleartext Port Pairs` | Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP. | L2 Understand | `CompTIA-Sec+` | Hardening |
| `RFC 5737 Documentation IPs` | `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` reserved exclusively for safe lab docs/examples. | L1 Remember | `CCNA` | Addressing |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Confused Math Lady Meme — IPv4 Subnetting**  
> - *Naive / Broken Habit:* Guessing subnet boundaries by eyeballing decimal numbers and accidentally overlapping ranges.  
> - *Cyber-First Engineering Standard:* Sorting departments **largest-first**, aligning to $2^h$ block powers of two, and verifying zero overlap cleanly.

### Tier 1 — Assigning Network ID or Broadcast Address to a Host

```text
Configure server IP = `192.168.10.64/26` or `192.168.10.127/26`
```

> **Root Cause & Fix:** `.64` is the all-zero host Network ID and `.127` is the all-ones Broadcast address; usable hosts run strictly `.65` through `.126`!

### Tier 2 — Smallest-First VLSM Alignment Collision

```text
Allocate `/30` at `.0`, then try aligning `/25` at `.4` -> overlaps or wastes 124 IPs!
```

> **Root Cause & Fix:** Subnets MUST start on multiples of their block size (`0, 128`); always sort requirements **largest-first** so powers of two pack contiguously with zero overlap.

### Tier 3 — Treating TCP Like UDP or Opening Cleartext Protocols

```text
Leave port 21 (FTP) & port 23 (Telnet) open instead of SFTP/SSH (22)
```

> **Root Cause & Fix:** Cleartext protocols expose credentials to any passive wire tap; migrate to SSH/SFTP (22), HTTPS (443), and LDAPS (636).

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-08/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 08`.

- **Question 1 Drill:** For `192.168.10.99/26`, compute by hand: **Network ID**, **First Usable**, **Last Usable**, **Broadcast**, and **Usable Hosts** (`____`).
- **Question 2 Drill:** What IPv4 link-local prefix (`____________`) do Windows/macOS assign themselves when DHCP fails (`APIPA`)?
- **Question 3 Drill:** Write the 3-step TCP connection establishment handshake sequence (`_____ -> _________ -> _____`).

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-08/`):

```bash
python3 08-IPv4-VLSM-IPv6-Transport-and-Applications/01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/code/lesson_demo.py
bash 08-IPv4-VLSM-IPv6-Transport-and-Applications/03-TCP-UDP-Ports-Application-Protocols-and-Hardening/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-08/test_lab.py -v && bash 0-student_files/unit-08/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — VLSM Campus Subnet Allocator:** Pack multi-department host counts largest-first inside supernets with zero address overlap.
- **`case2` — CIDR, Wildcard & RFC 1918 Classifier:** Compute network/broadcast/mask/wildcard and distinguish Loopback, APIPA, RFC 1918, and Public IPs.
- **`case3` — IANA Port & Cleartext Protocol Auditor:** Classify System/Registered/Dynamic ports and flag insecure FTP/Telnet/HTTP exposures.
- **`case4` — IPv6 Compression & ICMP Fault Lab:** Shorten/expand IPv6 hextets and map `ping`/`traceroute` TTL expiry hops cleanly.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-02/ch-08-unit-08.md).
