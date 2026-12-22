# Unit 05 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | /etc/shadow isolates password hashes from general users. |
| P2 | **B** | L1 | Always include `-a` (append) with `-G`. |
| P3 | **B** | L1 | Ed25519 delivers strong security with tiny fast keys. |
| P4 | **B** | L1 | `enable --now` activates both boot persistence and runtime. |
| P5 | **B** | L2 | visudo locks the file and prevents broken sudo syntax. |
| P6 | **B** | L1 | Signal 15 lets daemons flush logs and release ports cleanly. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L4 | Field 3 (UID=0) gives full root privileges regardless of name. |
| E2 | **B** | L3 | Tests config syntax before restarting sshd. |
| E3 | **B** | L3 | Filters rows where column 7 does not end in nologin or false. |
| E4 | **B** | L4 | `usermod -G` overwrites supplementary groups unless `-aG` is used. |
| E5 | **B** | L4 | Load average exceeding physical core count indicates queued tasks. |
| E6 | **A** | L4 | SSH hardening demands key-only auth and low retry thresholds. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
