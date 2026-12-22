# Cyber-First Objective 5-Pillar Course Verification Dashboard

Automated line-cited audit proving every topic and canonical vocabulary term across our 3 archived blueprints (`26-27ITSecuritySS.pdf`, `shell-bash.pdf`, `cyber-security.pdf`) is **Taught**, **Defined in Flashcards**, **Practiced**, **Assessed**, and **Verified**.

| Blueprint Track | Coverage Scope | Concepts (5-Pillar) | Canonical Terms | Status |
|---|---|---|---|---|
| [`roadmap-cyber-security`](./reports/roadmap-cyber-security.md) | roadmap.sh Cyber Security Complete Knowledge Crosswalk (cyber-security.pdf) | `8/8` | `8/8` | **PASS** |
| [`roadmap-shell-bash`](./reports/roadmap-shell-bash.md) | roadmap.sh Shell / Bash Complete Skills Crosswalk (shell-bash.pdf) | `7/7` | `7/7` | **PASS** |
| [`scope-and-sequence`](./reports/scope-and-sequence.md) | 2-Year CTE Scope & Sequence (26-27ITSecuritySS.pdf: ITF+, A+, RH124/RH134, CCNA, Sec+, EHE, ADE) | `16/16` | `14/14` | **PASS** |

Re-run anytime cleanly with `python3 tools/verify_course_coverage.py --all --strict --generate-reports`.
