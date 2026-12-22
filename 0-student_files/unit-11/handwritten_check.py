"""Unit 11 Paper-to-Code Verification Check."""

P1_OSPF_AD = 0              # TODO: Default Administrative Distance of OSPF
P2_FLOATING_STATIC_AD = 0   # TODO: Example Administrative Distance > 110 for floating static backup (e.g. 200)
P3_OSPF_BACKBONE_AREA = -1  # TODO: Required backbone area ID in single/multi-area OSPF


def ospf_cost(reference_mbps: int, link_mbps: int) -> int:
    """Return max(1, reference_mbps // link_mbps)."""
    raise NotImplementedError("TODO: Implement OSPF interface cost formula.")
