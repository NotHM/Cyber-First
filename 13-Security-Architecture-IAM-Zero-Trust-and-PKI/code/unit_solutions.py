"""Unit 13 Reference Solution — Salted PBKDF2 Hashing, HMAC, Zero Trust & PKI Chain."""

import hashlib
import hmac


def hash_and_verify_password(password: str, salt: bytes, candidate: str) -> dict[str, object]:
    if not salt or len(salt) < 16:
        raise ValueError("Salt must be at least 16 bytes")
    digest_stored = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    digest_cand = hashlib.pbkdf2_hmac("sha256", candidate.encode("utf-8"), salt, 100_000)
    return {
        "digest_hex": digest_stored.hex(),
        "verified": hmac.compare_digest(digest_stored, digest_cand),
    }


def evaluate_zero_trust_access(req: dict) -> dict[str, object]:
    reasons = []
    if not req.get("authenticated"):
        reasons.append("UNAUTHENTICATED")
    if not req.get("mfa_verified"):
        reasons.append("MFA_REQUIRED")
    if not req.get("device_compliant"):
        reasons.append("UNTRUSTED_DEVICE")
    allowed = req.get("role_permissions", {}).get(req.get("role", ""), set())
    if req.get("action") not in allowed:
        reasons.append("RBAC_DENIED")
    return {"allow": len(reasons) == 0, "reasons": reasons}


def verify_x509_chain_record(chain: list[dict], current_epoch: int) -> dict[str, object]:
    if not chain:
        return {"valid": False, "errors": ["EMPTY_CHAIN"]}
    errors = []
    for idx, cert in enumerate(chain):
        if cert.get("revoked"):
            errors.append(f"REVOKED:{cert['subject']}")
        if not (cert["not_before"] <= current_epoch <= cert["not_after"]):
            errors.append(f"EXPIRED_OR_NOT_YET_VALID:{cert['subject']}")
        if idx + 1 < len(chain):
            if cert["issuer"] != chain[idx + 1]["subject"]:
                errors.append(f"BROKEN_LINK:{cert['subject']}")
    return {"valid": len(errors) == 0, "errors": errors}
