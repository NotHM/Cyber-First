# Unit 01 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | One byte equals 8 bits. |
| P2 | **B** | L1 | F in base 16 represents 15. |
| P3 | **B** | L1 | RAM is volatile storage. |
| P4 | **B** | L2 | Secure Boot prevents unauthorized pre-boot code. |
| P5 | **B** | L1 | 1 MOhm limits current safely while bleeding static. |
| P6 | **B** | L2 | PSU primary capacitors retain hazardous charges even unplugged. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L3 | 1010=A and 1101=D -> 0xAD. |
| E2 | **C** | L3 | 360 * 1.25 = 450 W. |
| E3 | **B** | L3 | (5 - 1) * 4 TB = 16 TB. |
| E4 | **C** | L3 | RAID 6 uses 2 drives for dual parity: (4 - 2) * 4 = 8 TB. |
| E5 | **B** | L4 | FAT32 cannot address files >= 4 GiB. |
| E6 | **B** | L4 | 480 * 1.25 = 600W required; transient spikes trip OCP on 500W PSU. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
