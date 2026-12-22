"""Unit 09 Student Lab — 802.1Q VLAN Trunks, STP Root Bridge & LACP EtherChannel."""


def audit_trunk_native_vlans(switch_a: dict, switch_b: dict) -> dict[str, object]:
    """Detect native VLAN mismatches and missing allowed VLAN overlap between two trunk ports."""
    raise NotImplementedError("TODO: Implement 802.1Q trunk consistency auditor.")


def elect_stp_root_bridge(switches: list[dict]) -> str:
    """Elect STP Root Bridge using lowest (priority, mac_hex) tuple across candidate switches."""
    raise NotImplementedError("TODO: Implement IEEE 802.1D/RSTP root bridge election.")


def check_etherchannel_compatibility(port_a: dict, port_b: dict) -> dict[str, object]:
    """Verify matching speed, duplex, mode (LACP active/passive not both passive), and VLANs."""
    raise NotImplementedError("TODO: Implement EtherChannel bundle compatibility checker.")
