# 2-Year High School CTE IT Security & Dual-Enrollment Scope & Sequence (`ITS/CIS 101–202`)

**Program:** High School Career & Technical Education (`CIP 11.1999.00` — IT Security / Network Security `15.1200.30`) & Community College Dual-Enrollment (`ITS/CIS 101–202`)  
**Model:** **2-Year / 900 Instructional Hours / 4 Semesters / 6.0 High School Credits (12–16 College CIS Credits)**  
**Instructional Balance:** ~40% Concept Architecture & Paper-First Analysis / ~60% Hands-On Bash, Python 3, Linux, Networking & SecOps Labs (`~360 hrs Classroom / ~540 hrs Lab`, matching the `1:1.5` classroom-to-lab cadence of [`26-27ITSecuritySS.pdf`](./reference/26-27ITSecuritySS.pdf))

---

## 1. Four-Semester Course Sequence (`900 Hours`)

| Course | Semester | Credits | Classroom | Lab | Total | Curriculum Units | Primary Standards & Credentials |
|---|---|---:|---:|---:|---:|---|---|
| **ITS/CIS 101** | Year 1 — Sem 1 | `1.5 HS` | `90 hrs` | `135 hrs` | `225 hrs` | **Units `01–04`** | CompTIA ITF+/Tech+ (`FC0-U61/U71`), CompTIA A+ (`220-1101/1102`), Shell/Bash Fundamentals & Scripting (`shell-bash.pdf`) |
| **ITS/CIS 102** | Year 1 — Sem 2 | `1.5 HS` | `90 hrs` | `135 hrs` | `225 hrs` | **Units `05–08`** | Red Hat RH124 & RH134 (`RHCSA EX200`), Cisco CCNA `Intro to Networks v7` (`200-301`) |
| **ITS/CIS 202A** | Year 2 — Sem 1 | `1.5 HS` | `90 hrs` | `135 hrs` | `225 hrs` | **Units `09–12`** | Cisco CCNA `SRWE v7.02` & `ENSA v7` (`200-301`), ADE Network Security `15.1200.30` |
| **ITS/CIS 202B** | Year 2 — Sem 2 | `1.5 HS` | `90 hrs` | `135 hrs` | `225 hrs` | **Units `13–16`** | CompTIA Security+ (`SY0-601/701`), EC-Council EHE (`112-52` / NICE KSAs), `roadmap.sh` Cyber Security & 2-Yr Capstone |
| **TOTAL** | **4 Semesters** | **`6.0 HS`** | **`360 hrs`** | **`540 hrs`** | **`900 hrs`** | **Units `01–16` (`80` Lessons)** | **8 Industry Cert Tracks (`>= 75%` Quiz Alignment)** |

---

## 2. Unit-by-Unit Scope & Sequence (`Units 01–16`)

### Year 1 — Semester 1 (`ITS/CIS 101`: Foundations, Hardware, OS & Shell/Bash — `225 hrs`)
- **Unit 01 (`55 hrs`):** Computing Foundations, Binary/Hex, Hardware Architecture, RAID/Storage, Peripherals & ESD/OSHA/EPA Safety (`ITF+ U1–3`, `A+ U1–3, 5, 10, 13`)
- **Unit 02 (`55 hrs`):** Operating Systems (Windows/Linux/macOS/Mobile), Virtualization (ESXi/Proxmox/VirtualBox), Hardening, DB/Licensing & Build-a-PC Capstone (`ITF+ U2, 5`, `A+ U4, 6–9, 12, 14–15`)
- **Unit 03 (`55 hrs`):** Shell & Bash Fundamentals: Navigation, `rwx`/`chmod`/`chown`/Special Bits, Links, Wildcards, Redirects, Pipes & `grep`/`sed`/`awk` (`Shell-Bash`, `RH124 U1–5, 7`)
- **Unit 04 (`60 hrs`):** Bash Scripting, Arrays, Conditionals, Loops, Functions, BRE/ERE Regex, `set -euo pipefail`, `trap`, `shellcheck` & Core CIA/Auth Hygiene (`Shell-Bash`, `RH134 U1`, `ITF+ U4–5`)

### Year 1 — Semester 2 (`ITS/CIS 102`: Linux SysAdmin & Network Foundations — `225 hrs`)
- **Unit 05 (`55 hrs`):** Linux Users/Groups/`sudo`, Process Control (`ps`/`top`/`jobs`), `systemd`, OpenSSH Ed25519 Hardening, `nmcli` & RPM/DNF/APT Packages (`RH124 U6, 8–12, 14`)
- **Unit 06 (`60 hrs`):** `cron`/`systemd` Timers, `tar`/`rsync`, `tuned`, `journald`/NTP, Storage/Stratis/VDO/NFS, Boot Repair, SELinux MAC, `firewalld`, Kickstart & Rootless Containers (`RH124 U13, 15`, `RH134 U2–14`)
- **Unit 07 (`55 hrs`):** Network Models (`OSI 7` vs. `TCP/IP 4`), Topologies, Copper/Fiber/Wireless Media, Number Systems, Switch CLI, Ethernet CAM & ARP/ND (`CCNA ITN U1–7, 9`)
- **Unit 08 (`55 hrs`):** IPv4 CIDR & Largest-First VLSM Subnetting, IPv6/SLAAC, ICMP (`ping`/`traceroute`), TCP/UDP, IANA Ports, Application Protocols (`DNS`/`DHCP`/`HTTP/S`/`NAS/SAN`) & Small Net Build (`CCNA ITN U8, 10–17`)

### Year 2 — Semester 1 (`ITS/CIS 202A`: Switching, Routing, Wireless & Enterprise Security — `225 hrs`)
- **Unit 09 (`55 hrs`):** Switched Networks, 802.1Q VLANs & Trunks, Inter-VLAN Routing (ROAS & L3 SVI), STP/RSTP Root Election & LACP EtherChannel (`CCNA SRWE U1–6`)
- **Unit 10 (`55 hrs`):** DHCPv4/SLAAC/DHCPv6, FHRP/HSRP, LAN Attacks & Switch Hardening (`Port-Sec`/`DAI`/`DHCP Snooping`), WLANs & `WPA3-SAE`/`EAP` (`CCNA SRWE U7–13`)
- **Unit 11 (`55 hrs`):** Router Forwarding, Longest-Prefix Match, AD, Static/Floating/Default Routes & Single-Area OSPFv2 Concepts/Config (`CCNA SRWE U14–16`, `CCNA ENSA U1–2`)
- **Unit 12 (`60 hrs`):** Perimeter Defense, `DMZ`, Ordered IPv4 ACLs, NAT/PAT, WAN/VPN/IPsec, QoS, `SNMPv3`/`NetFlow`, SDN/NFV & REST API Network Automation (`CCNA ENSA U3–14`)

### Year 2 — Semester 2 (`ITS/CIS 202B`: SecOps, Ethical Hacking, Cloud, GRC & Capstone — `225 hrs`)
- **Unit 13 (`55 hrs`):** CIA Triad, Threat Actors, OSINT (`VirusTotal`/`urlscan`/`WHOIS`), Social Engineering, IAM (`Kerberos`/`RADIUS`/`LDAP`/`SAML`/`OIDC`), Zero Trust & Cryptography/PKI (`Security+ U1–4, 6–7`)
- **Unit 14 (`55 hrs`):** Defense in Depth (`EDR`/`DLP`/`NGFW`/`IDS/IPS`), OWASP Top 10, Cloud Security (`SaaS/PaaS/IaaS`/`IaC`/`AWS/GCP/Azure`/`S3`), `SIEM`/`SOAR`, `ATT&CK`, `PICERL` DFIR & `RPO/RTO` DRP (`Security+ U5, 8–12`)
- **Unit 15 (`55 hrs`):** Ethical Hacking RoE, Kill Chain, Vuln Mgmt/CVSS, Discovery (`nmap`/`dig`), Sniffing, Password Audits, `LOLBAS`/`GTFOBins`, Web/Wireless/Mobile/IoT/OT Hardening & Reporting (`EC-Council EHE U1–12`)
- **Unit 16 (`60 hrs`):** Quantitative Risk (`SLE`/`ALE`), Governance (`NIST CSF`/`RMF`/`ISO 27001`/`CIS`), Compliance (`GDPR`/`HIPAA`/`PCI-DSS`/`SOX`/`FERPA`), Stakeholder Briefs, Security Automation (`Bash`/`Python`), CTFs & 2-Year Capstone (`Security+ U13–14`)

---

## 3. Work-Based Learning, CTSOs & Professional Skills

- **CTSO Alignment:** CyberPatriot practice & competition rounds (Units `01–06`, `13–16`), SkillsUSA regional/national IT & Cybersecurity events (Units `07–12`), NICE Challenge scenario sprints (Units `06, 12, 15`), and ethical Capture-The-Flag practice (`picoCTF`, `TryHackMe`, `HackTheBox` conceptual prep in Unit `16`).
- **2025 CTE Professional Skills (`1.A–9.C`):** Embedded in every unit guide and project rubric across technical runbooks (`1.A–1.C`), Blue/Red pair debugging (`2.A–2.C`), root-cause troubleshooting (`3.A–3.E`), security discipline (`4.A–4.F`), self-directed drills (`5.A–5.E`), accessible docs (`6.A–6.C`), agile incident coordination (`7.A–7.C`), ethical RoE & privacy law (`8.A–8.I`), and quantitative risk/budgeting (`9.A–9.C`).
