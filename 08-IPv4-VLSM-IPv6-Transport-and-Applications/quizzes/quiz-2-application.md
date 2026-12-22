# Unit 08 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols.

---

**1.** `[L3 · CCNA]` Compute network & broadcast addresses for `192.168.10.99/26`.

- **A.** .0 and .255
- **B.** .65 and .126
- **C.** .96 and .111
- **D.** .64 and .127

**2.** `[L3 · CCNA]` How many usable host IPs exist inside a `/27` IPv4 subnet?

- **A.** 30
- **B.** 14
- **C.** 62
- **D.** 126

**3.** `[L3 · CCNA]` Allocate VLSM from `10.20.0.0/24` for `LAN_A (100)`, `LAN_B (25)`, `WAN (2)`. Result?

- **A.** /26 (.0), /26 (.64), /28 (.128)
- **B.** /25 (.0), /27 (.128), /30 (.160)
- **C.** /30 (.0), /27 (.4), /25 (.36)
- **D.** /24, /25, /26

**4.** `[L3 · CCNA]` Compress `2001:0db8:0000:0000:0000:0042:0000:0001` validly.

- **A.** 2001::db8:42:0:1
- **B.** 2001:db8::42:0:1
- **C.** 2001:db8:0:0:0:42::1
- **D.** 2001:db8::42::1

**5.** `[L3 · CCNA]` What does `compute_ipv4_subnet('172.16.4.15/28')['wildcard']` return?

- **A.** 0.0.0.31
- **B.** 0.0.0.255
- **C.** 0.0.0.15
- **D.** 255.255.255.240

**6.** `[L4 · CCNA]` A workstation gets `169.254.99.4`, can ping `127.0.0.1`, and cannot reach the router. Diagnose!

- **A.** TCP port 443 blocked
- **B.** DHCP server unreachable / failed DORA (APIPA fallback)
- **C.** Nic driver broken
- **D.** Wrong DNS TXT

**7.** `[L4 · CCNA]` User can `ping 8.8.8.8` cleanly but browsing `example.com` fails! Which layer/service failed?

- **A.** Default gateway missing
- **B.** DNS name resolution (L7)
- **C.** VLAN mismatch
- **D.** Physical cable

**8.** `[L4 · CCNA]` Why is `192.168.10.64/26` rejected when configuring a PC's static IP?

- **A.** Used by IPv6
- **B.** Outside RFC 1918
- **C.** Reserved for DNS
- **D.** It is the Network ID (all host bits = 0), not a usable host

**9.** `[L4 · CCNA]` Inspect `2001:db8::1::5`. Why is this IPv6 notation illegal?

- **A.** db8 invalid hex
- **B.** Missing subnet mask
- **C.** Too short
- **D.** `::` may appear ONCE per address; double usage is ambiguous

**10.** `[L4 · CompTIA-Sec+]` Why does `design_small_campus(..., [22, 443, 23])` flag `hardened=False`?

- **A.** Port 22 must close
- **B.** Port 443 insecure
- **C.** Too few ports
- **D.** Port 23 (Telnet) exposes cleartext terminal sessions

**11.** `[L5 · CCNA]` Defend using `/31` (`RFC 3021`) instead of `/30` on point-to-point router fiber links.

- **A.** Allows 6 hosts
- **B.** Enables broadcasts
- **C.** Works without routers
- **D.** Doubles address efficiency (0 wasted IPs per link vs 50% waste on /30)

**12.** `[L5 · CCNA]` Choose TCP vs UDP for live encrypted hospital patient telemetry vs voice calls, justifying each.

- **A.** TCP for everything
- **B.** ICMP for both
- **C.** UDP for bank transfers
- **D.** UDP for low-latency voice/video; TCP for reliable files and TLS

**13.** `[L5 · CompTIA-Sec+]` A company connects internal database servers directly to public IPv4 without RFC 1918 + firewall/NAT. Critique.

- **A.** Improves DNS
- **B.** Saves electricity
- **C.** Exposes internal DB straight to internet scanners; keep on RFC 1918
- **D.** Recommended by CCNA

**14.** `[L5 · CCNA]` Why test `ping 127.0.0.1` -> `ping <gateway>` -> `ping <remote IP>` -> `nslookup <domain>` in exact order?

- **A.** nslookup fixes cables
- **B.** Pinging Google tests NIC driver first
- **C.** Random order works same
- **D.** Separates NIC stack -> LAN gateway -> WAN -> DNS deterministically

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L3 | `Cert: CCNA` | ITN U11 | Block size 64: 99 falls in [64..127]; .64 network, .127 broadcast. |
| **Q2** | **A** | L3 | `Cert: CCNA` | ITN U11 | 2^(32-27) - 2 = 32 - 2 = 30. |
| **Q3** | **B** | L3 | `Cert: CCNA` | ITN U11 | 100->/25 (0..127), 25->/27 (128..159), 2->/30 (160..163). |
| **Q4** | **B** | L3 | `Cert: CCNA` | ITN U12 | Use `::` ONLY once for the longest run of zero hextets. |
| **Q5** | **C** | L3 | `Cert: CCNA` | ITN U11 | Inverted /28 mask (255.255.255.240) = 0.0.0.15. |
| **Q6** | **B** | L4 | `Cert: CCNA` | ITN U11 | Loopback works (TCP/IP stack healthy), yet APIPA proves DHCP failed. |
| **Q7** | **B** | L4 | `Cert: CCNA` | ITN U15 | Raw IP reachability proves L1-L3 works; hostname failure isolates DNS. |
| **Q8** | **D** | L4 | `Cert: CCNA` | ITN U11 | Only `.65` through `.126` are assignable host addresses. |
| **Q9** | **D** | L4 | `Cert: CCNA` | ITN U12 | Two `::` markers make zero-hextet counts ambiguous. |
| **Q10** | **D** | L4 | `Cert: CompTIA-Sec+` | Hardening | Legacy cleartext protocols violate modern network security baselines. |
| **Q11** | **D** | L5 | `Cert: CCNA` | Subnetting | Point-to-point links need no network/broadcast overhead. |
| **Q12** | **D** | L5 | `Cert: CCNA` | Transport | Matches protocol guarantees to latency vs integrity requirements. |
| **Q13** | **C** | L5 | `Cert: CompTIA-Sec+` | Architecture | Private addressing + perimeter controls shrink public exposure. |
| **Q14** | **D** | L5 | `Cert: CCNA` | Methodology | Incremental boundary testing locates the exact failing hop. |
