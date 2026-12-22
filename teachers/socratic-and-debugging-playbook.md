# Socratic Coaching & Tiered Bug-Hunt Playbook

Every **Cyber-First** chapter (`.4` Review & Bug-Hunt lessons plus single-source book manuscripts) embeds **3-tier wrong-config / wrong-script / wrong-architecture examples (`:::bug-hunt`)** paired with **Socratic coaching blocks (`:::teacher`)**:

1. **Tier 1 (Surface Syntax / Typo / Off-by-One):** Unquoted `$FILE` with spaces, missing `chmod +x`, forgotten `/32` vs `/24` prefix, swapped `src`/`dst` port.
2. **Tier 2 (Logic / Precedence / Shadowing Trap):** Rule 1 `ALLOW ANY` shadowing Rule 2 `DENY`, POSIX `0040` owner-precedence lockout, Bash `set -e` masked by `|| true` or subshell pipe, `MD5` unsalted hashes instead of salted `PBKDF2`/`scrypt`, NAT inside/outside interface swap.
3. **Tier 3 (Systemic / Architectural / Governance Defect):** Missing `DMZ` isolation around public web tier, storing immutable biometric templates centrally (`BIPA`/`GDPR`), scanning out-of-scope IPs without written RoE, broken forensic chain-of-custody hashing.

## Four Socratic Questions Before Giving the Answer
1. *"What exact line or OSI layer did the failure happen on—and what output or exit code told you that?"*
2. *"Predict what input `X` would do step-by-step on paper before touching the terminal."*
3. *"What is the worst real-world consequence if that bug reaches production?"*
4. *"How would you write one automated `unittest` or Bash check so this exact bug can never return?"*
