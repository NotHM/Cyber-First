# Unit 11 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | Longest Prefix Match ALWAYS decides before Administrative Distance. |
| P2 | **D** | L1 | Connected=0, Static=1, eBGP=20, OSPF=110. |
| P3 | **B** | L1 | Higher AD hides it from the RIB until the primary route drops. |
| P4 | **B** | L1 | Shortest Path First computes shortest cumulative link cost trees. |
| P5 | **A** | L2 | Increase `auto-cost reference-bandwidth 100000` (100G) across all OSPF routers. |
| P6 | **B** | L1 | Dead timer defaults to 4x the 10-second Hello timer. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L3 | /24 is the longest matching prefix. |
| E2 | **B** | L3 | Only AFTER prefix lengths tie does lower AD select the winner. |
| E3 | **B** | L3 | Multi-hop cumulative OSPF cost 2+3=5 beats direct high-cost link 10. |
| E4 | **B** | L3 | MTU mismatch stalls adjacency in EXSTART. |
| E5 | **B** | L3 | Floating static AD (e.g. 150) must exceed OSPF AD 110. |
| E6 | **A** | L4 | `2WAY/DROTHER` is healthy normal operation on broadcast networks. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
