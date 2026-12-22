"""Lesson 12.1 Runnable Python Demo — DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT."""

print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
