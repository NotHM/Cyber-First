"""Lesson 12.5 Runnable Python Demo — Applied Cases (case1–case4) & Perimeter ACL/NAT/SDN Verifier Demo Day."""

print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
