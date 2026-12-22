"""Lesson 14.3 Runnable Python Demo — PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)."""

import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
