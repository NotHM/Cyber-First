# Unit 04 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | Exit status 0 means success; 1-255 indicates errors. |
| P2 | **B** | L1 | $# holds the number of positional parameters. |
| P3 | **B** | L1 | grep -E interprets ERE syntax (+, ?, |, ()). |
| P4 | **B** | L1 | -u (nounset) prevents silent empty-string expansion. |
| P5 | **B** | L2 | printf behaves identically across Bash/dash/macOS/Linux. |
| P6 | **A** | L2 | Quoting the delimiter protects literal configs containing `$`. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **B** | L4 | Unquoted variables split on whitespace and empty vars collapse arguments. |
| E2 | **A** | L3 | `"$@"` expands to `"$1" "$2"` cleanly. |
| E3 | **B** | L3 | pipefail surfaces failures from earlier stages in a pipeline. |
| E4 | **A** | L3 | Requires 4-digit year and 4-to-7 digit ID. |
| E5 | **A** | L4 | All four anti-patterns undermine reliability and safety. |
| E6 | **A** | L4 | Each stage of a pipeline spawns a subshell whose variable updates vanish at pipe end. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
