"""Unit 09 Paper-to-Code Verification Check."""

P1_DOT1Q_TAG_BYTES = 0     # TODO: Size in bytes of an IEEE 802.1Q VLAN tag inserted in Ethernet frame
P2_DEFAULT_STP_PRIO = 0    # TODO: Default IEEE 802.1D switch bridge priority
P3_LACP_BEST_MODE = ""     # TODO: Recommended LACP mode pair (e.g. 'active-active' or 'active-passive')


def stp_bridge_id_priority(base_priority: int, vlan_id: int) -> int:
    """Return PVST+ extended system ID = base_priority + vlan_id."""
    raise NotImplementedError("TODO: Compute PVST+ extended bridge priority.")
