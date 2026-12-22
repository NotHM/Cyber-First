"""Instructor Verification Spec for Unit 10 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if "DISCOVER" not in getattr(mod, "P1_DHCP_DORA", "").upper():
        errs.append("P1_DHCP_DORA expected Discover-Offer-Request-Ack")
    if "SAE" not in getattr(mod, "P2_WPA3_AUTH_ALGO", "").upper():
        errs.append("P2_WPA3_AUTH_ALGO expected SAE")
    if "ARP" not in getattr(mod, "P3_DAI_DEFENSE_TARGET", "").upper():
        errs.append("P3_DAI_DEFENSE_TARGET expected ARP spoofing")
    try:
        if not (mod.is_dhcp_trusted_role("uplink") and not mod.is_dhcp_trusted_role("access")):
            errs.append("is_dhcp_trusted_role check failed")
    except Exception as exc:
        errs.append(f"is_dhcp_trusted_role error: {exc}")
    return errs
