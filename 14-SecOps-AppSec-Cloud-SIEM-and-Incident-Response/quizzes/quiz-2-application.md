# Unit 14 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics.

---

**1.** `[L4 · CompTIA-Sec+]` `correlate_siem_stream` sees 3 fails+success (`ops@203.0.113.88`), `eu-de` 62s later, 1.5MB out.

- **A.** Only impossible_travel
- **B.** No alerts
- **C.** Raises KeyError
- **D.** Flags credential_compromise, impossible_travel, AND exfiltration_anomalies

**2.** `[L3 · Roadmap-Cyber]` Test `sanitize_html_and_path('<script>alert(1)</script>', '/srv/uploads', '../uploads-evil/a.txt')`.

- **A.** Deletes `/srv/uploads`
- **B.** path_allowed=True
- **C.** safe_html escaped AND path_allowed=False (catches sibling-prefix bypass!)
- **D.** Blocks valid files

**3.** `[L3 · CompTIA-Sec+]` Evaluate `recommend_drp_tier(rpo_minutes=5, rto_minutes=10)` for an ICU hospital database.

- **A.** Hot Site
- **B.** Warm Site
- **C.** Offline USB
- **D.** Cold Site

**4.** `[L4 · Roadmap-Cyber]` Why strip `bytes_out >= 50000` spikes before computing baseline `mean` & `std` in SIEM?

- **A.** Faster loop speed
- **B.** Huge spikes inflate `mean`/`std` and mask the exfiltration outlier!
- **C.** Avoids floats
- **D.** Required by OS

**5.** `[L4 · CompTIA-Sec+]` Why **Contain** BEFORE running **Eradicate** (`rm -rf`/wipe) during PICERL incident response?

- **A.** Wiping first speeds DFIR
- **B.** Logs stay clean automatically
- **C.** Uncontained eradication lets C2 re-infect and wipes RAM forensics!
- **D.** Containment takes 2 years

**6.** `[L3 · Shell-Bash]` How does `seal_forensic_evidence` create portable SHA-256 custody hashes on Linux & macOS?

- **A.** Runs `md5sum`
- **B.** Uses `rm -f`
- **C.** Copies file permissions only
- **D.** Runs `sha256sum` falling back to `shasum -a 256` into `hash  file`

**7.** `[L3 · CompTIA-Sec+]` `audit_cloud_and_ir` inspects public unencrypted bucket `staging` (`RPO=60, RTO=120`). Output?

- **A.** exposed_buckets=['staging'], drp_tier='Warm Site', cloud_compliant=False
- **B.** Hot Site
- **C.** cloud_compliant=True
- **D.** Cold Site

**8.** `[L4 · CompTIA-Sec+]` Dev commits static `~/.aws/credentials` for cloud EC2 API access into GitHub. Safer design?

- **A.** Use root AWS account directly
- **B.** Use ephemeral Instance Profile / OIDC IAM Roles with zero repo keys
- **C.** chmod 644 credentials
- **D.** Put key in environment JSON inside Git

**9.** `[L4 · CompTIA-Sec+]` Compare returning raw `SELECT * FROM users WHERE name = '${user}'` vs Prepared Statements + `html.escape` + `CSP`.

- **A.** Regex strips replace prepared queries
- **B.** Only WAF is needed
- **C.** Prepared queries bind data safely; `html.escape` + CSP stop XSS scripts
- **D.** Disabling HTTPS stops SQLi

**10.** `[L3 · Roadmap-Cyber]` Compute Z-score `(x - mean)/std` when egress hits `220` (`mean = 100, std = 20`).

- **A.** 2.0
- **B.** 3.0
- **C.** 6.0
- **D.** 12.0

**11.** `[L5 · CompTIA-Sec+]` Architect an AppSec + Cloud + SecOps pipeline preventing leaky S3 buckets and vulnerable code BEFORE hitting production.

- **A.** Log to local /tmp files only
- **B.** Manual spreadsheet review once per year
- **C.** Allow public staging buckets for QA convenience
- **D.** Secret scan + SAST + IaC S3 policy + DAST + immutable SIEM & SOAR

**12.** `[L5 · CompTIA-Sec+]` Why MUST `Lessons Learned` (final PICERL phase) happen blamelessly within days of closing an incident?

- **A.** Deletes forensic hashes
- **B.** Converts outage evidence into SIEM detections, WAF & runbook fixes
- **C.** Fires the on-call engineer
- **D.** Halves RTO targets retroactively

**13.** `[L5 · CompTIA-Sec+]` Critique running **antivirus deletion** blindly inside an active incident BEFORE volatile RAM acquisition completes.

- **A.** Volatile memory persists after reboot
- **B.** AV deletion speeds RAM capture
- **C.** Premature deletion/reboot destroys RAM keys, sockets & root cause!
- **D.** Write blockers fix deletions

**14.** `[L5 · CompTIA-Sec+]` Why pair **IaC Clean Rebuilds** with **3-2-1 Air-Gapped Backups** in ransomware recovery?

- **A.** Pay ransom and leave original OS untouched
- **B.** Clean Git IaC OS + tested offline data stops persistent reinfection!
- **C.** Skip SHA-256 verification
- **D.** Store single backup on same SMB share

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Multi-stage correlation connects initial compromise to sudden travel and anomalous egress. |
| **Q2** | **C** | L3 | `Cert: Roadmap-Cyber` | Domain: Lab | Enforcing `root + os.sep` prevents sibling directory escapes cleanly. |
| **Q3** | **A** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | RTO <= 15 and RPO <= 5 requires live Hot Site replication. |
| **Q4** | **B** | L4 | `Cert: Roadmap-Cyber` | Threat Hunting | Outliers inflate standard deviation massively unless computed against clean baselines (or MAD). |
| **Q5** | **C** | L4 | `Cert: CompTIA-Sec+` | Sec+ U9 | Isolate host & capture forensic artifacts cleanly before scrubbing/rebuilding. |
| **Q6** | **D** | L3 | `Cert: Shell-Bash` | Domain: Lab | Portable custody sealing prevents forensic pipeline failures across platforms. |
| **Q7** | **A** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Audits cloud misconfigurations and continuity SLA alignment together. |
| **Q8** | **B** | L4 | `Cert: CompTIA-Sec+` | Sec+ U7 | Instance roles rotate short-lived tokens automatically via metadata service. |
| **Q9** | **C** | L4 | `Cert: CompTIA-Sec+` | Sec+ U6 | Structural defenses stop injection classes cleanly at code level. |
| **Q10** | **C** | L3 | `Cert: Roadmap-Cyber` | Domain: Lab | `(220 - 100) / 20 = 6.0` standard deviations above baseline! |
| **Q11** | **D** | L5 | `Cert: CompTIA-Sec+` | Architecture | Shift-left automated policy-as-code prevents cloud/app misconfigurations at build time. |
| **Q12** | **B** | L5 | `Cert: CompTIA-Sec+` | Sec+ U9 | Blameless post-incident reviews systematically strengthen organizational defenses. |
| **Q13** | **C** | L5 | `Cert: CompTIA-Sec+` | Forensics | Snapshot/isolate first, acquire volatile RAM/logs, then perform eradication/rebuild. |
| **Q14** | **B** | L5 | `Cert: CompTIA-Sec+` | Recovery | Immutable offline backups (`3-2-1-1-0`) defeat ransomware encryption extortion cleanly. |
