# Lesson 14.1 Flashcards — Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Defense in Depth Layers | Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. | L2 Understand | `CompTIA-Sec+` | Architecture |
| Antivirus (Signature) vs EDR/XDR (Behavioral) | Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. | L2 Understand | `CompTIA-Sec+` | SecOps |
| DLP (Data Loss Prevention) | Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. | L1 Remember | `CompTIA-Sec+` | Controls |
| WAF vs Network Firewall (NGFW) | NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. | L2 Understand | `CompTIA-Sec+` | Controls |
| OWASP SQL Injection Primary Defense | Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. | L3 Apply | `CompTIA-Sec+` | AppSec |
| OWASP XSS (`Cross-Site Scripting`) Defense | Context-aware HTML output escaping (`html.escape`) PLUS Content-Security-Policy (`CSP`) headers and `HttpOnly` cookies. | L3 Apply | `CompTIA-Sec+` | AppSec |
| Path Traversal Defense (`realpath` Jail) | Canonicalize symlinks/dots via `os.path.realpath`, then check `target == root or target.startswith(root + os.sep)`. | L3 Apply | `Roadmap-Cyber` | AppSec |
| CSRF & SSRF Contrast | CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata `169.254.169.254`). | L2 Understand | `Roadmap-Cyber` | AppSec |
