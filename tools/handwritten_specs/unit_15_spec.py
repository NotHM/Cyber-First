"""Instructor Verification Spec for Unit 15 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if "RULE" not in getattr(mod, "P1_ROE_REQUIREMENT", "").upper() and "ROE" not in getattr(mod, "P1_ROE_REQUIREMENT", "").upper():
        errs.append("P1_ROE_REQUIREMENT expected Rules of Engagement")
    if not getattr(mod, "P2_OT_PROTOCOL_RISK", ""):
        errs.append("P2_OT_PROTOCOL_RISK must be non-empty")
    if getattr(mod, "P3_CVSS_CRITICAL_MIN", 0.0) != 9.0:
        errs.append("P3_CVSS_CRITICAL_MIN expected 9.0")
    try:
        if not (mod.is_high_or_critical_cvss(7.0) and not mod.is_high_or_critical_cvss(6.9)):
            errs.append("is_high_or_critical_cvss failed")
    except Exception as exc:
        errs.append(f"is_high_or_critical_cvss error: {exc}")
    return errs
