"""Unit 08 Paper-to-Code Verification Check."""

P1_USABLE_SLASH26 = 0     # TODO: Usable host IPs in a /26 IPv4 subnet
P2_APIPA_PREFIX = ""      # TODO: Link-local IPv4 range assigned when DHCP fails (e.g. 169.254.0.0/16)
P3_TCP_HANDSHAKE = ""     # TODO: Three-packet TCP handshake sequence separated by ->


def usable_hosts_for_prefix(prefix: int) -> int:
    """Return 2**(32 - prefix) - 2 for prefix in 0..30."""
    raise NotImplementedError("TODO: Transcribe usable hosts formula.")
