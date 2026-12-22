# Unit 07 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | Data Link (L2) frames carry source/destination MACs. |
| P2 | **C** | L1 | L1=Bits, L2=Frame, L3=Packet, L4=Segment. |
| P3 | **B** | L1 | MAC addresses are 48 bits (6 hex bytes). |
| P4 | **B** | L1 | Standard Ethernet horizontal UTP maxes at 100 meters. |
| P5 | **B** | L1 | SMF carries single light paths up to 10-80+ km. |
| P6 | **B** | L2 | Switches populate CAM tables from incoming Source MACs. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L3 | Exceeds 100 m UTP limit and fiber is immune to electrical EMI. |
| E2 | **B** | L3 | 6 * 5 / 2 = 15 bidirectional links. |
| E3 | **A** | L3 | First frame floods and learns A on Gi0/1; reply forwards straight to Gi0/1. |
| E4 | **A** | L3 | Extracts first 3 colon octets uppercase. |
| E5 | **B** | L4 | Two distinct MACs claiming the same IP signals ARP spoofing. |
| E6 | **A** | L4 | Switches filter frames whose destination already sits on the ingress segment. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
