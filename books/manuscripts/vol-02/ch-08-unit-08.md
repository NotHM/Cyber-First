# Chapter 8: IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** CCNA ITN v7 (U8, U10–17 -> 200-301) · cyber-security.pdf Subnetting, IP Terminology, Network Protocols, NAS/SAN

## Opening Case & Architecture

Two branches get assigned overlapping `/24` blocks and drop half their traffic, while every workstation on Floor 3 suddenly shows `169.254.x.x`! Today you master binary CIDR masks, largest-first VLSM subnetting, IPv6 addressing, TCP vs UDP transport, IANA ports, and DNS/DHCP/HTTP/NAS/SAN fundamentals.

:::meme
**Confused Math Lady Meme — IPv4 Subnetting**  
- *Broken Approach:* Guessing subnet boundaries by eyeballing decimal numbers and accidentally overlapping ranges.  
- *Engineering Standard:* Sorting departments **largest-first**, aligning to $2^h$ block powers of two, and verifying zero overlap cleanly.
:::

## Lessons Overview

- **8.1 — IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting:** Calculate CIDR network/broadcast/wildcard/usable ranges and pack largest-first VLSM blocks without overlap.
- **8.2 — IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`):** Compress/expand 128-bit IPv6 addresses, distinguish `2000::/3` vs `fe80::/10`, configure basic router interfaces, and run `ping`/`traceroute`.
- **8.3 — TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening:** Compare TCP 3-way handshake vs UDP, classify IANA port ranges, contrast NAS vs SAN storage, and harden small office routers.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. For `192.168.10.99/26`, compute by hand: **Network ID**, **First Usable**, **Last Usable**, **Broadcast**, and **Usable Hosts** (`____`).
2. What IPv4 link-local prefix (`____________`) do Windows/macOS assign themselves when DHCP fails (`APIPA`)?
3. Write the 3-step TCP connection establishment handshake sequence (`_____ -> _________ -> _____`).
4. **Trace/Refactor:** Given `H_usable = 2^(32 - prefix) - 2`, compute usable hosts for `/24` (`____`), `/26` (`____`), `/27` (`____`), and `/30` (`____`), and explain `/31` RFC 3021.
5. **Proof/Rationale:** Allocate non-overlapping VLSM subnets inside `10.20.0.0/24` for `LAN_A (100 hosts)`, `LAN_B (25 hosts)`, and `WAN (2 hosts)`, justifying in 2 columns why you MUST allocate largest host count first.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Assigning Network ID or Broadcast Address to a Host:** `Configure server IP = `192.168.10.64/26` or `192.168.10.127/26`` — `.64` is the all-zero host Network ID and `.127` is the all-ones Broadcast address; usable hosts run strictly `.65` through `.126`!
2. **Tier 2 — Smallest-First VLSM Alignment Collision:** `Allocate `/30` at `.0`, then try aligning `/25` at `.4` -> overlaps or wastes 124 IPs!` — Subnets MUST start on multiples of their block size (`0, 128`); always sort requirements **largest-first** so powers of two pack contiguously with zero overlap.
3. **Tier 3 — Treating TCP Like UDP or Opening Cleartext Protocols:** `Leave port 21 (FTP) & port 23 (Telnet) open instead of SFTP/SSH (22)` — Cleartext protocols expose credentials to any passive wire tap; migrate to SSH/SFTP (22), HTTPS (443), and LDAPS (636).
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `RFC 1918 Private IPv4 Ranges` | `10.0.0.0/8`, `172.16.0.0/12` (`.16`–`.31`), and `192.168.0.0/16` (require NAT to reach public Internet). | `CCNA` |
| `APIPA Link-Local Range` | `169.254.0.0/16` — self-assigned automatically when a host's DHCP request receives no reply. | `CCNA` |
| `Loopback Address IPv4 & IPv6` | `127.0.0.1` (`127.0.0.0/8`) in IPv4; `::1` in IPv6 — tests local TCP/IP stack without hitting wire. | `CCNA` |
| `/26 Mask, Block Size & Usable Hosts` | Mask `255.255.255.192`, block `64`, usable `62` (`64 - 2`). | `CCNA` |
| `VLSM Largest-First Rule` | Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. | `CCNA` |
| `Wildcard Mask Formula` | Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`). | `CCNA` |
| `RFC 3021 `/31` Point-to-Point Links` | Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`. | `CCNA` |
| `IPv6 Link-Local (`fe80::/10`)` | Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. | `CCNA` |
| `IPv6 Global Unicast (`2000::/3`) vs ULA (`fc00::/7`)` | Global Unicast routes publicly; Unique Local (`fd00::/8`) serves internal private sites. | `CCNA` |
| `IPv6 Shortening Rules` | Drop leading zeros in each 16-bit hextet and replace ONE contiguous block of all-zero hextets with `::`. | `CCNA` |
| `TCP 3-Way Handshake` | `SYN -> SYN-ACK -> ACK` establishes sequence numbers and reliable bidirectional byte streams. | `CCNA` |
| `TCP vs UDP Use Cases` | TCP guarantees ordered reliable delivery (HTTPS, SSH); UDP offers low-latency datagrams (DNS, DHCP, NTP, VoIP). | `CCNA` |
| `IANA Port Ranges (`0–65535`)` | `0–1023` Well-Known, `1024–49151` Registered, `49152–65535` Dynamic/Ephemeral. | `CCNA` |
| `Essential Well-Known Ports` | `22` SSH/SFTP, `53` DNS, `67/68` DHCP, `80` HTTP, `123` NTP, `443` HTTPS. | `CCNA` |
| `Default Gateway Role` | Local router IP (`0.0.0.0/0` fallback) handling packets destined outside the host's own subnet. | `CCNA` |
| `ICMP `ping` vs `traceroute`` | `ping` sends Echo Request/Reply to test reachability; `traceroute` increments TTL `1, 2, 3...` to map every router hop. | `CCNA` |
| `IPv4 TTL / IPv6 Hop Limit` | Decremented by 1 at every router hop; packet drops at 0 with ICMP Time Exceeded—stops L3 routing loops. | `CCNA` |
| `DNS Record Types (`A`, `AAAA`, `MX`, `PTR`, `TXT`)` | `A`=IPv4, `AAAA`=IPv6, `MX`=mail exchange, `PTR`=reverse IP->name, `TXT`=SPF/DKIM/verification. | `CCNA` |
| `NAS vs SAN Storage` | NAS (Network-Attached Storage) serves file-level SMB/NFS shares; SAN provides block-level iSCSI/Fibre Channel LUNs. | `Roadmap-Cyber` |
| `DHCP vs Static IP` | DHCP assigns dynamic leases (`IP/Mask/GW/DNS`); servers/routers use static/reserved IPs. | `CCNA` |
| ``nslookup` / `dig` Purpose` | Queries DNS servers directly to isolate hostname resolution failures from browser/TCP issues. | `Roadmap-Cyber` |
| ``netstat -an` / `ss -tulpn`` | Lists active listening TCP/UDP ports, connection states, and owning local processes. | `Roadmap-Cyber` |
| `Secure vs Cleartext Port Pairs` | Use `22` SFTP over `21` FTP; `22` SSH over `23` Telnet; `443` HTTPS over `80` HTTP. | `CompTIA-Sec+` |
| `RFC 5737 Documentation IPs` | `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` reserved exclusively for safe lab docs/examples. | `CCNA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 08 Chapter](../../../08-IPv4-VLSM-IPv6-Transport-and-Applications/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-08/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 08 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`For `192.168.10.99/26`, compute by hand: **Network ID**, **First Usable**, **Last Usable**, **Broadcast**, and **Usable Hosts** (`____`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Assigning Network ID or Broadcast Address to a Host` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `CCNA`) — IPv4 uses four 8-bit octets = 32 bits.
- **Q2:** `D` (L1, `CCNA`) — 24 network bits = 255.255.255.0.
- **Q3:** `D` (L1, `CCNA`) — 127.0.0.1 is standard IPv4 loopback.
- **Q4:** `A` (L1, `CCNA`) — SSH runs on TCP port 22.
- **Q5:** `C` (L1, `CCNA`) — HTTP runs on TCP 80.
- Full 50-question key: `08-IPv4-VLSM-IPv6-Transport-and-Applications/quizzes/unit-test-50-answer-key.md`.
:::
