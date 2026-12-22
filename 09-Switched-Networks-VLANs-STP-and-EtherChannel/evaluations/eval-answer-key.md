# Unit 09 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | 802.1Q inserts 4 bytes (TPID + TCI with 12-bit VID). |
| P2 | **B** | L1 | LACP is the IEEE 802.3ad open link aggregation standard. |
| P3 | **B** | L1 | Lowest BID wins Root Bridge election across the L2 topology. |
| P4 | **B** | L1 | Setting access mode plus `nonegotiate` stops DTP trunk negotiation. |
| P5 | **B** | L2 | Without an L3 TTL decrement, broadcast storms loop infinitely at wire speed. |
| P6 | **B** | L1 | SVIs leverage internal ASIC routing at wire speed. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L3 | At least one side must be `active` to initiate LACP. |
| E2 | **B** | L3 | STP compares priority BEFORE MAC address. |
| E3 | **B** | L3 | Mismatching native VLAN flags `native_match=False`. |
| E4 | **A** | L3 | Standard tagged VLAN uses `encapsulation dot1q <vid>`; only the native VLAN uses `native`. |
| E5 | **B** | L4 | Subinterfaces remain down whenever the physical parent port is shut down. |
| E6 | **B** | L3 | Both sides passive yields `BOTH_PASSIVE_NO_NEGOTIATION`. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
