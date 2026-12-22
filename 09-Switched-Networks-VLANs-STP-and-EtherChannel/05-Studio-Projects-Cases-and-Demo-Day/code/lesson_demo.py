"""Lesson 9.5 Runnable Python Demo — Applied Cases (case1–case4) & Core Switch Fabric Verifier Demo Day."""

print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
