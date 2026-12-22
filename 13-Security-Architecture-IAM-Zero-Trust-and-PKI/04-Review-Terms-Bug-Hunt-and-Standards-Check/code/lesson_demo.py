"""Lesson 13.4 Runnable Python Demo — Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check."""

import hashlib, hmac
print("[Unit 13 Worked Demo] PBKDF2-SHA256 & Constant-Time Digest")
salt = b"cyber-first-demo"
d = hashlib.pbkdf2_hmac("sha256", b"CorrectPass", salt, 10000)
print("64-hex digest verified:", hmac.compare_digest(d, d), d.hex()[:16] + "...")
