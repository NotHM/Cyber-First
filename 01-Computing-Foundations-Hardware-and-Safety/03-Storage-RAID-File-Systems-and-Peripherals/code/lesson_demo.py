"""Lesson 1.3 Runnable Python Demo — Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety."""

print("[Unit 01 Worked Demo] Binary/Hex & Hardware Sizing")
n = 42
print(f"Decimal {n} -> Binary {bin(n)} -> Hex {hex(n)}")
psu_w = int(round((125 + 220 + 60) * 1.25))
print(f"Recommended PSU (>=25% headroom): {psu_w} W")
