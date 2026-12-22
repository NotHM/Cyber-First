# Unit 01 — Computing Foundations, Data Representation, Hardware & Safety

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Volume 1: Computing Hardware, Operating Systems & Shell/Bash Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** ITF+ U1–U3 (FC0-U61/U71) · A+ 220-1101/1102 (U1–3, U5, U10, U13) · Roadmap-Cyber Fundamental IT · OSHA/ESD/EPA

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-01-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-01/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The 450-Watt Smoke Test & The Missing Terabyte

On Day 1 of building a lab forensics workstation, a rookie buys a 400W budget power supply for a 360W GPU+CPU rig, forgets an ESD wrist strap on carpet, and picks RAID 0 expecting redundancy. One power spike fries a DIMM and one dead drive wipes every case file. Systems security begins with physics, watts, bits, and safe storage.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 01 ENGINEERING WORKFLOW                 |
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
| `1.1` | [Data Representation, Binary/Hex, Units & Computing Basics](./01-Data-Representation-Binary-Hex-and-Computing/readme.md) | ITF+ U1–U2 | [Plan](./01-Data-Representation-Binary-Hex-and-Computing/lesson-plan.md) · [Worksheet](./01-Data-Representation-Binary-Hex-and-Computing/student-lesson.md) · [Slides](./01-Data-Representation-Binary-Hex-and-Computing/slides/slides.md) |
| `1.2` | [Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing](./02-Computer-Hardware-CPUs-RAM-UEFI-and-Power/readme.md) | ITF+ U3 · A+ U2–3 | [Plan](./02-Computer-Hardware-CPUs-RAM-UEFI-and-Power/lesson-plan.md) · [Worksheet](./02-Computer-Hardware-CPUs-RAM-UEFI-and-Power/student-lesson.md) · [Slides](./02-Computer-Hardware-CPUs-RAM-UEFI-and-Power/slides/slides.md) |
| `1.3` | [Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety](./03-Storage-RAID-File-Systems-and-Peripherals/readme.md) | ITF+ U3 · A+ U5,10,13 | [Plan](./03-Storage-RAID-File-Systems-and-Peripherals/lesson-plan.md) · [Worksheet](./03-Storage-RAID-File-Systems-and-Peripherals/student-lesson.md) · [Slides](./03-Storage-RAID-File-Systems-and-Peripherals/slides/slides.md) |
| `1.4` | [Unit 01 Review, Vocabulary Terms, Bug Hunt & Standards Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | ITF+ & A+ Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `1.5` | [Applied Cases (case1–case4) & Workstation Specifier Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | ITF+ & A+ Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 1.1 — Data Representation, Binary/Hex, Units & Computing Basics

**Standards:** `ITF+ U1–U2`  
**Summary:** Convert binary, decimal, and hex; distinguish KiB/MiB/GiB vs KB/MB/GB; compare primitive types and compiled vs interpreted execution.

When engineers skip foundational mental models in `Data Representation, Binary/Hex, Units & Computing Basics`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (1.1)
1. State the exact invariant or specification governing `Data Representation, Binary/Hex, Units & Computing Basics`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 1.2 — Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing

**Standards:** `ITF+ U3 · A+ U2–3`  
**Summary:** Specify motherboards, CPU caches, DDR4/DDR5 RAM, UEFI Secure Boot, cooling airflow, and 1.25x PSU wattage budgets.

Building resilient systems means designing defensively at the boundary. In Lesson `1.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`1.2`)

```python
print("[Unit 01 Worked Demo] Binary/Hex & Hardware Sizing")
n = 42
print(f"Decimal {n} -> Binary {bin(n)} -> Hex {hex(n)}")
psu_w = int(round((125 + 220 + 60) * 1.25))
print(f"Recommended PSU (>=25% headroom): {psu_w} W")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 01 Bash Demo] Hardware & Storage Checklist"
printf "CPU+GPU+Sys Margin >= 25%% -> Verified\n"
```

### Lesson 1.3 — Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety

**Standards:** `ITF+ U3 · A+ U5,10,13`  
**Summary:** Calculate RAID usable capacity/tolerance, select NTFS/APFS/ext4/XFS/exFAT, configure printers/peripherals, and apply ESD/OSHA/EPA rules.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 01 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-01/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 01.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 01`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Bit vs Byte vs Nibble` | 1 bit = 0 or 1; 1 nibble = 4 bits (1 hex digit); 1 byte = 8 bits (0..255). | L1 Remember | `CompTIA-ITF+` | Data Units |
| `Decimal 255 in Binary and Hex` | 11111111 base 2 and 0xFF base 16. | L3 Apply | `CompTIA-ITF+` | Number Systems |
| `KiB vs KB` | 1 KiB = 1,024 bytes (2^10); 1 KB = 1,000 bytes (10^3). | L2 Understand | `CompTIA-ITF+` | Storage Units |
| `Volatile vs Non-Volatile Memory` | RAM (DDR4/DDR5) is volatile and clears on power loss; SSD/HDD/NVMe flash is non-volatile. | L1 Remember | `CompTIA-A+` | Memory |
| `UEFI Secure Boot Role` | Verifies cryptographic signatures on bootloader and OS kernel to block bootkit/evil-maid tampering. | L2 Understand | `CompTIA-A+` | Firmware |
| `PSU 1.25x Headroom Rule` | Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency. | L3 Apply | `CompTIA-A+` | Power Supply |
| `RAID 0 Fault Tolerance` | Zero drives; striping maximizes throughput but losing 1 drive loses 100% of data. | L1 Remember | `CompTIA-A+` | RAID |
| `RAID 1 Mirroring` | Usable capacity = 1 drive (50% on 2 drives); survives drive_count - 1 failures. | L2 Understand | `CompTIA-A+` | RAID |
| `RAID 5 Capacity Formula` | (N - 1) * drive_size with distributed parity; survives 1 drive failure (min 3 drives). | L3 Apply | `CompTIA-A+` | RAID |
| `RAID 6 Capacity Formula` | (N - 2) * drive_size with dual distributed parity; survives 2 simultaneous drive failures (min 4). | L3 Apply | `CompTIA-A+` | RAID |
| `RAID 10 (1+0)` | Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy. | L2 Understand | `CompTIA-A+` | RAID |
| `NTFS vs exFAT vs ext4 vs APFS` | NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB). | L2 Understand | `CompTIA-ITF+` | File Systems |
| `FAT32 Max Single File Size` | 4 GiB minus 1 byte limit — use exFAT or NTFS for VM images and forensic dumps. | L1 Remember | `CompTIA-A+` | File Systems |
| `ESD Wrist Strap Resistance` | 1 MOhm current-limiting resistor safely bleeds 3,000+ V static without shocking the technician. | L1 Remember | `CompTIA-A+` | ESD Safety |
| `OSHA Sealed PSU Rule` | Never open a sealed PSU or CRT monitor; high-voltage capacitors store lethal charge after unplugging. | L1 Remember | `CompTIA-A+` | OSHA Safety |
| `EPA Li-Ion Battery Disposal` | Never trash or crush swollen Li-ion cells; isolate in sand/fire bin and route to EPA battery recycler. | L2 Understand | `CompTIA-A+` | EPA Compliance |
| `R2 / e-Stewards Certification` | Certified e-waste recyclers preventing lead, mercury, and cadmium landfill contamination. | L1 Remember | `CompTIA-A+` | E-Waste |
| `CPU Cache Hierarchy` | L1 (fastest/smallest per core) -> L2 -> L3 (shared) -> System RAM -> NVMe SSD. | L2 Understand | `CompTIA-A+` | CPU Architecture |
| `PCIe Expansion Bus` | High-speed serial lanes connecting GPUs, NVMe SSDs, and 10GbE NICs directly to CPU/chipset. | L1 Remember | `CompTIA-A+` | Motherboard |
| `Plug-and-Play & Device Drivers` | OS auto-detects hardware IDs over PCIe/USB and loads signed kernel drivers to expose the device. | L2 Understand | `CompTIA-ITF+` | Peripherals |
| `ASCII vs Unicode UTF-8` | ASCII maps 7-bit English text; UTF-8 encodes all global characters backwards-compatible with ASCII. | L1 Remember | `CompTIA-ITF+` | Data Types |
| `Input vs Output vs Multifunction Device` | Keyboard/scanner (input), monitor/speaker (output), AIO printer-scanner-fax (multifunction). | L1 Remember | `CompTIA-A+` | Peripherals |
| `Interpreted vs Compiled Code` | Compiled code translates ahead-of-time to native binary; interpreted code runs line-by-line via runtime. | L2 Understand | `CompTIA-ITF+` | Programming |
| `Thermal Paste & Cooling Purpose` | Eliminates microscopic air gaps between CPU IHS and heatsink to prevent thermal throttling. | L2 Understand | `CompTIA-A+` | Cooling |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Drake Hotline Bling — Hardware Build Edition**  
> - *Naive / Broken Habit:* Picking RAID 0 because 'more disks = safer', skipping the 1.25x PSU headroom rule, and prying open a plugged-in PSU.  
> - *Cyber-First Engineering Standard:* Checking 1.25x PSU wattage, clipping your 1 MOhm ESD strap to grounded chassis metal, and sizing RAID 1/5/10 before powering on.

### Tier 1 — Off-by-One Prefix vs. Decimal Capacity Confusion

```text
usable_gb = 4 * 1024  # Treating 4 TB marketing drive as 4096 GiB without base-2 vs base-10 check
```

> **Root Cause & Fix:** Storage vendors ship decimal TB (10^12 bytes) while OS tools report binary TiB (2^40 bytes): ~9.1% gap on multi-TB arrays.

### Tier 2 — Zero-Headroom PSU & RAID 0 Redundancy Myth

```text
psu = sum(watts)  # 360W continuous on a 350W rail; RAID 0 = 100% fault tolerant
```

> **Root Cause & Fix:** Multiply continuous wattage by 1.25 (+25% headroom) to stay in 50-80% peak efficiency; RAID 0 has ZERO fault tolerance (1 disk loss destroys all stripes).

### Tier 3 — Fatal ESD / Capacitor / Li-Ion Lab Violation

```text
Open sealed PSU case to dust capacitors; toss swollen battery in trash bin
```

> **Root Cause & Fix:** Capacitors inside sealed PSUs hold lethal charges after unplugging; swollen Li-ion cells undergo thermal runaway if crushed — isolate in sand/fire bin and route via EPA R2/Call2Recycle.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-01/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 01`.

- **Question 1 Drill:** Convert decimal `198` into binary (`0b________`) and hexadecimal (`0x____`) showing 8-bit place weights (`128 64 32 16 8 4 2 1`).
- **Question 2 Drill:** A workstation draws `65W` CPU + `200W` GPU + `55W` motherboard/RAM + `40W` drives (`360W` continuous). Compute recommended PSU wattage with `1.25x` (+25%) headroom.
- **Question 3 Drill:** You install `4 × 4 TB` drives in **RAID 5**. Compute usable capacity in TB and maximum simultaneous drive failures survived.

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-01/`):

```bash
python3 --version && bash --version | head -n 1
python3 01-Computing-Foundations-Hardware-and-Safety/01-Data-Representation-Binary-Hex-and-Computing/code/lesson_demo.py
bash -n 01-Computing-Foundations-Hardware-and-Safety/01-Data-Representation-Binary-Hex-and-Computing/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-01/test_lab.py -v
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Blue-Team Workstation Specifier:** Compute 1.25x PSU wattage, UEFI Secure Boot status, and ECC RAM sizing for a log-analysis rig.
- **`case2` — Forensic Storage & RAID Planner:** Compare RAID 1, 5, 6, and 10 usable TB and select NTFS/ext4/exFAT for evidence drives.
- **`case3` — Hardware Lab Safety & EPA Runbook:** Audit ESD grounding, AC capacitor bleed, and swollen Li-ion / R2 e-waste disposal compliance.
- **`case4` — Bash Storage Manifest Auditor:** Parse colon-delimited SMART telemetry files with awk/bash to flag failing drives before array rebuilds.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-01/ch-01-unit-01.md).
