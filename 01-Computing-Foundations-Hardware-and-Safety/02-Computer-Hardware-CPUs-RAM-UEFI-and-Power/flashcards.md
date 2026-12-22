# Lesson 1.2 Flashcards — Motherboards, CPUs, RAM, UEFI Firmware, Cooling & PSU Sizing

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| PSU 1.25x Headroom Rule | Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency. | L3 Apply | `CompTIA-A+` | Power Supply |
| RAID 0 Fault Tolerance | Zero drives; striping maximizes throughput but losing 1 drive loses 100% of data. | L1 Remember | `CompTIA-A+` | RAID |
| RAID 1 Mirroring | Usable capacity = 1 drive (50% on 2 drives); survives drive_count - 1 failures. | L2 Understand | `CompTIA-A+` | RAID |
| RAID 5 Capacity Formula | (N - 1) * drive_size with distributed parity; survives 1 drive failure (min 3 drives). | L3 Apply | `CompTIA-A+` | RAID |
| RAID 6 Capacity Formula | (N - 2) * drive_size with dual distributed parity; survives 2 simultaneous drive failures (min 4). | L3 Apply | `CompTIA-A+` | RAID |
| RAID 10 (1+0) | Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy. | L2 Understand | `CompTIA-A+` | RAID |
| NTFS vs exFAT vs ext4 vs APFS | NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB). | L2 Understand | `CompTIA-ITF+` | File Systems |
| FAT32 Max Single File Size | 4 GiB minus 1 byte limit — use exFAT or NTFS for VM images and forensic dumps. | L1 Remember | `CompTIA-A+` | File Systems |
