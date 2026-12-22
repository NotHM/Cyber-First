"""Lesson 10.5 Runnable Python Demo — Applied Cases (case1–case4) & Campus LAN/WLAN Posture Demo Day."""

print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
