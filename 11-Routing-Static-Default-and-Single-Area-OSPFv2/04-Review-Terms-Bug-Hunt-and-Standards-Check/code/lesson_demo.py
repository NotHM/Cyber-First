"""Lesson 11.4 Runnable Python Demo — Unit 11 Review, Vocabulary Terms, Bug Hunt & Routing Check."""

print("[Unit 11 Worked Demo] Longest Prefix Match Precedence")
candidates = [("10.0.0.0/8", 1), ("10.50.1.0/24", 110)]
print("Winner for 10.50.1.9:", max(candidates, key=lambda c: int(c[0].split("/")[1])))
