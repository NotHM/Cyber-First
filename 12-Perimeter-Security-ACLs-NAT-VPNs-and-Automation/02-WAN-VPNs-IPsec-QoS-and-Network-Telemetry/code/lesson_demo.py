"""Lesson 12.2 Runnable Python Demo — WAN Topologies, Site-to-Site IPsec VPNs (IKE/ESP), QoS & Telemetry (SNMPv3/Syslog/NTP)."""

print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
