"""Lesson 4.4 Runnable Python Demo — Unit 04 Review, Vocabulary Terms, Bug Hunt & Standards Check."""

import re
print("[Unit 04 Worked Demo] Strict Bash & ERE Matcher")
pat = re.compile(r"^192\.168\.(\d{1,3})\.(\d{1,3})$")
for sample in ("192.168.10.25", "192.168.10.25.9"):
    print(sample, "-> strict fullmatch:", bool(pat.fullmatch(sample)))
