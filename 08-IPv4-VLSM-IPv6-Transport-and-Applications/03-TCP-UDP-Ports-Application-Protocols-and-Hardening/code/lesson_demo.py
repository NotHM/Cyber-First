"""Lesson 8.3 Runnable Python Demo — TCP vs UDP, IANA Ports, App Protocols (`DNS`/`DHCP`/`HTTP/S`), `NAS`/`SAN` & Hardening."""

import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
