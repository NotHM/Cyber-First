# Unit 01 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Computing Foundations, Data Representation, Hardware & Safety.

---

**1.** `[L1 · CompTIA-ITF+]` How many bits make up one byte?

- **A.** 16 bits
- **B.** 8 bits
- **C.** 4 bits
- **D.** 32 bits

**2.** `[L1 · CompTIA-ITF+]` What is hexadecimal 0x0F in decimal?

- **A.** 31
- **B.** 10
- **C.** 16
- **D.** 15

**3.** `[L1 · CompTIA-A+]` Which memory type clears completely when AC power is removed?

- **A.** NVMe SSD
- **B.** DDR5 RAM
- **C.** MicroSD card
- **D.** ROM BIOS

**4.** `[L2 · CompTIA-A+]` Which firmware feature verifies bootloader signatures before OS startup?

- **A.** FAT32
- **B.** UEFI Secure Boot
- **C.** RAID 0
- **D.** Bluetooth

**5.** `[L1 · CompTIA-A+]` What built-in resistor protects technicians inside an ESD wrist strap?

- **A.** 0 Ohm direct wire
- **B.** 10 Ohm fuse
- **C.** 1 MOhm resistor
- **D.** 100 kV diode

**6.** `[L2 · CompTIA-A+]` Why must technicians NEVER open a sealed desktop PSU?

- **A.** Capacitors hold lethal high voltage
- **B.** Warranty sticker voids BIOS
- **C.** Fans spin backwards
- **D.** It erases NVMe data

**7.** `[L1 · CompTIA-A+]` Which RAID level offers zero fault tolerance?

- **A.** RAID 10
- **B.** RAID 5
- **C.** RAID 1
- **D.** RAID 0

**8.** `[L2 · CompTIA-ITF+]` Which file system supports 4GB+ files natively across both Windows and macOS?

- **A.** exFAT
- **B.** FAT32
- **C.** ext4
- **D.** APFS

**9.** `[L1 · CompTIA-A+]` What does SMART telemetry monitor on storage drives?

- **A.** CPU voltage
- **B.** Wi-Fi encryption
- **C.** Printer toner level
- **D.** Drive health & impending disk failure

**10.** `[L1 · CompTIA-A+]` Which standard governs safe recycling of motherboards and old displays?

- **A.** R2 / e-Stewards
- **B.** 802.1Q
- **C.** PCI-DSS
- **D.** WPA3

**11.** `[L2 · CompTIA-ITF+]` Why do 4 TB hard drives show ~3.63 TiB inside an OS?

- **A.** UEFI hides partitions
- **B.** Base-10 TB vs Base-2 TiB math
- **C.** Bad sectors lock space
- **D.** RAID reserves 10%

**12.** `[L1 · CompTIA-A+]` Which bus connects high-speed NVMe SSDs and GPUs to the CPU?

- **A.** VGA
- **B.** PS/2
- **C.** PCIe
- **D.** SATA 1.0

**13.** `[L1 · CompTIA-ITF+]` What is the smallest storage unit representing a single hex digit?

- **A.** Nibble
- **B.** Kilobyte
- **C.** Word
- **D.** Bit

**14.** `[L2 · CompTIA-A+]` How should a swollen lithium-ion laptop battery be handled?

- **A.** Puncture to vent gas
- **B.** Freeze overnight
- **C.** Toss in office trash
- **D.** Isolate in sand & EPA recycler

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | One byte equals 8 bits. |
| **Q2** | **D** | L1 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | F in base 16 represents 15. |
| **Q3** | **B** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | RAM is volatile storage. |
| **Q4** | **B** | L2 | `Cert: CompTIA-A+` | A+ 220-1101 | Secure Boot prevents unauthorized pre-boot code. |
| **Q5** | **C** | L1 | `Cert: CompTIA-A+` | A+ 220-1102 | 1 MOhm limits current safely while bleeding static. |
| **Q6** | **A** | L2 | `Cert: CompTIA-A+` | A+ 220-1102 | PSU primary capacitors retain hazardous charges even unplugged. |
| **Q7** | **D** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | RAID 0 stripes without parity or mirroring. |
| **Q8** | **A** | L2 | `Cert: CompTIA-ITF+` | ITF+ 2.2 | exFAT removes FAT32's 4GB limit cross-platform. |
| **Q9** | **D** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | SMART tracks reallocated sectors and drive wear. |
| **Q10** | **A** | L1 | `Cert: CompTIA-A+` | A+ 220-1102 | R2 and e-Stewards certify environmentally safe e-waste recycling. |
| **Q11** | **B** | L2 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | 10^12 bytes divided by 2^40 yields ~0.909 TiB per TB. |
| **Q12** | **C** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | PCI Express provides high-bandwidth serial lanes. |
| **Q13** | **A** | L1 | `Cert: CompTIA-ITF+` | ITF+ 1.1 | 4 bits form one nibble (0x0-0xF). |
| **Q14** | **D** | L2 | `Cert: CompTIA-A+` | A+ 220-1102 | Swollen cells pose severe thermal runaway fire risk. |
