# Lesson 14.2 Flashcards — SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| OWASP XSS (`Cross-Site Scripting`) Defense | Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies. | L3 Apply | `CompTIA-Sec+` | AppSec |
| Path Traversal Defense (`realpath` Jail) | Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`. | L3 Apply | `Roadmap-Cyber` | AppSec |
| CSRF & SSRF Contrast | CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`). | L2 Understand | `Roadmap-Cyber` | AppSec |
| SAST vs DAST Application Testing | SAST scans source code white-box before build (`shift-left`); DAST probes live running web apps black-box in staging. | L2 Understand | `CompTIA-Sec+` | AppSec |
| Cloud Shared Responsibility Model | Provider secures physical cloud fabric (`Security OF Cloud`); customer configures IAM, OS patches, encryption, and S3 buckets (`Security IN Cloud`). | L2 Understand | `CompTIA-Sec+` | Cloud |
| S3 Bucket Hardening Baseline | Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access. | L3 Apply | `CompTIA-Sec+` | Cloud |
| SIEM vs SOAR | SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host). | L2 Understand | `CompTIA-Sec+` | SecOps |
| Windows Event IDs (`4624/4625/4688`) | `4624` Success logon, `4625` Failed logon, `4688` Process Creation—vital telemetry for hunting lateral movement. | L2 Understand | `Roadmap-Cyber` | Telemetry |
