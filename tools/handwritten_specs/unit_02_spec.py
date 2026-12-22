"""Instructor Verification Spec for Unit 02 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_USABLE_RAM_GB", 0) != 60:
        errs.append("P1_USABLE_RAM_GB expected 60")
    if getattr(mod, "P2_BACKUP_COPIES_MIN", 0) != 3:
        errs.append("P2_BACKUP_COPIES_MIN expected 3")
    if getattr(mod, "P3_GPL_CLOSED_OK", True) is not False:
        errs.append("P3_GPL_CLOSED_OK expected False")
    try:
        if mod.max_equal_vms(64, 4, 8) != 7:
            errs.append("max_equal_vms(64, 4, 8) expected 7")
    except Exception as exc:
        errs.append(f"max_equal_vms error: {exc}")
    return errs
