"""Instructor Verification Spec for Unit 03 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_OCTAL_RWXR_X___", "") != "0750":
        errs.append("P1_OCTAL_RWXR_X___ expected '0750'")
    if getattr(mod, "P2_STICKY_TMP", "") != "1777":
        errs.append("P2_STICKY_TMP expected '1777'")
    if getattr(mod, "P3_OWNER_0040_CAN_READ", True) is not False:
        errs.append("P3_OWNER_0040_CAN_READ expected False")
    try:
        if mod.umask_effective_file_mode("027") != "640":
            errs.append("umask_effective_file_mode('027') expected '640'")
    except Exception as exc:
        errs.append(f"umask_effective_file_mode error: {exc}")
    return errs
