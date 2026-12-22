"""Lesson 8.1 Runnable Python Demo — IPv4 Addressing, RFC 1918 vs Public/APIPA, CIDR & VLSM Subnetting."""

import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
