"""Instructor Verification Spec for Unit 08 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_USABLE_SLASH26", 0) != 62:
        errs.append("P1_USABLE_SLASH26 expected 62")
    if getattr(mod, "P2_APIPA_PREFIX", "") != "169.254.0.0/16":
        errs.append("P2_APIPA_PREFIX expected '169.254.0.0/16'")
    if "SYN" not in getattr(mod, "P3_TCP_HANDSHAKE", "").upper():
        errs.append("P3_TCP_HANDSHAKE expected SYN -> SYN-ACK -> ACK")
    try:
        if mod.usable_hosts_for_prefix(27) != 30:
            errs.append("usable_hosts_for_prefix(27) expected 30")
    except Exception as exc:
        errs.append(f"usable_hosts_for_prefix error: {exc}")
    return errs
