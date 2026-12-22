"""Lesson 14.4 Runnable Python Demo — Unit 14 Review, Vocabulary Terms, Bug Hunt & Security+ Ch5–10 Check."""

import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
