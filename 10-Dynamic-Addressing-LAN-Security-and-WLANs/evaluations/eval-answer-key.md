# Unit 10 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | Client broadcasts Discover, server Offers, client Requests, server Acknowledges. |
| P2 | **B** | L1 | `ip helper-address` relays UDP broadcasts to the DHCP server unicast IP. |
| P3 | **B** | L1 | Stateless Address Autoconfiguration builds global IPv6 addresses from RA prefixes. |
| P4 | **B** | L1 | Higher HSRP priority wins Active status. |
| P5 | **B** | L2 | Switch Port Security stops CAM table overflow cleanly. |
| P6 | **B** | L2 | Access ports stay untrusted so laptops cannot hand out rogue DHCP Offers. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L3 | Access ports must NEVER be trusted for DHCP server replies. |
| E2 | **B** | L3 | Matching corporate SSID from untrusted hardware OUI triggers Evil Twin alert. |
| E3 | **B** | L3 | HSRP ties on equal priority resolve to the highest interface IPv4 address. |
| E4 | **B** | L4 | Broadcasts stop at L3 boundaries unless relayed by `ip helper-address`. |
| E5 | **B** | L4 | Without `preempt`, HSRP does not take over an existing Active gateway. |
| E6 | **B** | L4 | Static hosts never entered DHCP Snooping bindings; whitelist them explicitly in a DAI ARP ACL. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
