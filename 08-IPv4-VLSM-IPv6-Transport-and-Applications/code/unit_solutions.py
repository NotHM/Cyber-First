"""Unit 08 Reference Solution — IPv4 CIDR/VLSM, RFC 1918/APIPA, IPv6 & IANA Ports."""

import ipaddress
import math


def compute_ipv4_subnet(cidr: str) -> dict[str, object]:
    net = ipaddress.IPv4Network(cidr.strip(), strict=False)
    total = net.num_addresses
    if net.prefixlen == 32:
        first_h = last_h = str(net.network_address)
        usable = 1
    elif net.prefixlen == 31:
        first_h = str(net.network_address)
        last_h = str(net.broadcast_address)
        usable = 2
    else:
        first_h = str(ipaddress.IPv4Address(int(net.network_address) + 1))
        last_h = str(ipaddress.IPv4Address(int(net.broadcast_address) - 1))
        usable = max(0, total - 2)
    return {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "wildcard": str(net.hostmask),
        "first_host": first_h,
        "last_host": last_h,
        "usable_hosts": usable,
    }


def allocate_vlsm(supernet_cidr: str, dept_hosts: list[tuple[str, int]]) -> list[dict[str, object]]:
    supernet = ipaddress.IPv4Network(supernet_cidr.strip(), strict=False)
    cursor = int(supernet.network_address)
    end_addr = int(supernet.broadcast_address)
    ordered = sorted(dept_hosts, key=lambda x: (-x[1], x[0]))
    allocations = []
    for name, needed in ordered:
        if needed <= 0:
            raise ValueError("Host requirement must be positive")
        host_bits = max(2, math.ceil(math.log2(needed + 2)))
        prefix = 32 - host_bits
        block_size = 1 << host_bits
        if cursor % block_size != 0:
            cursor = ((cursor // block_size) + 1) * block_size
        if cursor + block_size - 1 > end_addr:
            raise ValueError("Supernet exhausted during VLSM allocation")
        sub = ipaddress.IPv4Network((cursor, prefix))
        allocations.append({"dept": name, "cidr": str(sub), "usable_hosts": sub.num_addresses - 2})
        cursor += block_size
    return allocations


def classify_ipv4_scope(ip_str: str) -> str:
    ip = ipaddress.IPv4Address(ip_str.strip())
    if ip.is_loopback:
        return "LOOPBACK"
    if ip.is_link_local:
        return "APIPA"
    rfc1918 = (
        ipaddress.IPv4Network("10.0.0.0/8"),
        ipaddress.IPv4Network("172.16.0.0/12"),
        ipaddress.IPv4Network("192.168.0.0/16"),
    )
    if any(ip in net for net in rfc1918):
        return "RFC1918_PRIVATE"
    return "PUBLIC"


def classify_iana_port(port: int) -> str:
    if not (0 <= port <= 65535):
        raise ValueError(f"Invalid port: {port}")
    if port <= 1023:
        return "WELL_KNOWN"
    if port <= 49151:
        return "REGISTERED"
    return "DYNAMIC"
