"""Lesson 8.2 Runnable Python Demo — IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)."""

import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
