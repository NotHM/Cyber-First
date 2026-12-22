"""Lesson 2.2 Runnable Python Demo — Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro."""

print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
