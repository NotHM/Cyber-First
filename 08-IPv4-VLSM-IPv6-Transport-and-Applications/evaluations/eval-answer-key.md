# Unit 08 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | 169.254.0.0/16 indicates missing DHCP responses. |
| P2 | **D** | L1 | 192.0.2.0/24 is RFC 5737 TEST-NET documentation space. |
| P3 | **D** | L1 | IPv6 uses 128-bit addresses (eight 16-bit hex groups). |
| P4 | **B** | L1 | ::1 is IPv6 loopback equivalent to 127.0.0.1. |
| P5 | **B** | L1 | TCP handles reliability, sequence numbers, and ACKs. |
| P6 | **D** | L1 | HTTPS runs over TCP port 443. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **A** | L3 | Block size 64: 99 falls in [64..127]; .64 network, .127 broadcast. |
| E2 | **B** | L3 | 2^(32-27) - 2 = 32 - 2 = 30. |
| E3 | **A** | L3 | 100->/25 (0..127), 25->/27 (128..159), 2->/30 (160..163). |
| E4 | **A** | L3 | Use `::` ONLY once for the longest run of zero hextets. |
| E5 | **B** | L3 | Inverted /28 mask (255.255.255.240) = 0.0.0.15. |
| E6 | **B** | L4 | Loopback works (TCP/IP stack healthy), yet APIPA proves DHCP failed. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
