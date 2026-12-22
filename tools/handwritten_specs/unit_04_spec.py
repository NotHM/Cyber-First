"""Instructor Verification Spec for Unit 04 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_EXIT_CODE_VAR", "") != "$?":
        errs.append("P1_EXIT_CODE_VAR expected '$?'")
    if "set -euo pipefail" not in getattr(mod, "P2_STRICT_FLAGS", ""):
        errs.append("P2_STRICT_FLAGS expected 'set -euo pipefail'")
    if not getattr(mod, "P3_REGEX_EXACT_IP", ""):
        errs.append("P3_REGEX_EXACT_IP must be non-empty")
    try:
        if not (mod.is_valid_port_number(443) and not mod.is_valid_port_number(0) and not mod.is_valid_port_number(70000)):
            errs.append("is_valid_port_number boundary check failed")
    except Exception as exc:
        errs.append(f"is_valid_port_number error: {exc}")
    return errs
