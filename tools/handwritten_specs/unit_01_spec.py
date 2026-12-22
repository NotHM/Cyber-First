"""Instructor Verification Spec for Unit 01 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_A_BINARY", "") != "0b11000110":
        errs.append("P1_A_BINARY expected 0b11000110")
    if getattr(mod, "P1_B_HEX", "").upper() != "0XC6":
        errs.append("P1_B_HEX expected 0xC6")
    if getattr(mod, "P2_PSU_WATTS", 0) != 450:
        errs.append("P2_PSU_WATTS expected 450")
    if getattr(mod, "P3_RAID5_USABLE_TB", 0.0) != 12.0:
        errs.append("P3_RAID5_USABLE_TB expected 12.0")
    try:
        val = mod.refactored_psu_draw_max(750.0, 1.25)
        if abs(val - 600.0) > 1e-6:
            errs.append("refactored_psu_draw_max(750, 1.25) expected 600.0")
    except Exception as exc:
        errs.append(f"refactored_psu_draw_max error: {exc}")
    return errs
