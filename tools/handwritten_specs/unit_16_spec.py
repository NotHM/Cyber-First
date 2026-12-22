"""Instructor Verification Spec for Unit 16 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if "AV" not in getattr(mod, "P1_SLE_FORMULA", "").upper():
        errs.append("P1_SLE_FORMULA expected AV * EF")
    if "SLE" not in getattr(mod, "P2_ALE_FORMULA", "").upper():
        errs.append("P2_ALE_FORMULA expected SLE * ARO")
    if getattr(mod, "P3_GDPR_NOTICE_HOURS", 0) != 72:
        errs.append("P3_GDPR_NOTICE_HOURS expected 72")
    try:
        if abs(mod.max_cost_effective_control(100000.0, 0.25, 0.5) - 12500.0) > 1e-6:
            errs.append("max_cost_effective_control failed")
    except Exception as exc:
        errs.append(f"max_cost_effective_control error: {exc}")
    return errs
