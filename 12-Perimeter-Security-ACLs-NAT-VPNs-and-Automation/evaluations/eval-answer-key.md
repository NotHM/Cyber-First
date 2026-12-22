# Unit 12 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | Placing Standard ACLs near source would block all destinations prematurely. |
| P2 | **B** | L1 | Packets failing all explicit lines are silently dropped. |
| P3 | **A** | L2 | Drops forbidden TCP/UDP flows early cleanly. |
| P4 | **B** | L1 | Port Address Translation tracks sessions by translated L4 port numbers. |
| P5 | **B** | L1 | AH authenticates integrity ONLY; ESP adds AES encryption. |
| P6 | **C** | L1 | Avoid cleartext SNMPv1/v2c completely in production. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L4 | First-match stops at Rule 0 before ever evaluating Rule 1. |
| E2 | **B** | L3 | Models Cisco's invisible implicit `deny any` at end of every ACL. |
| E3 | **B** | L3 | Catches dead-code firewall rules masked by early `ANY` permits. |
| E4 | **B** | L3 | PAT distinguishes concurrent private hosts using unique mapped public ports. |
| E5 | **A** | L4 | Dual-mode configs keep legacy holes alive unless explicitly stripped. |
| E6 | **A** | L3 | Least-privilege perimeter filtering scopes management ports to internal jump IPs only. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
