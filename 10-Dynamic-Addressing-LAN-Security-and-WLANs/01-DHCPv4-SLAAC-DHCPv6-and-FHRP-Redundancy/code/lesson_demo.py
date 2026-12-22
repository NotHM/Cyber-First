"""Lesson 10.1 Runnable Python Demo — DHCPv4 DORA, DHCP Relay, SLAAC / DHCPv6 & FHRP Gateway Redundancy."""

print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
