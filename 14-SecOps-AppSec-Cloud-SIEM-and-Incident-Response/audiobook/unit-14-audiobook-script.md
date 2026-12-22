# Cyber-First Audio Episode 14: Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Four, Episode Fourteen! Tonight we step inside a live Security Operations Center at two A.M., aligned to CompTIA Security Plus Domains Five through Ten and OWASP Defense. Watch your SIEM screen light up cleanly: four failed logins from an external IP followed by a sudden success, an impossible geographic hop one minute later, and a massive statistical Z-score spike in outbound bytes—while a web log probes dot-dot-slash path traversal! [PAUSE 2s] Real security engineering beats that storm in three synchronized layers. First, Defense in Depth and AppSec: pair EDR behavioral monitoring with WAF filtering, stop SQL injection structurally via parameterized queries, escape browser output with HTML encoding, and jail file paths using canonical realpath plus directory separator checks so sibling folder tricks fail cold. Second, Cloud and SIEM: enforce Cloud Shared Responsibility by locking public S3 buckets and replacing static keys with ephemeral roles, while tuning statistical Z-score and MITRE ATT&CK correlations to cut false-positive alert fatigue. Third, PICERL Incident Response: isolate cleanly, acquire volatile RAM before disk following the Order of Volatility, seal SHA-256 chain of custody, and size Hot, Warm, or Cold DRP sites strictly to your RPO and RTO! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: Defense in Depth Layers. Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. [PAUSE 2s]

Next concept: Antivirus (Signature) vs EDR/XDR (Behavioral). Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. [PAUSE 2s]

Next concept: DLP (Data Loss Prevention). Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. [PAUSE 2s]

Next concept: WAF vs Network Firewall (NGFW). NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. [PAUSE 2s]

Next concept: OWASP SQL Injection Primary Defense. Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. [PAUSE 2s]

Next concept: OWASP XSS (Cross-Site Scripting) Defense. Context-aware HTML output escaping (html.escape) PLUS Content-Security-Policy (CSP) headers and HttpOnly cookies. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 14. [PAUSE 4s] You are ready to build and verify!
