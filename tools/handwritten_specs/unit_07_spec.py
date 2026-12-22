"""Instructor Verification Spec for Unit 07 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_FRAME_OSI_LAYER", 0) != 2:
        errs.append("P1_FRAME_OSI_LAYER expected 2")
    if getattr(mod, "P2_MAC_BITS", 0) != 48:
        errs.append("P2_MAC_BITS expected 48")
    if getattr(mod, "P3_UTP_MAX_METERS", 0) != 100:
        errs.append("P3_UTP_MAX_METERS expected 100")
    try:
        if mod.mesh_link_count(5) != 10:
            errs.append("mesh_link_count(5) expected 10")
    except Exception as exc:
        errs.append(f"mesh_link_count error: {exc}")
    return errs
