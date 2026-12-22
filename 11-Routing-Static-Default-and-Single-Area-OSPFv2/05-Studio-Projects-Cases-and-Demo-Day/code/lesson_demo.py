"""Lesson 11.5 Runnable Python Demo — Applied Cases (case1–case4) & OSPF SPF Routing Solver Demo Day."""

print("[Unit 11 Worked Demo] Longest Prefix Match Precedence")
candidates = [("10.0.0.0/8", 1), ("10.50.1.0/24", 110)]
print("Winner for 10.50.1.9:", max(candidates, key=lambda c: int(c[0].split("/")[1])))
