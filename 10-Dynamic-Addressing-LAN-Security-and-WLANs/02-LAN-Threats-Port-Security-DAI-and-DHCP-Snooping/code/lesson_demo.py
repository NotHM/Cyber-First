"""Lesson 10.2 Runnable Python Demo — LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection."""

print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
