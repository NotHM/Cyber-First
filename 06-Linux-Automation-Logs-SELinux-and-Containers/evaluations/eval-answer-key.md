# Unit 06 Pre/Post Evaluation Answer Key & Hake's Gain Tracker

## Pre-Unit Diagnostic Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| P1 | **B** | L1 | restorecon restores official default SELinux contexts. |
| P2 | **B** | L1 | Creating /var/log/journal switches journald from volatile /run to disk. |
| P3 | **B** | L1 | chronyd implements Network Time Protocol sync on RHEL. |
| P4 | **B** | L1 | -z=gzip, -j=bzip2, -J=xz. |
| P5 | **B** | L2 | Reload activates permanent firewalld changes without dropping existing connections. |
| P6 | **B** | L2 | mount -a verifies mount syntax and targets immediately. |

## Post-Unit Evaluation Key

| Q | Correct | Bloom's | Rationale |
|---|---|---|---|
| E1 | **A** | L3 | Cron minute valid range is strictly 0..59. |
| E2 | **A** | L4 | Moving files preserves old SELinux contexts; `restorecon` reapplies web directory policy. |
| E3 | **A** | L4 | Runtime-only firewall rules do not survive reboots. |
| E4 | **A** | L4 | Without relabeling, SELinux Enforcing blocks `sshd`/`login` reading unlabeled `/etc/shadow`. |
| E5 | **A** | L4 | Both firewalld AND SELinux port types must permit non-standard service ports. |
| E6 | **A** | L3 | Non-monotonic clock jumps break forensic event ordering. |

## Cohort Hake's Normalized Gain Formula (`<g>`)

- Compute `g = (post_avg - pre_avg) / (100.0 - pre_avg)`.
- **High Gain Target:** `g >= 0.70`; **Medium Gain Acceptable:** `0.30 <= g < 0.70`; **Retool Below:** `g < 0.30`.
