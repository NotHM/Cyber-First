"""Unit 08 Student Lab — IPv4 CIDR/VLSM, RFC 1918/APIPA, IPv6 & IANA Ports."""


def compute_ipv4_subnet(cidr: str) -> dict[str, object]:
    """Return network, broadcast, netmask, wildcard, first_host, last_host, and usable_hosts for CIDR."""
    raise NotImplementedError("TODO: Implement IPv4 CIDR subnet calculator using stdlib ipaddress.")


def allocate_vlsm(supernet_cidr: str, dept_hosts: list[tuple[str, int]]) -> list[dict[str, object]]:
    """Allocate non-overlapping VLSM subnets sorted largest host count first."""
    raise NotImplementedError("TODO: Implement largest-first VLSM subnet allocator.")


def classify_ipv4_scope(ip_str: str) -> str:
    """Classify IPv4 as LOOPBACK, APIPA, RFC1918_PRIVATE, or PUBLIC."""
    raise NotImplementedError("TODO: Implement IPv4 address scope classifier.")


def classify_iana_port(port: int) -> str:
    """Return WELL_KNOWN (0-1023), REGISTERED (1024-49151), or DYNAMIC (49152-65535)."""
    raise NotImplementedError("TODO: Implement IANA port range classifier.")
