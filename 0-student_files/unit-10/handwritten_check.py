"""Unit 10 Paper-to-Code Verification Check."""

P1_DHCP_DORA = ""           # TODO: Four-step IPv4 DHCP handshake acronym (4 words hyphenated)
P2_WPA3_AUTH_ALGO = ""      # TODO: Key exchange replacing PSK in WPA3-Personal to stop offline brute-force
P3_DAI_DEFENSE_TARGET = ""  # TODO: Layer 2 attack mitigated by Dynamic ARP Inspection (2 words)


def is_dhcp_trusted_role(port_role: str) -> bool:
    """Return True ONLY when port_role is 'uplink' (to legitimate DHCP server)."""
    raise NotImplementedError("TODO: Implement DHCP snooping trust boundary.")
