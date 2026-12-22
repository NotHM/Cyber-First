# Unit 14 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CompTIA-Sec+]` Which term defines Defense in Depth?

- **A.** Single giant perimeter firewall only
- **B.** Layered independent security controls across network, host, app, and data
- **C.** Disabling logging
- **D.** Plaintext encryption

**2.** `[L1 · CompTIA-Sec+]` Which endpoint tool inspects live process trees, scripts, and behavioral chains rather than just static file hashes?

- **A.** Hub
- **B.** Patch panel
- **C.** DNS stub
- **D.** EDR (Endpoint Detection and Response)

**3.** `[L1 · CompTIA-Sec+]` What OWASP vulnerability arises when untrusted input executes directly as browser HTML/JavaScript?

- **A.** XSS (Cross-Site Scripting)
- **B.** OSPF Split
- **C.** RAID-5
- **D.** ARP Spoofing

**4.** `[L1 · CompTIA-Sec+]` In the PICERL Incident Response lifecycle, what does 'E' stand for?

- **A.** Eradication
- **B.** Evaluation
- **C.** Enumeration
- **D.** Encryption

**5.** `[L1 · CompTIA-Sec+]` Which metric specifies maximum tolerable downtime after a disaster?

- **A.** RPO
- **B.** MTBF
- **C.** SLE
- **D.** RTO

**6.** `[L1 · CompTIA-Sec+]` Which framework maps adversary behaviors into high-level Tactics and specific Techniques?

- **A.** 802.1Q
- **B.** MITRE ATT&CK
- **C.** 3-2-1 Backup
- **D.** VLSM

**7.** `[L1 · CompTIA-Sec+]` What does `SAST` stand for in secure development pipelines?

- **A.** System Archive Storage
- **B.** Static Application Security Testing
- **C.** Simple Authentication Syslog Tool
- **D.** Secure ARP Switch Table

**8.** `[L1 · CompTIA-Sec+]` In Cloud `SaaS` (e.g., managed web email), who patches the underlying Linux hypervisor and physical servers?

- **A.** End User
- **B.** Cloud Service Provider
- **C.** Customer Desktop Support
- **D.** Firewall Admin

**9.** `[L1 · CompTIA-Sec+]` What hardware tool prevents forensic technicians from accidentally modifying bytes on a suspect drive during imaging?

- **A.** DHCP Relay
- **B.** Wi-Fi Repeater
- **C.** Cable Crimper
- **D.** Hardware Write Blocker

**10.** `[L1 · Roadmap-Cyber]` What does `sanitize_html_and_path` prevent alongside XSS?

- **A.** BGP flapping
- **B.** STP loops
- **C.** Path Traversal (`../../` escaping root jail)
- **D.** Port Security

**11.** `[L2 · CompTIA-Sec+]` Contrast `IDS (Intrusion Detection)` vs `IPS (Intrusion Prevention)` network placement.

- **A.** IDS sits inline blocking packets
- **B.** IPS never logs alerts
- **C.** IDS monitors out-of-band alerts; IPS sits inline blocking malicious
- **D.** Identical placement

**12.** `[L2 · Roadmap-Cyber]` Why enable `HttpOnly` and `Secure` flags on browser session cookies?

- **A.** Encrypts disk drives
- **B.** `HttpOnly` blocks JS cookie reads; `Secure` restricts to HTTPS links
- **C.** Makes cookies last forever
- **D.** Blocks SQL queries

**13.** `[L2 · RHCSA]` Explain why **Container Security** forbids running web apps as `UID 0 (root)` inside Docker/Podman containers.

- **A.** Root containers run slower
- **B.** Containers need Windows
- **C.** Container UID 0 plus breakout grants instant host root kernel power!
- **D.** Non-root disables TCP

**14.** `[L2 · CompTIA-Sec+]` How does `WAF (Web Application Firewall)` protect legacy apps while developers patch source code?

- **A.** Rewrites compiled Python
- **B.** Deletes databases
- **C.** Applies virtual HTTP L7 patch filtering SQLi/XSS before app executes
- **D.** Replaces TLS certs

**15.** `[L2 · CompTIA-Sec+]` Why do incident responders prefer collecting `RAM` BEFORE imaging `HDD/SSD`?

- **A.** Disks change every millisecond offline
- **B.** Volatile RAM evaporates on reboot taking live keys & processes along
- **C.** RAM is smaller so disk fails later
- **D.** Tape drives overwrite RAM

**16.** `[L2 · CompTIA-Sec+]` Compare `3-2-1` backup rule vs `3-2-1-1-0` ransomware resilience.

- **A.** Skips restore testing
- **B.** Saves 3 USB sticks on same desk
- **C.** 3 copies, 2 media, 1 offsite + 1 immutable/offline + 0 restore errors
- **D.** Deletes primary DB

**17.** `[L2 · CompTIA-Sec+]` Contrast `Tabletop Exercise` vs `Full Interruption Test` in Disaster Recovery testing.

- **A.** Tabletop runs verbal walkthrough; Full Interruption tests live cutover
- **B.** Identical tests
- **C.** Both delete production data
- **D.** Tabletop shuts down power grid

**18.** `[L2 · CompTIA-Sec+]` Why normalize timestamps across logs into **UTC (`ISO 8601`)** during SIEM ingestion?

- **A.** Drops failed logins
- **B.** UTC runs faster over TCP
- **C.** Eliminates timezone/DST confusion across global attack timelines
- **D.** Hides source IPs

**19.** `[L2 · CompTIA-Sec+]` Explain `Data Masking / Tokenization` in non-production dev/QA test databases.

- **A.** Encrypts CSS files
- **B.** Slows QA unit tests
- **C.** Swaps live SSNs/cards with synthetic tokens shielding dev/QA tables
- **D.** Deletes table schemas

**20.** `[L2 · Roadmap-Cyber]` How does `Serverless (FaaS)` shift security focus vs classic IaaS VMs?

- **A.** Shifts focus from OS patching onto IAM roles, event inputs & libs
- **B.** Needs zero IAM permissions
- **C.** Serverless runs without code
- **D.** Automatically prevents XSS

**21.** `[L3 · CompTIA-Sec+]` `correlate_siem_stream` logs 3 `AUTH_FAIL` from `198.51.100.7` then `AUTH_SUCCESS` for `'alice'`.

- **A.** `impossible_travel`
- **B.** `exfiltration`
- **C.** `['alice@198.51.100.7']`
- **D.** Empty list

**22.** `[L3 · Roadmap-Cyber]` In `sanitize_html_and_path`, what does `html.escape('<b>hi</b>', quote=True)` return?

- **A.** SyntaxError
- **B.** `<b>hi</b>`
- **C.** `&lt;b&gt;hi&lt;/b&gt;`
- **D.** `hi`

**23.** `[L3 · CompTIA-Sec+]` What DRP tier does `recommend_drp_tier(rpo_minutes=1440, rto_minutes=2880)` return (`24h RPO / 48h RTO`)?

- **A.** ValueError
- **B.** Cold Site
- **C.** Hot Site
- **D.** Warm Site

**24.** `[L3 · CompTIA-Sec+]` What does `recommend_drp_tier(60, 120)` return for a regional ERP (`RPO=1h, RTO=2h`)?

- **A.** Cold Site
- **B.** Warm Site
- **C.** None
- **D.** Hot Site

**25.** `[L3 · Roadmap-Cyber]` Which Windows Event ID (`4624`, `4625`, `4688`, `1102`) flags critical **Security Audit Log Cleared** tamper attempt?

- **A.** 4624
- **B.** 1102
- **C.** 80
- **D.** 4688

**26.** `[L3 · Shell-Bash]` In Bash `seal_forensic_evidence`, why include TWO spaces (`"%s  %s\n"`) between digest and filename?

- **A.** Adds encryption
- **B.** Matches standard GNU `sha256sum -c` verification check format cleanly!
- **C.** Deletes extensions
- **D.** Bash syntax fails with 1 space

**27.** `[L3 · Roadmap-Cyber]` Which OWASP control stops **Cross-Site Request Forgery (`CSRF`)** on sensitive bank-transfer POST forms?

- **A.** Unpredictable anti-CSRF tokens + `SameSite=Lax/Strict` cookies
- **B.** Hiding URL in CSS
- **C.** Disabling HTTPS
- **D.** GET requests for transfers

**28.** `[L3 · Shell-Bash]` Which Linux SIEM CLI workflow ranks top 10 failing SSH IPs from `auth.log`?

- **A.** rm auth.log
- **B.** cat /etc/passwd
- **C.** chmod 777 auth.log
- **D.** grep 'Failed password' auth.log | awk ...|sort|uniq -c|sort -rn

**29.** `[L3 · CompTIA-Sec+]` Which cloud S3 configuration error does `audit_cloud_and_ir` catch immediately?

- **A.** Only bucket names > 10 chars
- **B.** Any bucket with `public_acl=True` OR `encrypted=False`
- **C.** Buckets in us-west
- **D.** Encrypted private buckets

**30.** `[L3 · CompTIA-Sec+]` What MITRE ATT&CK high-level Tactic covers an adversary collecting and compressing HR files before uploading over HTTPS?

- **A.** Impact
- **B.** Resource Development
- **C.** Initial Access
- **D.** Collection / Exfiltration

**31.** `[L4 · Roadmap-Cyber]` Why does string `.replace('../', '')` FAIL against `%2e%2e%2f` or `....//` path traversal?

- **A.** Single replace catches everything
- **B.** Percent signs crash Python
- **C.** URL encoding & `....//` evade naive replace; enforce canonical `realpath`
- **D.** `realpath` allows symlinks out

**32.** `[L4 · CompTIA-Sec+]` SIEM rule blasts 50,000 noisy alerts daily causing Alert Fatigue. First remediation step?

- **A.** Hire 500 interns to click Ignore
- **B.** Baseline noisy accounts & require correlated multi-signal alert triggers
- **C.** Lower retention to 1 hour
- **D.** Disable SIEM completely

**33.** `[L4 · CompTIA-Sec+]` Why do corporate VPN toggles trigger false positives on naive country-hop travel rules?

- **A.** Z-scores break IPv6
- **B.** VPNs block HTTPS
- **C.** GeoIP databases are always exact
- **D.** VPN toggles shift IPs fast; whitelist trusted VPNs + device IDs!

**34.** `[L4 · CompTIA-Sec+]` Admin deletes malware & restores files on the SAME host without forensic capture or full wipe.

- **A.** Issue closed safely
- **B.** Hidden persistence remains, forensics lost & ransomware hits again!
- **C.** PICERL complete
- **D.** Cleanest possible fix

**35.** `[L4 · CompTIA-Sec+]` Why do exposed `terraform.tfstate` files or public cloud snapshots cause major breaches?

- **A.** Snapshots are unreadable binary
- **B.** Terraform deletes IAM
- **C.** S3 auto-rotates keys
- **D.** IaC state and volume snapshots embed raw DB secrets in plaintext!

**36.** `[L4 · Roadmap-Cyber]` Clean SAST Python API leaks `/api/invoice?id=1002->1003` to another logged-in user (`BOLA`). Why?

- **A.** Checked valid login only without verifying caller owns invoice `1003`!
- **B.** Firewall needed IPS
- **C.** SQL Injection happened
- **D.** SAST forgot HTTPS

**37.** `[L4 · CompTIA-Sec+]` Compare returning raw SQL/Python stack traces in HTTP 500 vs opaque correlation IDs.

- **A.** Stops XSS
- **B.** Hides SQL syntax completely
- **C.** Raw errors leak DB table paths; log internally & return opaque ID
- **D.** Stack traces improve customer UX safely

**38.** `[L4 · CompTIA-Sec+]` Why does a company maintaining `Hot Site` failover STILL lose data if `RPO = 12 hours` batch nightly dumps are used?

- **A.** Batch backups stop downtime
- **B.** Hot RTO restores fast, yet nightly midnight dumps still drop 12h data!
- **C.** RPO equals bandwidth
- **D.** Hot Sites always give RPO=0 automatically

**39.** `[L4 · Roadmap-Cyber]` Logs show 20 failed SSH tries (`0` wins), yet Nginx `www-data` spawns suspicious subshells!

- **A.** Normal Nginx maintenance
- **B.** SSH brute-force succeeded
- **C.** SSH was noisy distraction; real breach entered via web app under `www-data`
- **D.** Monitor failed

**40.** `[L4 · CompTIA-Sec+]` Why isolate SIEM logs into cross-account **WORM (Write-Once-Read-Many)** storage?

- **A.** Deletes old alerts
- **B.** WORM runs faster queries
- **C.** Stops attackers holding local/cloud admin keys from erasing audit logs
- **D.** Compresses PDF logs

**41.** `[L5 · CompTIA-Sec+]` Design a full SecOps observability & containment loop uniting AppSec, Cloud, SIEM, SOAR, and PICERL.

- **A.** Safe code + IaC + cross-acct WORM SIEM + Z-score SOAR + PICERL rebuild
- **B.** Rely exclusively on quarterly manual antivirus scans
- **C.** Grant every microservice wildcard S3 admin
- **D.** Store logs on web server local disk only

**42.** `[L5 · Roadmap-Cyber]` Why validate SIEM **Detection-as-Code** rules continuously against synthetic log fixtures?

- **A.** Replaces firewalls
- **B.** Proves multi-signal & Z-score alerts fire deterministically after edits
- **C.** Stops phishing emails automatically
- **D.** Tests server wattage

**43.** `[L5 · CompTIA-Sec+]` Evaluate scoped SOAR auto-containment (`EDR isolate/lock`) with human gates on DB shutdown.

- **A.** Cuts dwell time cleanly while preventing accidental core DB outages
- **B.** Auto-wipe domain controllers on 1 failed password
- **C.** Keep all response 100% manual emails
- **D.** Disable alerting weekends

**44.** `[L5 · CompTIA-Sec+]` Why determine DRP tiers via Business Impact Analysis (`BIA`) rather than guessing `'Cold Site'`?

- **A.** BIA weighs downtime revenue/regulatory fines strictly against site cost
- **B.** Hot Site is mandatory for cafeterias
- **C.** SLA ignores revenue
- **D.** IT picks Cold Site blindly to save budget

**45.** `[L5 · CompTIA-Sec+]` Why favor Application Allowlisting over signature AV on fixed OT/healthcare servers?

- **A.** Both work identically
- **B.** AV signatures catch zero-days automatically
- **C.** Cryptographic allowlisting blocks unknown zero-days & ransomware cold
- **D.** Allowlisting breaks browsers on fixed kiosks

**46.** `[L5 · Roadmap-Cyber]` How do `CSP` + `html.escape` + `HttpOnly` stack defense in depth against web XSS?

- **A.** Any single control guarantees perfection
- **B.** `CSP` blocks rogue script execution & `HttpOnly` shields session cookies
- **C.** Turn off HTML
- **D.** Disable cookies completely

**47.** `[L5 · CompTIA-Sec+]` How should a 2-person school IT team monitor endpoints cleanly without Alert Fatigue?

- **A.** Disable logging completely
- **B.** Buy unused SIEM rack gear
- **C.** Deploy 14 unconfigured open-source dashboards and ignore them
- **D.** Managed EDR/cloud alerts + FIDO2 + private defaults + offline backups

**48.** `[L5 · Roadmap-Cyber]` Why does `sanitize_html_and_path` test BOTH `../../etc/passwd` AND `../uploads-evil/a.txt`?

- **A.** Encrypts paths
- **B.** Tests `../../` climbing AND subtle sibling-prefix `/uploads-evil` bug!
- **C.** Checks OS speed
- **D.** Random file test

**49.** `[L5 · CompTIA-Sec+]` Critique retaining **100% unredacted raw logs and PII forever** with zero deletion policy.

- **A.** Delete logs every 10 minutes
- **B.** Keeping all raw PII forever has zero risk
- **C.** Print logs to paper
- **D.** Breaks privacy minimization & adds breach liability; enforce retention TTL

**50.** `[L5 · CompTIA-Sec+]` Synthesize how Unit 13 Crypto/IAM + Unit 14 SIEM/OWASP/DFIR empower Unit 15 Ethical Assessment & Unit 16 Governance.

- **A.** SIEM slows risk checks
- **B.** Governance replaces IR
- **C.** Zero Trust crypto, AppSec hygiene & SIEM/DRP anchor verifiable posture
- **D.** Testing replaces monitoring
