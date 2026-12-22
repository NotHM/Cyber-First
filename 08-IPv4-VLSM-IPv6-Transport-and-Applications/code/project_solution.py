"""Unit 08 Capstone Solution — Small Campus IPv4/IPv6 Subnetting & Port Audit."""

import ipaddress
import math


def design_small_campus(supernet_cidr: str, reqs: list[tuple[str, int]], open_ports: list[int]) -> dict[str, object]:
    net = ipaddress.IPv4Network(supernet_cidr, strict=False)
    cursor = int(net.network_address)
    allocs = []
    for dept, count in sorted(reqs, key=lambda x: (-x[1], x[0])):
        h = max(2, math.ceil(math.log2(count + 2)))
        b = 1 << h
        if cursor % b != 0:
            cursor = ((cursor // b) + 1) * b
        allocs.append({"dept": dept, "cidr": str(ipaddress.IPv4Network((cursor, 32 - h)))})
        cursor += b
    legacy_insecure = sorted(p for p in open_ports if p in (21, 23, 80))
    return {"allocations": allocs, "insecure_ports": legacy_insecure, "hardened": not legacy_insecure}
