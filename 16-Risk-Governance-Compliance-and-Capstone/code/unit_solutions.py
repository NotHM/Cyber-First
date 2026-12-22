"""Unit 16 Reference Solution — Quantitative Risk (SLE/ALE), Compliance Mapping & Capstone."""


def compute_quantitative_risk(asset_value: float, exposure_factor: float, aro: float, control_annual_cost: float) -> dict[str, object]:
    if asset_value < 0 or not (0.0 <= exposure_factor <= 1.0) or aro < 0 or control_annual_cost < 0:
        raise ValueError("Invalid risk parameters")
    sle = round(asset_value * exposure_factor, 2)
    ale = round(sle * aro, 2)
    worth_buying = ale > control_annual_cost
    return {
        "sle": sle,
        "ale": ale,
        "recommend": "MITIGATE" if worth_buying else "ACCEPT_OR_TRANSFER",
        "net_annual_savings": round(ale - control_annual_cost, 2),
    }


def map_compliance_frameworks(data_profile: dict[str, bool]) -> list[str]:
    rules = (
        ("cardholder", "PCI-DSS"),
        ("healthcare_phi", "HIPAA"),
        ("eu_residents", "GDPR"),
        ("student_records", "FERPA"),
        ("public_finance", "SOX"),
    )
    return sorted(label for flag, label in rules if data_profile.get(flag, False))


def score_nist_csf_maturity(functions_scores: dict[str, int]) -> dict[str, object]:
    required = ("Govern", "Identify", "Protect", "Detect", "Respond", "Recover")
    gaps = [fn for fn in required if int(functions_scores.get(fn, 0)) < 3]
    avg = round(sum(int(functions_scores.get(fn, 0)) for fn in required) / len(required), 2)
    return {"compliant": len(gaps) == 0, "gaps": gaps, "average_tier": avg}
