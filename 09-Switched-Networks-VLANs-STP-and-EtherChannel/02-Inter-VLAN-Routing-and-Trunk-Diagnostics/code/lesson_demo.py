"""Lesson 9.2 Runnable Python Demo — Inter-VLAN Routing: Router-on-a-Stick vs. Layer 3 Switch SVIs & Trunk Audits."""

print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
