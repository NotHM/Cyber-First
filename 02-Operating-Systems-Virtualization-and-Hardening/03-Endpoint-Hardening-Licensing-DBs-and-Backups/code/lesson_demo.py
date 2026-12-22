"""Lesson 2.3 Runnable Python Demo — Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups."""

print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
