"""Instructor Verification Spec for Unit 13 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if "NEVER TRUST" not in getattr(mod, "P1_ZERO_TRUST_MOTTO", "").upper():
        errs.append("P1_ZERO_TRUST_MOTTO expected 'Never trust, always verify'")
    if "REVOC" not in getattr(mod, "P2_BIOMETRIC_TRAP", "").upper() and "CHANGE" not in getattr(mod, "P2_BIOMETRIC_TRAP", "").upper():
        errs.append("P2_BIOMETRIC_TRAP expected non-revocable explanation")
    if getattr(mod, "P3_SECURE_DNS_PROTO", "").upper() != "DNSSEC":
        errs.append("P3_SECURE_DNS_PROTO expected 'DNSSEC'")
    try:
        if not (mod.is_symmetric_cipher("AES-256-GCM") and not mod.is_symmetric_cipher("RSA-2048")):
            errs.append("is_symmetric_cipher failed")
    except Exception as exc:
        errs.append(f"is_symmetric_cipher error: {exc}")
    return errs
