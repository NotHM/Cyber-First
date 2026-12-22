"""Instructor Verification Spec for Unit 11 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_OSPF_AD", 0) != 110:
        errs.append("P1_OSPF_AD expected 110")
    if getattr(mod, "P2_FLOATING_STATIC_AD", 0) <= 110:
        errs.append("P2_FLOATING_STATIC_AD expected > 110")
    if getattr(mod, "P3_OSPF_BACKBONE_AREA", -1) != 0:
        errs.append("P3_OSPF_BACKBONE_AREA expected 0")
    try:
        if mod.ospf_cost(1000, 100) != 10:
            errs.append("ospf_cost(1000, 100) expected 10")
    except Exception as exc:
        errs.append(f"ospf_cost error: {exc}")
    return errs
