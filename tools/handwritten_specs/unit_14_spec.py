"""Instructor Verification Spec for Unit 14 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    p1 = getattr(mod, "P1_PICERL_ORDER", "").upper()
    if not ("PREPARATION" in p1 and "CONTAINMENT" in p1 and "LESSONS" in p1):
        errs.append("P1_PICERL_ORDER expected all 6 PICERL phases")
    if "RAM" not in getattr(mod, "P2_VOLATILITY_FIRST", "").upper():
        errs.append("P2_VOLATILITY_FIRST expected RAM/registers")
    if "PARAM" not in getattr(mod, "P3_OWASP_SQLI_DEFENSE", "").upper():
        errs.append("P3_OWASP_SQLI_DEFENSE expected parameterized queries")
    try:
        if abs(mod.compute_z_score(220.0, 100.0, 20.0) - 6.0) > 1e-6:
            errs.append("compute_z_score(220, 100, 20) expected 6.0")
    except Exception as exc:
        errs.append(f"compute_z_score error: {exc}")
    return errs
