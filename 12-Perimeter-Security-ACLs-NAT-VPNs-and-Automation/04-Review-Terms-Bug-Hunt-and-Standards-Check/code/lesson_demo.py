"""Lesson 12.4 Runnable Python Demo — Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check."""

print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
