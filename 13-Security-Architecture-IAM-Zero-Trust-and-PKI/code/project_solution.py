"""Unit 13 Capstone Solution — Zero Trust Auth, Salted Vault & PKI Gate."""

import hashlib
import hmac


def evaluate_iam_pki_gate(password: str, salt: bytes, candidate: str, zt_req: dict, cert_chain: list[dict], epoch: int) -> dict[str, object]:
    d1 = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    d2 = hashlib.pbkdf2_hmac("sha256", candidate.encode(), salt, 100_000)
    pwd_ok = hmac.compare_digest(d1, d2)
    zt_ok = bool(zt_req.get("mfa_verified") and zt_req.get("device_compliant"))
    cert_ok = all(not c.get("revoked") and c["not_before"] <= epoch <= c["not_after"] for c in cert_chain)
    return {"access_granted": bool(pwd_ok and zt_ok and cert_ok), "pwd_ok": pwd_ok, "zt_ok": zt_ok, "cert_ok": cert_ok}
