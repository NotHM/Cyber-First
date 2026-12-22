# Unit 14 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L4]` `correlate_siem_stream` sees 3 fails+success (`ops@203.0.113.88`), `eu-de` 62s later, 1.5MB out.
- A. No alerts
- B. Flags credential_compromise, impossible_travel, AND exfiltration_anomalies
- C. Only impossible_travel
- D. Raises KeyError

**2.** `[L3]` Test `sanitize_html_and_path('<script>alert(1)</script>', '/srv/uploads', '../uploads-evil/a.txt')`.
- A. path_allowed=True
- B. safe_html escaped AND path_allowed=False (catches sibling-prefix bypass!)
- C. Blocks valid files
- D. Deletes `/srv/uploads`

**3.** `[L3]` Evaluate `recommend_drp_tier(rpo_minutes=5, rto_minutes=10)` for an ICU hospital database.
- A. Cold Site
- B. Hot Site
- C. Warm Site
- D. Offline USB

**4.** `[L4]` Why strip `bytes_out >= 50000` spikes before computing baseline `mean` & `std` in SIEM?
- A. Huge spikes inflate `mean`/`std` and mask the exfiltration outlier!
- B. Faster loop speed
- C. Avoids floats
- D. Required by OS

**5.** `[L4]` Why **Contain** BEFORE running **Eradicate** (`rm -rf`/wipe) during PICERL incident response?
- A. Uncontained eradication lets C2 re-infect and wipes RAM forensics!
- B. Containment takes 2 years
- C. Wiping first speeds DFIR
- D. Logs stay clean automatically

**6.** `[L3]` How does `seal_forensic_evidence` create portable SHA-256 custody hashes on Linux & macOS?
- A. Runs `sha256sum` falling back to `shasum -a 256` into `hash  file`
- B. Runs `md5sum`
- C. Copies file permissions only
- D. Uses `rm -f`

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
