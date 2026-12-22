"""Lesson 7.3 Runnable Python Demo — Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND."""

print("[Unit 07 Worked Demo] Ethernet OUI & CAM Learning")
mac = "00:1a:2b:cc:dd:ee"
print(f"MAC={mac.upper()} -> OUI={mac[:8].upper()} | CAM binds MAC -> IngressPort")
