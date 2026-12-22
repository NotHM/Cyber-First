# Master Standards, Certification & Roadmap Crosswalk Tracker

This tracker maps **every topic group and competency** across the three archived blueprint PDFs ([`26-27ITSecuritySS.pdf`](./reference/26-27ITSecuritySS.pdf), [`cyber-security.pdf`](./reference/cyber-security.pdf), [`shell-bash.pdf`](./reference/shell-bash.pdf)) into **Cyber-First (`Units 01–16` · `80` Lessons)**.

| Code | Framework / Blueprint | Competency / Domain | Unit(s) | Lessons | Hands-On Verification |
|---|---|---|---|---|---|
| `ITF-U1` | CompTIA ITF+ (`FC0-U61`) | Using Computers & OS Navigation | `01, 02` | `1.1, 2.1` | `unit-01` & `unit-02` TDD labs |
| `ITF-U2` | CompTIA ITF+ (`FC0-U61`) | Apps, Data Types, Licensing & DBs | `01, 02` | `1.1, 2.3` | `unit-01` & `unit-02` TDD labs |
| `ITF-U3` | CompTIA ITF+ (`FC0-U61`) | Computer Hardware & Storage | `01` | `1.2, 1.3` | `unit-01` PSU/RAID/FS lab |
| `ITF-U4` | CompTIA ITF+ (`FC0-U61`) | Using Networks & Safe Browsing | `04, 07, 08` | `4.3, 7.1, 8.3` | `unit-07` & `unit-08` labs |
| `ITF-U5` | CompTIA ITF+ (`FC0-U61`) | Security Concepts, CIA & Access Control | `02, 04, 13` | `2.3, 4.3, 13.1–13.3` | `unit-04` & `unit-13` labs |
| `APLUS-1` | CompTIA A+ (`220-1101/1102`) | Hardware, Motherboards, RAM, Storage, RAID & Power | `01` | `1.2, 1.3` | `unit-01` Python + Bash labs |
| `APLUS-2` | CompTIA A+ (`220-1101/1102`) | Virtualization, Cloud, OS Basics & Mobile Devices | `02` | `2.1, 2.2` | `unit-02` Hypervisor/OS lab |
| `APLUS-3` | CompTIA A+ (`220-1101/1102`) | Troubleshooting, Malware Removal & Build-a-PC Capstone | `01, 02` | `1.4, 2.3–2.5` | `unit-02` Troubleshooting capstone |
| `BASH-01` | `shell-bash.pdf` | Shells, CLI Navigation, `man`/`info`, Files & Dirs | `03` | `3.1` | `unit-03` Bash sandbox lab |
| `BASH-02` | `shell-bash.pdf` | File Permissions (`rwx`, `chmod`, `chown`, `setuid/gid/sticky`), Links, Wildcards | `03` | `3.2` | `unit-03` POSIX audit lab |
| `BASH-03` | `shell-bash.pdf` | Streams, Redirection, Pipes, `grep`/`sed`/`awk`/`cut`/`tr`/`sort`/`uniq` | `03` | `3.3` | `unit-03` Pipeline filter lab |
| `BASH-04` | `shell-bash.pdf` | Script Anatomy, Variables, Arrays, I/O, Operators, Loops, Functions | `04` | `4.1, 4.2` | `unit-04` Bash script lab |
| `BASH-05` | `shell-bash.pdf` | Regex (BRE/ERE), Debugging (`set -x`, `bash -n`), `set -euo pipefail`, `trap` | `04` | `4.3` | `unit-04` Strict linter & log extractor |
| `BASH-06` | `shell-bash.pdf` | Process Control, Monitoring, Packages, Networking (`ssh`/`scp`/`rsync`), `tar`, `cron`/`systemd` | `05, 06` | `5.2–5.3, 6.1` | `unit-05` & `unit-06` Bash labs |
| `RHCSA-1` | Red Hat `RH124` (`EX200`) | Users/Groups/`sudo`, Processes, `systemd`, OpenSSH, `nmcli`, RPM/Yum/DNF | `05` | `5.1–5.3` | `unit-05` SSH & User hardening lab |
| `RHCSA-2` | Red Hat `RH134` (`EX200`) | `cron`/Timers, `rsyslog`/`journald`/NTP, Storage/NFS, Boot, SELinux, `firewalld`, Containers | `06` | `6.1–6.3` | `unit-06` SELinux/firewalld/log lab |
| `CCNA-ITN` | Cisco CCNA `ITN` (`200-301`) | OSI/TCP-IP, Media, Binary/Hex, Ethernet/ARP, IPv4 CIDR/VLSM, IPv6, ICMP, TCP/UDP, Hardening | `07, 08` | `7.1–7.3, 8.1–8.3` | `unit-07` & `unit-08` VLSM/CAM/ARP labs |
| `CCNA-SRWE` | Cisco CCNA `SRWE` (`200-301`) | 802.1Q VLANs, Inter-VLAN, STP, EtherChannel, DHCP/SLAAC, FHRP, LAN Security, WLAN/WPA3, Static Routing | `09, 10, 11` | `9.1–9.3, 10.1–10.3, 11.1–11.2` | `unit-09`, `unit-10`, `unit-11` labs |
| `CCNA-ENSA` | Cisco CCNA `ENSA` (`200-301`) | Single-Area OSPFv2, Perimeter Defense, ACLs, NAT/PAT, WAN/VPN/IPsec, QoS, SNMP/NetFlow, SDN/REST | `11, 12` | `11.3, 12.1–12.3` | `unit-11` & `unit-12` SPF/ACL/NAT labs |
| `SEC-01` | CompTIA Security+ (`SY0-601/701`) | Threats/Actors/OSINT, IAM/Kerberos/RADIUS/LDAP/SSO, Zero Trust, Cryptography/PKI | `13` | `13.1–13.3` | `unit-13` Hash/PKI/Zero-Trust lab |
| `SEC-02` | CompTIA Security+ (`SY0-601/701`) | EDR/DLP/NGFW, OWASP Top 10, Cloud/S3, SIEM/SOAR, ATT&CK, PICERL DFIR, DRP (`RPO`/`RTO`) | `14` | `14.1–14.3` | `unit-14` SIEM/OWASP/DFIR lab |
| `EHE-01` | EC-Council EHE (`112-52` / NICE) | Kill Chain, RoE, Vuln Mgmt/CVSS, Recon, Sniffing, Password Audits, `LOLBAS`/`GTFOBins`, Web/IoT/OT | `15` | `15.1–15.3` | `unit-15` CVSS/Recon/GTFOBins lab |
| `SEC-03` | Security+ & `cyber-security.pdf` | Quantitative Risk (`SLE`/`ALE`), `NIST CSF`/`RMF`/`ISO 27001`/`CIS`, Privacy Compliance, Stakeholder Briefs, CTFs | `16` | `16.1–16.3` | `unit-16` Risk/Compliance/Automation capstone |
