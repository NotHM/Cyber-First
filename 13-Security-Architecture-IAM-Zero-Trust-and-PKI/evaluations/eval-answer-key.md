# Unit 13 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | CIA guides every defensive architecture. |
| P2 | **B** | L1 | Asymmetric signatures bind origin cryptographically. |
| P3 | **B** | L1 | TACACS+ encrypts full bodies over TCP, ideal for network device admin. |
| P4 | **B** | L1 | Every access request requires continuous identity and device evaluation. |
| P5 | **B** | L2 | Salts randomize identical passwords; KDF cost throttles guesses. |
| P6 | **B** | L2 | Ephemeral session keys disappear after each TLS connection. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **A** | L4 | Enforces cryptographic salt entropy and side-channel safe checks. |
| E2 | **B** | L3 | Zero Trust evaluates BOTH user credentials AND continuous endpoint posture. |
| E3 | **B** | L3 | Every certificate's issuer must chain unbroken to its signing CA's subject. |
| E4 | **B** | L3 | Prevents attackers from detecting shared passwords across rows. |
| E5 | **A** | L4 | Timely revocation invalidates compromised certs before calendar expiration. |
| E6 | **A** | L4 | All real protocols (TLS, PGP, SSH) combine asymmetric key transport + symmetric bulk ciphers. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
