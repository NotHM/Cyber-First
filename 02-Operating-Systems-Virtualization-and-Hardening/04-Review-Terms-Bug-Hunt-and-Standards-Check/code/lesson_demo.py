"""Lesson 2.4 Runnable Python Demo — Unit 02 Review, Vocabulary Terms, Bug Hunt & Troubleshooting."""

print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
