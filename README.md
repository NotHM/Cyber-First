<p align="center">
  <img src="./logo.svg" style="max-width:58%;" height="180" alt="Cyber-First Logo"/>
</p>

<h1 align="center">Cyber-First</h1>

<p align="center">
  <strong>An open-source cybersecurity textbook, Red -&gt; Green Bash &amp; Python 3 engineering lab suite, and full 2-Year High School CTE IT Security (<code>CIP 11.1999.00</code>) &amp; Community College Dual-Enrollment (<code>ITS/CIS 101–202</code>) curriculum</strong> uniting <strong>Shell/Bash automation</strong>, <strong>CompTIA ITF+/Tech+ &amp; A+</strong>, <strong>Red Hat RHCSA (<code>RH124/RH134</code>)</strong>, <strong>Cisco CCNA (<code>200-301</code>)</strong>, <strong>CompTIA Security+ (<code>SY0-601/701</code>)</strong>, <strong>EC-Council Ethical Hacking Essentials (<code>112-52</code>)</strong>, and full <strong><code>roadmap.sh</code> Cyber Security &amp; Shell/Bash</strong> mastery.
</p>

---

## Quick Portals — Start Here

| Role / Hub | Direct Entry Point | What Lives Inside |
|---|---|---|
| **Students (100% Free Forever)** | [`students/README.md`](./students/README.md) | [Day-1 Setup & Terminal Guide](./students/setup-and-orientation.md) · [Study & Lab Toolkit](./students/study-and-lab-toolkit.md) · [8-Cert Career Routes](./students/certification-routes.md) · [Bash & Python Syntax Handbook](./0-student_files/SYNTAX_AND_RUN_HANDBOOK.md) |
| **Teachers & Facilitators** | [`teachers/README.md`](./teachers/README.md) | [15-Min Sunday Prep Quickstart](./teachers/first-year-teacher-quickstart.md) · [Socratic & Bug-Hunt Playbook](./teachers/socratic-and-debugging-playbook.md) · [Safe Offline Lab Rules](./teachers/safe-lab-facilitation.md) · [Teacher's Editions](./books/PUBLISHING.md) |
| **Student Zero-Spoiler TDD Workspace** | [`0-student_files/README.md`](./0-student_files/README.md) | `unit-01..16` blank Python & Bash starters (`lab.py`, `lab.sh`, `handwritten_check.py`) + automated `tools/grade.py` |
| **4-Volume Single-Source Books** | [`books/PUBLISHING.md`](./books/PUBLISHING.md) | Compiles Student Editions (zero spoilers), Socratic Teacher's Editions, EPUB 3.0s & Photocopiable Handwritten Workbooks |
| **Spoken-Word Audiobooks** | [`audiobooks/README.md`](./audiobooks/README.md) | 16 conversational audio episode scripts (`[PAUSE 2s]` cues, zero raw code/LaTeX dumps) + `tools/build_audiobooks.py` |
| **Self-Paced Certification Drills** | [`certifications/README.md`](./certifications/README.md) | 8 certification study roadmaps + CLI practice drill engine (`python3 tools/cert_drill.py`) |
| **Objective 3-PDF Course Audit** | [`0-documentation/course-verification/README.md`](./0-documentation/course-verification/README.md) | Line-cited 5-pillar verification proving 100% alignment to Scope & Sequence, Cyber Security & Shell/Bash roadmaps |

---

## Why Cyber-First Exists (Systems & Shell Mastery Before Hype)

Most beginner cybersecurity courses jump straight to flashy tool names or slide-deck acronyms without teaching learners **how computers actually store bytes, run Linux processes, route IP packets, parse logs in Bash, or verify security controls in code**. **Cyber-First** flips that script from Day 1:

1. **Shell/Bash & Systems Fluency First:** Students learn the command line, POSIX `rwx`/`setuid`/`setgid`/`sticky` permissions, pipes (`|`), redirections (`2>&1`), `grep`/`sed`/`awk`, regular expressions, `set -euo pipefail`, `systemd`, `journald`, and SELinux before running complex network or SecOps tooling.
2. **Paper-First → Bash CLI → Python 3 Red → Green TDD:** Every unit opens with a **photocopiable handwritten worksheet** (binary/hex conversions, VLSM subnetting blocks, ordered firewall ACL traces, Bash pipeline traces, CVSS/ALE risk calculations), moves into **safe, offline-deterministic Bash & Python 3 TDD labs** (`tools/grade.py`), and finishes with authentic **Blue-Team / Red-Team / GRC Projects (`case1`–`case4`)**.
3. **Single-Source Student & Teacher Books (`:::meme`, `:::bug-hunt`, `:::hand-and-proof`, `:::teacher`):** Every unit compiles from a single authoritative manuscript into both a zero-spoiler **Student Edition** and an interleaved **Teacher's Edition** with Socratic questioning ladders, misconception alerts, and worked keys (`tools/build_books.py`).
4. **Zero Harm, Zero External Network, 100% District-Independent:** Every script and simulator executes cleanly offline in isolated temporary sandboxes (`mktemp -d` / `tempfile.TemporaryDirectory()`), enforces strict **Rules of Engagement (RoE)**, and contains zero school/district lock-in or commercial platform requirements.
5. **Measured Learning Growth (`Hake's g`) & `>= 75%` Certification Alignment:** Every unit pairs baseline diagnostics (`pre-unit-eval.md`) with summative mastery checks (`post-unit-eval.md`, `quiz-1-concepts`, `quiz-2-application`, and a **50-Question Mastery Exam** with Kahoot CSVs) where **`>= 75%` (`>= 38/50`)** of items map cleanly to `CompTIA-ITF+`, `CompTIA-A+`, `Shell-Bash`, `RHCSA`, `CCNA`, `CompTIA-Sec+`, `EC-Council-EHE`, and `Roadmap-Cyber`.

<p align="center">
  <img src="./CyberFirstRoadmap.svg" alt="Cyber-First 2-Year 16-Unit Progression Roadmap" style="max-width:100%;"/>
</p>

---

## Front Matter & Program Documentation

- [2-Year High School CTE IT Security & Dual-Enrollment Scope & Sequence (`ITS/CIS 101–202`)](./0-documentation/cte-scope-and-sequence.md)
- [2-Year + 18-Week Fast-Track Roadmap & Complete Standards Crosswalk](./roadmap.md)
- [Archived Reference PDFs & Coverage Audit (`26-27ITSecuritySS.pdf`, `cyber-security.pdf`, `shell-bash.pdf`)](./0-documentation/reference/README.md)
- [Bloom's Taxonomy (`L1–L6`), 10 Engagement Rules, SMART Goals & Hake's $g$](./0-documentation/blooms-and-engagement-framework.md)
- [Lab Safety, Ethical Rules of Engagement (RoE) & Hardware Safety Charter](./0-documentation/lab-safety-and-ethics-charter.md)
- [Paper-First Handwritten Worksheet -> Machine-Verified Code Workflow](./0-documentation/handwritten-workflow.md)
- [Master Standards & Roadmap Crosswalk Tracker](./0-documentation/standards-master-tracker.md) ([CSV](./0-documentation/standards-master-tracker.csv))
- [Repository Blueprint & QA Verification Standards](./STANDARDS.md) · [Engineering & Pedagogy Guardrails](./AGENTS.md)

---

## Table of Contents (`Units 01–16` · `80` Lessons — `5` Per Unit)

### Volume 1 — Year 1, Semester 1 (`ITS/CIS 101`): IT Fundamentals, Hardware, OS & Shell/Bash Foundations
1. **Unit 01 — Computing Foundations, Data Representation, Hardware & Safety** (`ITF+`, `A+`, `OSHA/ESD/EPA`) — [Chapter](./01-Computing-Foundations-Hardware-and-Safety/readme.md) | [Setup](./01-Computing-Foundations-Hardware-and-Safety/setup-guide.md) | [Unit Guide](./01-Computing-Foundations-Hardware-and-Safety/unit-guide.md) | [Paper Sheet](./01-Computing-Foundations-Hardware-and-Safety/handwritten/handwritten-worksheet.md) | [Flashcards](./01-Computing-Foundations-Hardware-and-Safety/flashcards/unit-flashcards.md) | [50-Q Exam](./01-Computing-Foundations-Hardware-and-Safety/quizzes/unit-test-50.md) | [Project](./01-Computing-Foundations-Hardware-and-Safety/projects/unit-project.md) | [Audio](./01-Computing-Foundations-Hardware-and-Safety/audiobook/unit-01-audiobook-script.md)
2. **Unit 02 — Operating Systems, Windows/Linux/macOS, Virtualization & Hardening** (`ITF+`, `A+ 1101/1102`) — [Chapter](./02-Operating-Systems-Virtualization-and-Hardening/readme.md) | [Setup](./02-Operating-Systems-Virtualization-and-Hardening/setup-guide.md) | [Unit Guide](./02-Operating-Systems-Virtualization-and-Hardening/unit-guide.md) | [Paper Sheet](./02-Operating-Systems-Virtualization-and-Hardening/handwritten/handwritten-worksheet.md) | [Flashcards](./02-Operating-Systems-Virtualization-and-Hardening/flashcards/unit-flashcards.md) | [50-Q Exam](./02-Operating-Systems-Virtualization-and-Hardening/quizzes/unit-test-50.md) | [Project](./02-Operating-Systems-Virtualization-and-Hardening/projects/unit-project.md) | [Audio](./02-Operating-Systems-Virtualization-and-Hardening/audiobook/unit-02-audiobook-script.md)
3. **Unit 03 — Shell & Bash Fundamentals: CLI Navigation, Permissions, Pipes & Filters** (`Shell-Bash`, `RH124`) — [Chapter](./03-Shell-Bash-Navigation-Permissions-and-Pipes/readme.md) | [Setup](./03-Shell-Bash-Navigation-Permissions-and-Pipes/setup-guide.md) | [Unit Guide](./03-Shell-Bash-Navigation-Permissions-and-Pipes/unit-guide.md) | [Paper Sheet](./03-Shell-Bash-Navigation-Permissions-and-Pipes/handwritten/handwritten-worksheet.md) | [Flashcards](./03-Shell-Bash-Navigation-Permissions-and-Pipes/flashcards/unit-flashcards.md) | [50-Q Exam](./03-Shell-Bash-Navigation-Permissions-and-Pipes/quizzes/unit-test-50.md) | [Project](./03-Shell-Bash-Navigation-Permissions-and-Pipes/projects/unit-project.md) | [Audio](./03-Shell-Bash-Navigation-Permissions-and-Pipes/audiobook/unit-03-audiobook-script.md)
4. **Unit 04 — Bash Scripting, Regular Expressions, Strict Debugging & Security Hygiene** (`Shell-Bash`, `RH134`, `ITF+`) — [Chapter](./04-Bash-Scripting-Regex-and-Security-Hygiene/readme.md) | [Setup](./04-Bash-Scripting-Regex-and-Security-Hygiene/setup-guide.md) | [Unit Guide](./04-Bash-Scripting-Regex-and-Security-Hygiene/unit-guide.md) | [Paper Sheet](./04-Bash-Scripting-Regex-and-Security-Hygiene/handwritten/handwritten-worksheet.md) | [Flashcards](./04-Bash-Scripting-Regex-and-Security-Hygiene/flashcards/unit-flashcards.md) | [50-Q Exam](./04-Bash-Scripting-Regex-and-Security-Hygiene/quizzes/unit-test-50.md) | [Project](./04-Bash-Scripting-Regex-and-Security-Hygiene/projects/unit-project.md) | [Audio](./04-Bash-Scripting-Regex-and-Security-Hygiene/audiobook/unit-04-audiobook-script.md)

### Volume 2 — Year 1, Semester 2 (`ITS/CIS 102`): Red Hat Linux System Admin & CCNA Network Foundations
5. **Unit 05 — Linux Identities, Processes, Services, OpenSSH & Packages** (`RHCSA RH124`, `Shell-Bash`) — [Chapter](./05-Linux-Identities-Processes-SSH-and-Packages/readme.md) | [Setup](./05-Linux-Identities-Processes-SSH-and-Packages/setup-guide.md) | [Unit Guide](./05-Linux-Identities-Processes-SSH-and-Packages/unit-guide.md) | [Paper Sheet](./05-Linux-Identities-Processes-SSH-and-Packages/handwritten/handwritten-worksheet.md) | [Flashcards](./05-Linux-Identities-Processes-SSH-and-Packages/flashcards/unit-flashcards.md) | [50-Q Exam](./05-Linux-Identities-Processes-SSH-and-Packages/quizzes/unit-test-50.md) | [Project](./05-Linux-Identities-Processes-SSH-and-Packages/projects/unit-project.md) | [Audio](./05-Linux-Identities-Processes-SSH-and-Packages/audiobook/unit-05-audiobook-script.md)
6. **Unit 06 — Linux Automation, Logging, Storage, SELinux, Firewalld & Containers** (`RHCSA RH134`, `EX200`) — [Chapter](./06-Linux-Automation-Logs-SELinux-and-Containers/readme.md) | [Setup](./06-Linux-Automation-Logs-SELinux-and-Containers/setup-guide.md) | [Unit Guide](./06-Linux-Automation-Logs-SELinux-and-Containers/unit-guide.md) | [Paper Sheet](./06-Linux-Automation-Logs-SELinux-and-Containers/handwritten/handwritten-worksheet.md) | [Flashcards](./06-Linux-Automation-Logs-SELinux-and-Containers/flashcards/unit-flashcards.md) | [50-Q Exam](./06-Linux-Automation-Logs-SELinux-and-Containers/quizzes/unit-test-50.md) | [Project](./06-Linux-Automation-Logs-SELinux-and-Containers/projects/unit-project.md) | [Audio](./06-Linux-Automation-Logs-SELinux-and-Containers/audiobook/unit-06-audiobook-script.md)
7. **Unit 07 — Network Models, Physical Media, Ethernet Switching & ARP/ND** (`CCNA ITN`, `200-301`) — [Chapter](./07-Network-Models-Physical-and-Ethernet-Switching/readme.md) | [Setup](./07-Network-Models-Physical-and-Ethernet-Switching/setup-guide.md) | [Unit Guide](./07-Network-Models-Physical-and-Ethernet-Switching/unit-guide.md) | [Paper Sheet](./07-Network-Models-Physical-and-Ethernet-Switching/handwritten/handwritten-worksheet.md) | [Flashcards](./07-Network-Models-Physical-and-Ethernet-Switching/flashcards/unit-flashcards.md) | [50-Q Exam](./07-Network-Models-Physical-and-Ethernet-Switching/quizzes/unit-test-50.md) | [Project](./07-Network-Models-Physical-and-Ethernet-Switching/projects/unit-project.md) | [Audio](./07-Network-Models-Physical-and-Ethernet-Switching/audiobook/unit-07-audiobook-script.md)
8. **Unit 08 — IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols** (`CCNA ITN`, `200-301`) — [Chapter](./08-IPv4-VLSM-IPv6-Transport-and-Applications/readme.md) | [Setup](./08-IPv4-VLSM-IPv6-Transport-and-Applications/setup-guide.md) | [Unit Guide](./08-IPv4-VLSM-IPv6-Transport-and-Applications/unit-guide.md) | [Paper Sheet](./08-IPv4-VLSM-IPv6-Transport-and-Applications/handwritten/handwritten-worksheet.md) | [Flashcards](./08-IPv4-VLSM-IPv6-Transport-and-Applications/flashcards/unit-flashcards.md) | [50-Q Exam](./08-IPv4-VLSM-IPv6-Transport-and-Applications/quizzes/unit-test-50.md) | [Project](./08-IPv4-VLSM-IPv6-Transport-and-Applications/projects/unit-project.md) | [Audio](./08-IPv4-VLSM-IPv6-Transport-and-Applications/audiobook/unit-08-audiobook-script.md)

### Volume 3 — Year 2, Semester 1 (`ITS/CIS 202A`): Switching, Routing, Wireless & Enterprise Perimeter Security
9. **Unit 09 — Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel** (`CCNA SRWE`) — [Chapter](./09-Switched-Networks-VLANs-STP-and-EtherChannel/readme.md) | [Setup](./09-Switched-Networks-VLANs-STP-and-EtherChannel/setup-guide.md) | [Unit Guide](./09-Switched-Networks-VLANs-STP-and-EtherChannel/unit-guide.md) | [Paper Sheet](./09-Switched-Networks-VLANs-STP-and-EtherChannel/handwritten/handwritten-worksheet.md) | [Flashcards](./09-Switched-Networks-VLANs-STP-and-EtherChannel/flashcards/unit-flashcards.md) | [50-Q Exam](./09-Switched-Networks-VLANs-STP-and-EtherChannel/quizzes/unit-test-50.md) | [Project](./09-Switched-Networks-VLANs-STP-and-EtherChannel/projects/unit-project.md) | [Audio](./09-Switched-Networks-VLANs-STP-and-EtherChannel/audiobook/unit-09-audiobook-script.md)
10. **Unit 10 — Dynamic Addressing (`DHCP`/`SLAAC`), `FHRP`, LAN Hardening & Wireless (`WLAN`)** (`CCNA SRWE`, `WPA3`) — [Chapter](./10-Dynamic-Addressing-LAN-Security-and-WLANs/readme.md) | [Setup](./10-Dynamic-Addressing-LAN-Security-and-WLANs/setup-guide.md) | [Unit Guide](./10-Dynamic-Addressing-LAN-Security-and-WLANs/unit-guide.md) | [Paper Sheet](./10-Dynamic-Addressing-LAN-Security-and-WLANs/handwritten/handwritten-worksheet.md) | [Flashcards](./10-Dynamic-Addressing-LAN-Security-and-WLANs/flashcards/unit-flashcards.md) | [50-Q Exam](./10-Dynamic-Addressing-LAN-Security-and-WLANs/quizzes/unit-test-50.md) | [Project](./10-Dynamic-Addressing-LAN-Security-and-WLANs/projects/unit-project.md) | [Audio](./10-Dynamic-Addressing-LAN-Security-and-WLANs/audiobook/unit-10-audiobook-script.md)
11. **Unit 11 — Routing Architecture, Static/Default Routes & Single-Area OSPFv2** (`CCNA SRWE/ENSA`) — [Chapter](./11-Routing-Static-Default-and-Single-Area-OSPFv2/readme.md) | [Setup](./11-Routing-Static-Default-and-Single-Area-OSPFv2/setup-guide.md) | [Unit Guide](./11-Routing-Static-Default-and-Single-Area-OSPFv2/unit-guide.md) | [Paper Sheet](./11-Routing-Static-Default-and-Single-Area-OSPFv2/handwritten/handwritten-worksheet.md) | [Flashcards](./11-Routing-Static-Default-and-Single-Area-OSPFv2/flashcards/unit-flashcards.md) | [50-Q Exam](./11-Routing-Static-Default-and-Single-Area-OSPFv2/quizzes/unit-test-50.md) | [Project](./11-Routing-Static-Default-and-Single-Area-OSPFv2/projects/unit-project.md) | [Audio](./11-Routing-Static-Default-and-Single-Area-OSPFv2/audiobook/unit-11-audiobook-script.md)
12. **Unit 12 — Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation** (`CCNA ENSA`) — [Chapter](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/readme.md) | [Setup](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/setup-guide.md) | [Unit Guide](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/unit-guide.md) | [Paper Sheet](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/handwritten/handwritten-worksheet.md) | [Flashcards](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/flashcards/unit-flashcards.md) | [50-Q Exam](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/quizzes/unit-test-50.md) | [Project](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/projects/unit-project.md) | [Audio](./12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/audiobook/unit-12-audiobook-script.md)

### Volume 4 — Year 2, Semester 2 (`ITS/CIS 202B`): SecOps, Cryptography, Ethical Hacking & Capstone
13. **Unit 13 — Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI** (`Security+`, `Roadmap-Cyber`) — [Chapter](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/readme.md) | [Setup](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/setup-guide.md) | [Unit Guide](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/unit-guide.md) | [Paper Sheet](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/handwritten/handwritten-worksheet.md) | [Flashcards](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/flashcards/unit-flashcards.md) | [50-Q Exam](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/quizzes/unit-test-50.md) | [Project](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/projects/unit-project.md) | [Audio](./13-Security-Architecture-IAM-Zero-Trust-and-PKI/audiobook/unit-13-audiobook-script.md)
14. **Unit 14 — Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics** (`Security+`, `DFIR`, `ATT&CK`) — [Chapter](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/readme.md) | [Setup](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/setup-guide.md) | [Unit Guide](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/unit-guide.md) | [Paper Sheet](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/handwritten/handwritten-worksheet.md) | [Flashcards](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/flashcards/unit-flashcards.md) | [50-Q Exam](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/quizzes/unit-test-50.md) | [Project](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/projects/unit-project.md) | [Audio](./14-SecOps-AppSec-Cloud-SIEM-and-Incident-Response/audiobook/unit-14-audiobook-script.md)
15. **Unit 15 — Ethical Hacking, Penetration Testing, CVSS & Exploitation Countermeasures** (`EC-Council EHE`, `NICE KSAs`) — [Chapter](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/readme.md) | [Setup](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/setup-guide.md) | [Unit Guide](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/unit-guide.md) | [Paper Sheet](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/handwritten/handwritten-worksheet.md) | [Flashcards](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/flashcards/unit-flashcards.md) | [50-Q Exam](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/quizzes/unit-test-50.md) | [Project](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/projects/unit-project.md) | [Audio](./15-Ethical-Hacking-Pentesting-and-Vuln-Management/audiobook/unit-15-audiobook-script.md)
16. **Unit 16 — Risk Governance (`NIST`/`ISO`), Compliance, Security Automation & Capstone** (`Security+`, `CTFs`, `Demo Day`) — [Chapter](./16-Risk-Governance-Compliance-and-Capstone/readme.md) | [Setup](./16-Risk-Governance-Compliance-and-Capstone/setup-guide.md) | [Unit Guide](./16-Risk-Governance-Compliance-and-Capstone/unit-guide.md) | [Paper Sheet](./16-Risk-Governance-Compliance-and-Capstone/handwritten/handwritten-worksheet.md) | [Flashcards](./16-Risk-Governance-Compliance-and-Capstone/flashcards/unit-flashcards.md) | [50-Q Exam](./16-Risk-Governance-Compliance-and-Capstone/quizzes/unit-test-50.md) | [Project](./16-Risk-Governance-Compliance-and-Capstone/projects/unit-project.md) | [Audio](./16-Risk-Governance-Compliance-and-Capstone/audiobook/unit-16-audiobook-script.md)

---

## Quickstart Commands

```bash
# 1. Run full automated QA verification across all 16 units, 80 lessons, Bash + Python TDD, books & audio
make verify

# 2. Check your Red -> Green Python + Bash TDD lab gradebook across all 16 units (1,600 pts)
make grade

# 3. Verify your photocopied handwritten paper-first assignment in code
python3 tools/check_handwritten.py --unit 01

# 4. Practice self-paced certification drills (ITF+, A+, Bash, RHCSA, CCNA, Sec+, EHE, Roadmap-Cyber)
python3 tools/cert_drill.py --list
python3 tools/cert_drill.py --exam sec-plus --mode study --count 15

# 5. Drill Leitner spaced-repetition flashcards across all 96 decks
python3 tools/flashcard_drill.py --unit 01

# 6. Compile all 4 Student Books, 4 Teacher's Editions, EPUB 3.0s & Handwritten Workbooks
make books

# 7. Audit objective 5-pillar course coverage against the 3 archived source PDFs
make verify-courses
```

## License

MIT License — see [LICENSE](./LICENSE).
