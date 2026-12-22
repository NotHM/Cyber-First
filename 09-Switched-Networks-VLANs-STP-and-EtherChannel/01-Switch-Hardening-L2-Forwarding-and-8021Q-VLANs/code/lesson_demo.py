"""Lesson 9.1 Runnable Python Demo — Switch Boot, SSH/SVI Hardening, CAM Forwarding & 802.1Q VLANs."""

print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
