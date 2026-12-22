# Unit 01 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Computing Foundations, Data Representation, Hardware & Safety.

---

**1.** `[L3 · CompTIA-ITF+]` Convert binary 10101101 to hexadecimal.

- **A.** 0x9D
- **B.** 0xAD
- **C.** 0xCD
- **D.** 0xB5

**2.** `[L3 · CompTIA-A+]` Compute PSU rating for 360W draw using 1.25x headroom.

- **A.** 400 W
- **B.** 450 W
- **C.** 600 W
- **D.** 360 W

**3.** `[L3 · CompTIA-A+]` Compute usable capacity of 5x 4 TB drives in RAID 5.

- **A.** 20 TB
- **B.** 8 TB
- **C.** 16 TB
- **D.** 12 TB

**4.** `[L3 · CompTIA-A+]` Compute usable capacity of 4x 4 TB drives in RAID 6.

- **A.** 4 TB
- **B.** 8 TB
- **C.** 12 TB
- **D.** 16 TB

**5.** `[L4 · CompTIA-A+]` Why does trying to copy a 6 GB ISO onto a FAT32 USB stick fail?

- **A.** USB 2.0 speed limit
- **B.** RAM is full
- **C.** FAT32 max file size is 4 GiB
- **D.** UEFI blocks ISOs

**6.** `[L4 · CompTIA-A+]` A workstation reboots under GPU load. Draw is 480W on a 500W PSU. Diagnose.

- **A.** Missing thermal paste only
- **B.** Insufficient PSU headroom
- **C.** Wrong NTFS cluster
- **D.** Faulty keyboard

**7.** `[L4 · CompTIA-A+]` A technician swaps RAM on carpet without grounding and the PC no longer POSTs. Cause?

- **A.** SATA cable unplugged
- **B.** ESD damaged CMOS silicon
- **C.** RAID parity rebuilt
- **D.** BIOS password reset

**8.** `[L3 · CompTIA-A+]` Which drive array survives two simultaneous disk failures?

- **A.** RAID 1 (2 disks)
- **B.** RAID 6
- **C.** RAID 5
- **D.** RAID 0

**9.** `[L5 · RHCSA]` Select the best filesystem for a Linux server hosting a 20 TB database file.

- **A.** HFS+
- **B.** exFAT
- **C.** XFS
- **D.** FAT32

**10.** `[L4 · Shell-Bash]` What does `awk -F: '$3 != "PASS" {print $1}'` output on SMART records?

- **A.** Passing disk names
- **B.** Total TB capacity
- **C.** Disks with non-PASS SMART status
- **D.** Hex disk serials

**11.** `[L5 · CompTIA-A+]` Evaluate RAID 10 vs RAID 5 for a high-IOPS forensic write server with 4x 4TB disks.

- **A.** RAID 0 is safest
- **B.** RAID 10 avoids parity write penalty
- **C.** Both survive 3 losses
- **D.** RAID 5 gives faster random writes

**12.** `[L5 · CompTIA-Sec+]` Why must UEFI Secure Boot stay enabled on hardened endpoints?

- **A.** Speeds up USB mice
- **B.** Compresses NTFS
- **C.** Increases PSU efficiency
- **D.** Blocks unsigned bootloaders/rootkits

**13.** `[L4 · CompTIA-A+]` A user reports a 15-second beep code on boot after adding RAM. Best next step?

- **A.** Format boot drive
- **B.** Reseat RAM and check QVL compatibility
- **C.** Open PSU casing
- **D.** Replace PSU immediately

**14.** `[L3 · CompTIA-ITF+]` Which metric in `byte_summary` uses base-2 integer division `bytes / 1048576`?

- **A.** KiB
- **B.** KB
- **C.** GiB
- **D.** MiB

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L3 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | 1010=A and 1101=D -> 0xAD. |
| **Q2** | **B** | L3 | `Cert: CompTIA-A+` | A+ 220-1101 | 360 * 1.25 = 450 W. |
| **Q3** | **C** | L3 | `Cert: CompTIA-A+` | A+ 220-1101 | (5 - 1) * 4 TB = 16 TB. |
| **Q4** | **B** | L3 | `Cert: CompTIA-A+` | A+ 220-1101 | RAID 6 uses 2 drives for dual parity: (4 - 2) * 4 = 8 TB. |
| **Q5** | **C** | L4 | `Cert: CompTIA-A+` | A+ 220-1102 | FAT32 cannot address files >= 4 GiB. |
| **Q6** | **B** | L4 | `Cert: CompTIA-A+` | A+ 220-1101 | 480 * 1.25 = 600W required; transient spikes trip OCP on 500W PSU. |
| **Q7** | **B** | L4 | `Cert: CompTIA-A+` | A+ 220-1102 | Unperceived static discharges easily fry 1.2V-3.3V RAM/motherboard silicon. |
| **Q8** | **B** | L3 | `Cert: CompTIA-A+` | A+ 220-1101 | RAID 6 stores dual parity surviving 2 disk failures. |
| **Q9** | **C** | L5 | `Cert: RHCSA` | RH124 | XFS handles multi-terabyte files and high parallel I/O cleanly on RHEL/Linux. |
| **Q10** | **C** | L4 | `Cert: Shell-Bash` | Bash Text | Splits by ':' and prints column 1 whenever column 3 is not PASS. |
| **Q11** | **B** | L5 | `Cert: CompTIA-A+` | A+ 220-1101 | RAID 10 mirrors+stripes without parity calculation overhead. |
| **Q12** | **D** | L5 | `Cert: CompTIA-Sec+` | Security Baseline | Prevents persistent boot-level malware before OS boot. |
| **Q13** | **B** | L4 | `Cert: CompTIA-A+` | A+ 220-1101 | POST beep codes after RAM changes point directly to unseated or incompatible DIMMs. |
| **Q14** | **D** | L3 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | 1 MiB = 1024 * 1024 = 1,048,576 bytes. |
