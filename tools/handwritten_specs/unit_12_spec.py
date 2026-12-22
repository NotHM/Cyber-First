"""Instructor Verification Spec for Unit 12 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if getattr(mod, "P1_WILDCARD_SLASH26", "") != "0.0.0.63":
        errs.append("P1_WILDCARD_SLASH26 expected '0.0.0.63'")
    if "first" not in getattr(mod, "P2_ACL_MATCH_ORDER", "").lower():
        errs.append("P2_ACL_MATCH_ORDER expected 'first-match'")
    if getattr(mod, "P3_IPSEC_ENCRYPT_PROTO", "").upper() != "ESP":
        errs.append("P3_IPSEC_ENCRYPT_PROTO expected 'ESP'")
    try:
        if mod.invert_subnet_mask_octet(224) != 31:
            errs.append("invert_subnet_mask_octet(224) expected 31")
    except Exception as exc:
        errs.append(f"invert_subnet_mask_octet error: {exc}")
    return errs
