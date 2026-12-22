"""Lesson 12.3 Runnable Python Demo — Three-Tier/Spine-Leaf Design, SDN Control/Data Planes & REST/JSON Automation."""

print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
