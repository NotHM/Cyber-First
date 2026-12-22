# Unit 14 Interactive Active-Recall Coach

Prompt 1: Think carefully about Defense in Depth Layers. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels. [PAUSE 2s]

Prompt 2: Think carefully about Antivirus (Signature) vs EDR/XDR (Behavioral). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints. [PAUSE 2s]

Prompt 3: Think carefully about DLP (Data Loss Prevention). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Detects and blocks sensitive PII/cardholder/source-code patterns exiting USB, email, or cloud uploads unexpectedly. [PAUSE 2s]

Prompt 4: Think carefully about WAF vs Network Firewall (NGFW). Take four seconds to state your answer aloud. [PAUSE 4s] Check: NGFW inspects L3–L7 ports/IPs/protocols; WAF deeply parses HTTP/API requests blocking SQLi, XSS, and OWASP payloads. [PAUSE 2s]

Prompt 5: Think carefully about OWASP SQL Injection Primary Defense. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Parameterized Queries (Prepared Statements) bind user values separately from SQL syntax trees—stopping code/data mixing. [PAUSE 2s]

Prompt 6: Think carefully about OWASP XSS (Cross-Site Scripting) Defense. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Context-aware HTML output escaping (html.escape) PLUS Content-Security-Policy (CSP) headers and HttpOnly cookies. [PAUSE 2s]

Prompt 7: Think carefully about Path Traversal Defense (realpath Jail). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Canonicalize symlinks/dots via os.path.realpath, then check target == root or target.startswith(root + os.sep). [PAUSE 2s]

Prompt 8: Think carefully about CSRF & SSRF Contrast. Take four seconds to state your answer aloud. [PAUSE 4s] Check: CSRF tricks authenticated browsers into unwanted state actions (stop w/ anti-CSRF tokens/SameSite); SSRF tricks servers into fetching internal URLs (e.g. cloud metadata 169.254.169.254). [PAUSE 2s]
