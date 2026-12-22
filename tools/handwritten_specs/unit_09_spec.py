"""Instructor Verification Spec for Unit 09 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_DOT1Q_TAG_BYTES", 0) != 4:
        errs.append("P1_DOT1Q_TAG_BYTES expected 4")
    if getattr(mod, "P2_DEFAULT_STP_PRIO", 0) != 32768:
        errs.append("P2_DEFAULT_STP_PRIO expected 32768")
    if "active" not in getattr(mod, "P3_LACP_BEST_MODE", "").lower():
        errs.append("P3_LACP_BEST_MODE expected active-active or active-passive")
    try:
        if mod.stp_bridge_id_priority(4096, 20) != 4116:
            errs.append("stp_bridge_id_priority(4096, 20) expected 4116")
    except Exception as exc:
        errs.append(f"stp_bridge_id_priority error: {exc}")
    return errs
