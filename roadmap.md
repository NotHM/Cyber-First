# Cyber-First — 2-Year Curriculum Roadmap, Fast-Track & Complete Standards Crosswalk (`Units 01–16`)

**Program:** 2-Year High School CTE IT Security (`CIP 11.1999.00`) & Community College Dual-Enrollment (`ITS/CIS 101–202` · 900 Instructional Hours) — plus an **18-Week (90-Day) Core Fast-Track**  
**Hands-On Stack:** **Bash (`bash` / POSIX CLI)** + **Python 3 (`unittest`, zero third-party deps)** + **Offline Network/ACL/SIEM/Crypto Simulators** + **Photocopiable Paper-First Worksheets**  
**Archived Reference Blueprints:** [`0-documentation/reference/README.md`](./0-documentation/reference/README.md) (`26-27ITSecuritySS.pdf`, `cyber-security.pdf`, `shell-bash.pdf`)

---

## 1. Complete 4-Semester Progression (`Units 01–16` · `80` Lessons)

| Sem / Vol | Course | Primary Units | Scope & Sequence & Roadmap Coverage | Key Credentials |
|---|---|---|---|---|
| **Y1 Sem 1 · Vol 1** | `ITS/CIS 101` | **Units `01–04`** | CompTIA ITF+ (`FC0-U61/U71`), CompTIA A+ (`220-1101/1102` & `1201/1202`), Build-a-PC Capstone, full **Shell/Bash** CLI & Scripting Roadmap (`shell-bash.pdf`) | `CompTIA-ITF+`, `CompTIA-A+`, `Shell-Bash` |
| **Y1 Sem 2 · Vol 2** | `ITS/CIS 102` | **Units `05–08`** | Red Hat System Admin I & II (`RH124`/`RH134`), `systemd`, OpenSSH, SELinux, `firewalld`, Containers, Cisco CCNA `Intro to Networks` (`ITN` U1–17), VLSM & TCP/UDP | `RHCSA`, `CCNA`, `Shell-Bash` |
| **Y2 Sem 1 · Vol 3** | `ITS/CIS 202A` | **Units `09–12`** | Cisco CCNA `Switching, Routing & Wireless Essentials` (`SRWE` U1–16) & `Enterprise Networking, Security & Automation` (`ENSA` U1–14), VLANs/STP/OSPFv2/ACLs/NAT/IPsec/SDN | `CCNA`, `CompTIA-Sec+` |
| **Y2 Sem 2 · Vol 4** | `ITS/CIS 202B` | **Units `13–16`** | CompTIA Security+ (`SY0-601/701` U1–14), EC-Council Ethical Hacking Essentials (`112-52` U1–12 & NICE KSAs), DFIR, SIEM/SOAR, Cloud, GRC & 2-Year Capstone | `CompTIA-Sec+`, `EC-Council-EHE`, `Roadmap-Cyber` |

---

## 2. 18-Week (90-Day) Single-Semester Core Fast-Track View

Accelerated college or single-semester bootcamp cohorts can run **Cyber-First** across 18 weeks (`4` Quarters, prioritizing core labs `.1`–`.3` + capstone `.5` per block):

- **Quarter 1 (Weeks 1–4):** `Unit 01` (Hardware/Binary/Safety) -> `Unit 02` (OS/VMs/Hardening) -> `Unit 03` (Bash CLI/Permissions/Pipes) -> `Unit 04` (Bash Scripting/Regex)
- **Quarter 2 (Weeks 5–9):** `Unit 05` (Linux Users/SSH/Systemd) -> `Unit 06` (SELinux/Logs/Firewalld/Containers) -> `Unit 07` (OSI/Ethernet/ARP) -> `Unit 08` (IPv4 VLSM/IPv6/TCP-UDP)
- **Quarter 3 (Weeks 10–13):** `Unit 09` (VLANs/STP/EtherChannel) -> `Unit 10` (DHCP/Port-Sec/WLAN WPA3) -> `Unit 11` (Static/OSPFv2) -> `Unit 12` (ACLs/NAT/VPN/REST)
- **Quarter 4 (Weeks 14–18):** `Unit 13` (IAM/Zero Trust/Crypto/PKI) -> `Unit 14` (OWASP/Cloud/SIEM/DFIR) -> `Unit 15` (Ethical Hacking/Pentest/CVSS) -> `Unit 16` (GRC Risk/Compliance + Capstone)

---

## 3. Master Certification & External Roadmap Crosswalk (`>= 75%` Quiz Alignment)

Every unit's **Quiz 1**, **Quiz 2**, and **50-Question Mastery Exam** (`unit-test-50-answer-key.md`) guarantees **`>= 75%` (`>= 38/50`)** of items tagged directly with `Cert: <TOKEN>`:

| Token | Credential / Roadmap | Primary Units & Core Topics Covered |
|---|---|---|
| **`CompTIA-ITF+`** | **CompTIA ITF+ / Tech+ (`FC0-U61`/`U71`)** | Units `01, 02, 04`: Data types, binary/hex, hardware/storage, OS types, licensing, DB basics, networking intro, CIA triad |
| **`CompTIA-A+`** | **CompTIA A+ (`220-1101/1102`, `1201/1202`)** | Units `01, 02, 05, 07, 08`: PC hardware, PSU/ESD/OSHA/EPA, RAID, virtualization, Windows/macOS/Linux/mobile, 7-step troubleshooting, malware removal |
| **`Shell-Bash`** | **Shell & Bash Roadmap (`shell-bash.pdf`)** | Units `03, 04, 05, 06` (+ applied `07–16`): POSIX `rwx`, links, pipes/redirects, `grep`/`sed`/`awk`, arrays, loops, functions, ERE regex, `set -euo pipefail`, `trap`, `cron`/timers |
| **`RHCSA`** | **Red Hat RHCSA (`EX200` · `RH124`/`RH134`)** | Units `03, 05, 06`: Users/`sudo`, `systemd`, Ed25519 SSH, `nmcli`, RPM/DNF, `journald`/NTP, storage/NFS, SELinux contexts/booleans, `firewalld`, Kickstart & rootless containers |
| **`CCNA`** | **Cisco CCNA (`200-301` · ITN/SRWE/ENSA)** | Units `07, 08, 09, 10, 11, 12`: OSI/TCP-IP, Ethernet/ARP, CIDR/VLSM, IPv6/SLAAC, VLANs/Inter-VLAN, STP/EtherChannel, FHRP/Port-Sec/WLAN, OSPFv2, ACLs, NAT, IPsec, QoS, SDN/REST |
| **`CompTIA-Sec+`** | **CompTIA Security+ (`SY0-601`/`SY0-701`)** | Units `10, 12, 13, 14, 16` (+ foundations `04, 06`): Threat actors, OSINT, IAM/SSO/Zero Trust, AES-GCM/salted hashing/PKI, OWASP, Cloud/EDR/SIEM/SOAR, PICERL DFIR, RPO/RTO, Risk/GRC |
| **`EC-Council-EHE`** | **EC-Council Ethical Hacking Essentials (`112-52` & NICE KSAs)** | Units `14, 15`: Kill Chain, TTPs/IoCs, RoE, recon (`nmap`/`dig`), sniffing, password auditing, session hijacking, SQLi/XSS, wireless/mobile/IoT/OT security & pentest reporting |
| **`Roadmap-Cyber`** | **`roadmap.sh` Cyber Security (`cyber-security.pdf`)** | Units `01–16`: SIEM/SOAR, MITRE ATT&CK, Diamond Model, `tcpdump`/`Wireshark`/`dd`/`Autopsy`, VirusTotal/WHOIS, `LOLBAS`/`GTFOBins`/`WADCOMS`, AWS/GCP/Azure cloud, CTFs |

---

## 4. CTSO, Professional Skills & Academic Integration

- **Cybersecurity Competitions (CTSOs):** Every semester aligns hands-on hardening, Linux/Windows triage, packet forensics, and ethical CTF skills with **CyberPatriot**, **SkillsUSA Cybersecurity**, **picoCTF**, **NICE Challenge**, and **AFCEA-style cyber defense sprints** ([`0-documentation/cte-scope-and-sequence.md`](./0-documentation/cte-scope-and-sequence.md)).
- **2025 CTE Professional Skills (`1.A–9.C`):** Complex communication (incident runbooks & executive briefs), collaboration (Blue/Purple pair debugging), critical thinking (tiered `bug-hunt`s), legal/ethical compliance (RoE & privacy laws), and financial risk math (`SLE`, `ALE`, budget prioritization).
- **Applied Math & Technical Writing:** Binary/hex place values, $2^n$ VLSM subnetting, RAID overhead formulas, Z-score SIEM anomaly thresholds, CVSS/ALE risk scoring, and clean technical incident reports.
