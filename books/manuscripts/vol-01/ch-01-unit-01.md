# Chapter 1: Computing Foundations, Data Representation, Hardware & Safety

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** ITF+ U1–U3 (FC0-U61/U71) · A+ 220-1101/1102 (U1–3, U5, U10, U13) · Roadmap-Cyber Fundamental IT · OSHA/ESD/EPA

## Opening Case & Architecture

On Day 1 of building a lab forensics workstation, a rookie buys a 400W budget power supply for a 360W GPU+CPU rig, forgets an ESD wrist strap on carpet, and picks RAID 0 expecting redundancy. One power spike fries a DIMM and one dead drive wipes every case file. Systems security begins with physics, watts, bits, and safe storage.

:::meme
**Drake Hotline Bling — Hardware Build Edition**  
- *Broken Approach:* Picking RAID 0 because 'more disks = safer', skipping the 1.25x PSU headroom rule, and prying open a plugged-in PSU.  
- *Engineering Standard:* Checking 1.25x PSU wattage, clipping your 1 MOhm ESD strap to grounded chassis metal, and sizing RAID 1/5/10 before powering on.
:::

## Lessons Overview

- **1.1 — Data Representation, Binary/Hex, Units & Computing Basics:** Convert binary, decimal, and hex; distinguish KiB/MiB/GiB vs KB/MB/GB; compare primitive types and compiled vs interpreted execution.
- **1.2 — Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing:** Specify motherboards, CPU caches, DDR4/DDR5 RAM, UEFI Secure Boot, cooling airflow, and 1.25x PSU wattage budgets.
- **1.3 — Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety:** Calculate RAID usable capacity/tolerance, select NTFS/APFS/ext4/XFS/exFAT, configure printers/peripherals, and apply ESD/OSHA/EPA rules.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Convert decimal `198` into binary (`0b________`) and hexadecimal (`0x____`) showing 8-bit place weights (`128 64 32 16 8 4 2 1`).
2. A workstation draws `65W` CPU + `200W` GPU + `55W` motherboard/RAM + `40W` drives (`360W` continuous). Compute recommended PSU wattage with `1.25x` (+25%) headroom.
3. You install `4 × 4 TB` drives in **RAID 5**. Compute usable capacity in TB and maximum simultaneous drive failures survived.
4. **Trace/Refactor:** Starting from `P_psu = P_draw * headroom`, algebraically solve for maximum continuous draw `P_draw = ______________` and evaluate for a `750W` PSU with `1.25` headroom.
5. **Proof/Rationale:** Write a 2-column justification proving why a swollen lithium-ion laptop battery and a sealed PSU require two distinct safety protocols (EPA thermal-runaway containment vs. OSHA high-voltage capacitor lockout).
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Off-by-One Prefix vs. Decimal Capacity Confusion:** `usable_gb = 4 * 1024  # Treating 4 TB marketing drive as 4096 GiB without base-2 vs base-10 check` — Storage vendors ship decimal TB (10^12 bytes) while OS tools report binary TiB (2^40 bytes): ~9.1% gap on multi-TB arrays.
2. **Tier 2 — Zero-Headroom PSU & RAID 0 Redundancy Myth:** `psu = sum(watts)  # 360W continuous on a 350W rail; RAID 0 = 100% fault tolerant` — Multiply continuous wattage by 1.25 (+25% headroom) to stay in 50-80% peak efficiency; RAID 0 has ZERO fault tolerance (1 disk loss destroys all stripes).
3. **Tier 3 — Fatal ESD / Capacitor / Li-Ion Lab Violation:** `Open sealed PSU case to dust capacitors; toss swollen battery in trash bin` — Capacitors inside sealed PSUs hold lethal charges after unplugging; swollen Li-ion cells undergo thermal runaway if crushed — isolate in sand/fire bin and route via EPA R2/Call2Recycle.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Bit vs Byte vs Nibble` | 1 bit = 0 or 1; 1 nibble = 4 bits (1 hex digit); 1 byte = 8 bits (0..255). | `CompTIA-ITF+` |
| `Decimal 255 in Binary and Hex` | 11111111 base 2 and 0xFF base 16. | `CompTIA-ITF+` |
| `KiB vs KB` | 1 KiB = 1,024 bytes (2^10); 1 KB = 1,000 bytes (10^3). | `CompTIA-ITF+` |
| `Volatile vs Non-Volatile Memory` | RAM (DDR4/DDR5) is volatile and clears on power loss; SSD/HDD/NVMe flash is non-volatile. | `CompTIA-A+` |
| `UEFI Secure Boot Role` | Verifies cryptographic signatures on bootloader and OS kernel to block bootkit/evil-maid tampering. | `CompTIA-A+` |
| `PSU 1.25x Headroom Rule` | Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency. | `CompTIA-A+` |
| `RAID 0 Fault Tolerance` | Zero drives; striping maximizes throughput but losing 1 drive loses 100% of data. | `CompTIA-A+` |
| `RAID 1 Mirroring` | Usable capacity = 1 drive (50% on 2 drives); survives drive_count - 1 failures. | `CompTIA-A+` |
| `RAID 5 Capacity Formula` | (N - 1) * drive_size with distributed parity; survives 1 drive failure (min 3 drives). | `CompTIA-A+` |
| `RAID 6 Capacity Formula` | (N - 2) * drive_size with dual distributed parity; survives 2 simultaneous drive failures (min 4). | `CompTIA-A+` |
| `RAID 10 (1+0)` | Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy. | `CompTIA-A+` |
| `NTFS vs exFAT vs ext4 vs APFS` | NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB). | `CompTIA-ITF+` |
| `FAT32 Max Single File Size` | 4 GiB minus 1 byte limit — use exFAT or NTFS for VM images and forensic dumps. | `CompTIA-A+` |
| `ESD Wrist Strap Resistance` | 1 MOhm current-limiting resistor safely bleeds 3,000+ V static without shocking the technician. | `CompTIA-A+` |
| `OSHA Sealed PSU Rule` | Never open a sealed PSU or CRT monitor; high-voltage capacitors store lethal charge after unplugging. | `CompTIA-A+` |
| `EPA Li-Ion Battery Disposal` | Never trash or crush swollen Li-ion cells; isolate in sand/fire bin and route to EPA battery recycler. | `CompTIA-A+` |
| `R2 / e-Stewards Certification` | Certified e-waste recyclers preventing lead, mercury, and cadmium landfill contamination. | `CompTIA-A+` |
| `CPU Cache Hierarchy` | L1 (fastest/smallest per core) -> L2 -> L3 (shared) -> System RAM -> NVMe SSD. | `CompTIA-A+` |
| `PCIe Expansion Bus` | High-speed serial lanes connecting GPUs, NVMe SSDs, and 10GbE NICs directly to CPU/chipset. | `CompTIA-A+` |
| `Plug-and-Play & Device Drivers` | OS auto-detects hardware IDs over PCIe/USB and loads signed kernel drivers to expose the device. | `CompTIA-ITF+` |
| `ASCII vs Unicode UTF-8` | ASCII maps 7-bit English text; UTF-8 encodes all global characters backwards-compatible with ASCII. | `CompTIA-ITF+` |
| `Input vs Output vs Multifunction Device` | Keyboard/scanner (input), monitor/speaker (output), AIO printer-scanner-fax (multifunction). | `CompTIA-A+` |
| `Interpreted vs Compiled Code` | Compiled code translates ahead-of-time to native binary; interpreted code runs line-by-line via runtime. | `CompTIA-ITF+` |
| `Thermal Paste & Cooling Purpose` | Eliminates microscopic air gaps between CPU IHS and heatsink to prevent thermal throttling. | `CompTIA-A+` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 01 Chapter](../../../01-Computing-Foundations-Hardware-and-Safety/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-01/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 01 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Convert decimal `198` into binary (`0b________`) and hexadecimal (`0x____`) showing 8-bit place weights (`128 64 32 16 8 4 2 1`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Off-by-One Prefix vs. Decimal Capacity Confusion` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `C` (L1, `CompTIA-ITF+`) — Each hex digit encodes 4 binary bits.
- **Q2:** `A` (L1, `CompTIA-ITF+`) — 0x10 equals 1*16 + 0 = 16.
- **Q3:** `B` (L1, `CompTIA-ITF+`) — The Arithmetic Logic Unit executes math and bitwise logic.
- **Q4:** `B` (L1, `CompTIA-A+`) — Small Outline DIMMs fit compact laptop form factors.
- **Q5:** `C` (L1, `CompTIA-A+`) — UEFI replaced legacy BIOS firmware.
- Full 50-question key: `01-Computing-Foundations-Hardware-and-Safety/quizzes/unit-test-50-answer-key.md`.
:::
