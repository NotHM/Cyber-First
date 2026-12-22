"""Instructor Verification Spec for Unit 05 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_HASH_FILE", "") != "/etc/shadow":
        errs.append("P1_HASH_FILE expected '/etc/shadow'")
    if getattr(mod, "P2_SSH_KEY_ALGO", "").lower() != "ed25519":
        errs.append("P2_SSH_KEY_ALGO expected 'ed25519'")
    if getattr(mod, "P3_ADMIN_GROUP_RHEL", "").lower() != "wheel":
        errs.append("P3_ADMIN_GROUP_RHEL expected 'wheel'")
    try:
        if not (mod.is_valid_nice_value(-20) and mod.is_valid_nice_value(19) and not mod.is_valid_nice_value(20)):
            errs.append("is_valid_nice_value range check failed")
    except Exception as exc:
        errs.append(f"is_valid_nice_value error: {exc}")
    return errs
