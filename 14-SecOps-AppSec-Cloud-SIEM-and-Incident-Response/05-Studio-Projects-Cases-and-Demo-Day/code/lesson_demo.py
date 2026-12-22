"""Lesson 14.5 Runnable Python Demo — Applied Cases (case1–case4) & SIEM/OWASP/DFIR Suite Demo Day."""

import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
