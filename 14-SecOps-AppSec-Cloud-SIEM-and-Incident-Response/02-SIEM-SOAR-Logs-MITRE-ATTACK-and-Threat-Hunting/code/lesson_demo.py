"""Lesson 14.2 Runnable Python Demo — SIEM Correlation, SOAR Playbooks, MITRE ATT&CK Tactics & Statistical Threat Hunting."""

import html
print("[Unit 14 Worked Demo] OWASP Escaping & Z-Score")
print("Escaped XSS:", html.escape("<script>alert(1)</script>"))
print("Z-score(220, mu=100, std=20):", (220 - 100) / 20)
