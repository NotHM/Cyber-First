"""Lesson 10.4 Runnable Python Demo — Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check."""

print("[Unit 10 Worked Demo] HSRP Active Election & WLAN Hygiene")
routers = [(100, "10.0.0.2", "R1"), (150, "10.0.0.3", "R2")]
print("HSRP Active Gateway:", max(routers)[2])
