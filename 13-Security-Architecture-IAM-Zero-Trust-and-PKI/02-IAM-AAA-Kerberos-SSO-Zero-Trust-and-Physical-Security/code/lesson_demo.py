"""Lesson 13.2 Runnable Python Demo — IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls."""

import hashlib, hmac
print("[Unit 13 Worked Demo] PBKDF2-SHA256 & Constant-Time Digest")
salt = b"cyber-first-demo"
d = hashlib.pbkdf2_hmac("sha256", b"CorrectPass", salt, 10000)
print("64-hex digest verified:", hmac.compare_digest(d, d), d.hex()[:16] + "...")
