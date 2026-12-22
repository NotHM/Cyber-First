# Unit 01 Master Flashcard Deck (24 Cards) — Computing Foundations, Data Representation, Hardware & Safety

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 01` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Bit vs Byte vs Nibble | 1 bit = 0 or 1; 1 nibble = 4 bits (1 hex digit); 1 byte = 8 bits (0..255). | L1 Remember | `CompTIA-ITF+` | Data Units |
| 2 | Decimal 255 in Binary and Hex | 11111111 base 2 and 0xFF base 16. | L3 Apply | `CompTIA-ITF+` | Number Systems |
| 3 | KiB vs KB | 1 KiB = 1,024 bytes (2^10); 1 KB = 1,000 bytes (10^3). | L2 Understand | `CompTIA-ITF+` | Storage Units |
| 4 | Volatile vs Non-Volatile Memory | RAM (DDR4/DDR5) is volatile and clears on power loss; SSD/HDD/NVMe flash is non-volatile. | L1 Remember | `CompTIA-A+` | Memory |
| 5 | UEFI Secure Boot Role | Verifies cryptographic signatures on bootloader and OS kernel to block bootkit/evil-maid tampering. | L2 Understand | `CompTIA-A+` | Firmware |
| 6 | PSU 1.25x Headroom Rule | Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency. | L3 Apply | `CompTIA-A+` | Power Supply |
| 7 | RAID 0 Fault Tolerance | Zero drives; striping maximizes throughput but losing 1 drive loses 100% of data. | L1 Remember | `CompTIA-A+` | RAID |
| 8 | RAID 1 Mirroring | Usable capacity = 1 drive (50% on 2 drives); survives drive_count - 1 failures. | L2 Understand | `CompTIA-A+` | RAID |
| 9 | RAID 5 Capacity Formula | (N - 1) * drive_size with distributed parity; survives 1 drive failure (min 3 drives). | L3 Apply | `CompTIA-A+` | RAID |
| 10 | RAID 6 Capacity Formula | (N - 2) * drive_size with dual distributed parity; survives 2 simultaneous drive failures (min 4). | L3 Apply | `CompTIA-A+` | RAID |
| 11 | RAID 10 (1+0) | Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy. | L2 Understand | `CompTIA-A+` | RAID |
| 12 | NTFS vs exFAT vs ext4 vs APFS | NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB). | L2 Understand | `CompTIA-ITF+` | File Systems |
| 13 | FAT32 Max Single File Size | 4 GiB minus 1 byte limit — use exFAT or NTFS for VM images and forensic dumps. | L1 Remember | `CompTIA-A+` | File Systems |
| 14 | ESD Wrist Strap Resistance | 1 MOhm current-limiting resistor safely bleeds 3,000+ V static without shocking the technician. | L1 Remember | `CompTIA-A+` | ESD Safety |
| 15 | OSHA Sealed PSU Rule | Never open a sealed PSU or CRT monitor; high-voltage capacitors store lethal charge after unplugging. | L1 Remember | `CompTIA-A+` | OSHA Safety |
| 16 | EPA Li-Ion Battery Disposal | Never trash or crush swollen Li-ion cells; isolate in sand/fire bin and route to EPA battery recycler. | L2 Understand | `CompTIA-A+` | EPA Compliance |
| 17 | R2 / e-Stewards Certification | Certified e-waste recyclers preventing lead, mercury, and cadmium landfill contamination. | L1 Remember | `CompTIA-A+` | E-Waste |
| 18 | CPU Cache Hierarchy | L1 (fastest/smallest per core) -> L2 -> L3 (shared) -> System RAM -> NVMe SSD. | L2 Understand | `CompTIA-A+` | CPU Architecture |
| 19 | PCIe Expansion Bus | High-speed serial lanes connecting GPUs, NVMe SSDs, and 10GbE NICs directly to CPU/chipset. | L1 Remember | `CompTIA-A+` | Motherboard |
| 20 | Plug-and-Play & Device Drivers | OS auto-detects hardware IDs over PCIe/USB and loads signed kernel drivers to expose the device. | L2 Understand | `CompTIA-ITF+` | Peripherals |
| 21 | ASCII vs Unicode UTF-8 | ASCII maps 7-bit English text; UTF-8 encodes all global characters backwards-compatible with ASCII. | L1 Remember | `CompTIA-ITF+` | Data Types |
| 22 | Input vs Output vs Multifunction Device | Keyboard/scanner (input), monitor/speaker (output), AIO printer-scanner-fax (multifunction). | L1 Remember | `CompTIA-A+` | Peripherals |
| 23 | Interpreted vs Compiled Code | Compiled code translates ahead-of-time to native binary; interpreted code runs line-by-line via runtime. | L2 Understand | `CompTIA-ITF+` | Programming |
| 24 | Thermal Paste & Cooling Purpose | Eliminates microscopic air gaps between CPU IHS and heatsink to prevent thermal throttling. | L2 Understand | `CompTIA-A+` | Cooling |
