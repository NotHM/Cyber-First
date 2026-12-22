"""Lesson 14.1 Runnable Python Demo — Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)."""

import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
