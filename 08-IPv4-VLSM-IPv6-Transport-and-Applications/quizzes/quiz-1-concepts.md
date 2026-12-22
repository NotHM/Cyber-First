# Unit 08 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols.

---

**1.** `[L1 · CCNA]` Which IPv4 prefix is self-assigned when DHCP fails (`APIPA`)?

- **A.** 192.168.0.0/16
- **B.** 169.254.0.0/16
- **C.** 127.0.0.0/8
- **D.** 172.16.0.0/12

**2.** `[L1 · CCNA]` Which range is NOT an RFC 1918 private IPv4 address block?

- **A.** 10.0.0.0/8
- **B.** 172.16.0.0/12
- **C.** 192.0.2.0/24
- **D.** 192.168.0.0/16

**3.** `[L1 · CCNA]` How many bits are in an IPv6 address?

- **A.** 32 bits
- **B.** 128 bits
- **C.** 48 bits
- **D.** 64 bits

**4.** `[L1 · CCNA]` Which IPv6 address represents the loopback host?

- **A.** fe80::1
- **B.** ff02::1
- **C.** ::1
- **D.** 2001::1

**5.** `[L1 · CCNA]` Which transport protocol guarantees ordered, acknowledged byte streams?

- **A.** UDP
- **B.** TCP
- **C.** ARP
- **D.** ICMP

**6.** `[L1 · CCNA]` Which well-known port does HTTPS use by default?

- **A.** 22
- **B.** 80
- **C.** 443
- **D.** 53

**7.** `[L1 · CCNA]` Which well-known port does DNS use?

- **A.** 123
- **B.** 67
- **C.** 22
- **D.** 53

**8.** `[L2 · CCNA]` How does `traceroute` discover each intermediate router hop?

- **A.** Connects via SSH
- **B.** Pings 255.255.255.255
- **C.** Reads ARP table
- **D.** Sends packets with TTL incrementing 1, 2, 3...

**9.** `[L2 · Roadmap-Cyber]` What does `NAS` deliver compared with `SAN`?

- **A.** Identical
- **B.** NAS lacks Ethernet
- **C.** File-level shares (SMB/NFS) vs SAN block-level disks (iSCSI/FC)
- **D.** SAN only stores audio

**10.** `[L1 · CCNA]` What range defines IANA Well-Known (System) ports?

- **A.** 1–100
- **B.** 0–1023
- **C.** 1024–49151
- **D.** 49152–65535

**11.** `[L2 · CCNA]` Why must VLSM allocations sort subnet host needs largest-first?

- **A.** Makes masks decimal
- **B.** Required by Ethernet cables
- **C.** Prevents unaligned overlap and minimizes wasted blocks
- **D.** Speeds up ARP

**12.** `[L1 · CCNA]` Which IPv6 prefix identifies non-routable Link-Local interface addresses?

- **A.** fc00::/7
- **B.** 2000::/3
- **C.** ff00::/8
- **D.** fe80::/10

**13.** `[L2 · CCNA]` What stops Layer 3 IPv4 packets from looping forever around misconfigured routers?

- **A.** TTL (Time-to-Live) counter
- **B.** Subnet mask
- **C.** TCP port
- **D.** MAC table

**14.** `[L2 · CompTIA-Sec+]` Which protocol must replace Telnet (port 23) and FTP (port 21) on hardened networks?

- **A.** HTTP & DNS
- **B.** ICMP
- **C.** SSH & SFTP (port 22)
- **D.** SNMPv1 & TFTP

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: CCNA` | ITN U11 | 169.254.0.0/16 indicates missing DHCP responses. |
| **Q2** | **C** | L1 | `Cert: CCNA` | ITN U11 | 192.0.2.0/24 is RFC 5737 TEST-NET documentation space. |
| **Q3** | **B** | L1 | `Cert: CCNA` | ITN U12 | IPv6 uses 128-bit addresses (eight 16-bit hex groups). |
| **Q4** | **C** | L1 | `Cert: CCNA` | ITN U12 | ::1 is IPv6 loopback equivalent to 127.0.0.1. |
| **Q5** | **B** | L1 | `Cert: CCNA` | ITN U14 | TCP handles reliability, sequence numbers, and ACKs. |
| **Q6** | **C** | L1 | `Cert: CCNA` | ITN U15 | HTTPS runs over TCP port 443. |
| **Q7** | **D** | L1 | `Cert: CCNA` | ITN U15 | DNS uses port 53 (UDP queries / TCP zone transfers). |
| **Q8** | **D** | L2 | `Cert: CCNA` | ITN U13 | Routers drop TTL=0 and reply with ICMP Time Exceeded. |
| **Q9** | **C** | L2 | `Cert: Roadmap-Cyber` | Storage | NAS mounts shared filesystems; SAN exposes raw block LUNs. |
| **Q10** | **B** | L1 | `Cert: CCNA` | ITN U14 | Ports 0-1023 require elevated privilege on Unix/Linux. |
| **Q11** | **C** | L2 | `Cert: CCNA` | ITN U11 | Power-of-2 blocks align cleanly descending. |
| **Q12** | **D** | L1 | `Cert: CCNA` | ITN U12 | fe80::/10 addresses exist on every active IPv6 link. |
| **Q13** | **A** | L2 | `Cert: CCNA` | ITN U8 | Every hop decrements TTL by 1 and drops at 0. |
| **Q14** | **C** | L2 | `Cert: CompTIA-Sec+` | Hardening | SSH and SFTP encrypt credentials and payloads. |
