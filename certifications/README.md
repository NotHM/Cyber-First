# Cyber-First — 8-Certification Preparation Hub & CLI Drills

Every **Cyber-First** Quiz 1, Quiz 2, and 50-Question Mastery Exam (`Units 01–16`) aligns **`>= 75%` (`>= 38/50`)** directly to testable domains across these **8 industry credentials and technical roadmaps**:

| Token | Exam / Roadmap | Units | Study Focus & CLI Drill Command |
|---|---|---|---|
| `CompTIA-ITF+` | **CompTIA ITF+ / Tech+ (`FC0-U61`/`U71`)** | `01, 02, 04` | Notational systems, computing hardware, OS types, software licensing, DBs, networking & CIA triad — `python3 tools/cert_drill.py --exam itf-plus` |
| `CompTIA-A+` | **CompTIA A+ (`220-1101/1102`, `1201/1202`)** | `01, 02, 05, 07, 08` | Motherboards/CPU/RAM/PSU, RAID, ESD/OSHA/EPA, virtualization, Windows/Linux/macOS/mobile, 7-step troubleshooting — `python3 tools/cert_drill.py --exam a-plus` |
| `Shell-Bash` | **`roadmap.sh` Shell / Bash** | `03, 04, 05, 06` | `rwx`/`chmod`/`chown`, redirections/pipes, `grep`/`sed`/`awk`, arrays, loops, functions, ERE regex, `set -euo pipefail`, `trap`, `cron`/systemd — `python3 tools/cert_drill.py --exam shell-bash` |
| `RHCSA` | **Red Hat RHCSA (`EX200` `RH124`/`RH134`)** | `03, 05, 06` | Users/`sudo`, `systemd`, Ed25519 SSH, `nmcli`, RPM/DNF, `journald`/NTP, storage/NFS, SELinux contexts/booleans, `firewalld`, Kickstart & containers — `python3 tools/cert_drill.py --exam rhcsa` |
| `CCNA` | **Cisco CCNA (`200-301` ITN/SRWE/ENSA)** | `07–12` | OSI/TCP-IP, Ethernet/ARP, CIDR/VLSM, IPv6, VLANs/STP/EtherChannel, FHRP/Port-Sec/WLAN, OSPFv2, ACLs, NAT, IPsec, QoS, REST SDN — `python3 tools/cert_drill.py --exam ccna` |
| `CompTIA-Sec+` | **CompTIA Security+ (`SY0-601`/`SY0-701`)** | `10, 12, 13, 14, 16` | Threat actors, OSINT, IAM/Zero Trust, AES-GCM/salted hashes/PKI, OWASP, Cloud/EDR/SIEM/SOAR, PICERL DFIR, DRP & GRC — `python3 tools/cert_drill.py --exam sec-plus` |
| `EC-Council-EHE` | **EC-Council EHE (`112-52` & NICE KSAs)** | `14, 15` | Kill Chain, TTPs/IoCs, RoE, recon (`nmap`/`dig`), sniffing, password auditing, session hijacking, SQLi/XSS, wireless/mobile/IoT/OT — `python3 tools/cert_drill.py --exam ehe` |
| `Roadmap-Cyber` | **`roadmap.sh` Cyber Security** | `01–16` | ATT&CK/Diamond Model, `dd`/`Autopsy`/`Wireshark`, `LOLBAS`/`GTFOBins`, VirusTotal/WHOIS, AWS/GCP/Azure, CTFs (`picoCTF`, `TryHackMe`, `HTB`) — `python3 tools/cert_drill.py --exam roadmap-cyber` |

---

## Quick Drill Usage

```bash
python3 tools/cert_drill.py --list
python3 tools/cert_drill.py --exam sec-plus --mode study --count 15
python3 tools/cert_drill.py --exam ccna --mode exam --count 25
python3 tools/cert_drill.py --exam all --mode study --count 20
```
