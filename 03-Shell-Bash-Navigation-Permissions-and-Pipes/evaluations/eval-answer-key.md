# Unit 03 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **C** | L1 | FD 0=stdin, 1=stdout, 2=stderr. |
| P2 | **B** | L1 | 5 = 4 (read) + 1 (execute) = r-x. |
| P3 | **B** | L1 | setgid (2xxx) on directories propagates group ownership. |
| P4 | **C** | L1 | Sticky bit restricts file deletion in world-writable directories. |
| P5 | **B** | L2 | Non-adjacent duplicates go unmerged without prior sorting. |
| P6 | **B** | L1 | /etc holds host-specific configuration files. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **C** | L3 | Owner 's' adds setuid (4000) + x -> 4755. |
| E2 | **B** | L3 | Group 's' adds setgid (2000) -> 2770. |
| E3 | **B** | L4 | POSIX checks owner first and stops without falling through to group. |
| E4 | **B** | L3 | 0666 & ~0027 = 0640 (rw-r-----). |
| E5 | **B** | L3 | `..` pops nginx and `.` stays current. |
| E6 | **B** | L4 | Redirection evaluates left-to-right; put `> out.txt 2>&1`. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
