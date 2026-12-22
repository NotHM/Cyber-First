"""Unit 16 Final 2-Year Capstone Solution — Enterprise Risk, GRC & Defense Scorecard."""


def run_enterprise_capstone(
    asset_val: float,
    ef: float,
    aro: float,
    control_cost: float,
    data_flags: dict[str, bool],
    csf_scores: dict[str, int],
) -> dict[str, object]:
    sle = round(asset_val * ef, 2)
    ale = round(sle * aro, 2)
    regs = sorted(
        label
        for key, label in (("cardholder", "PCI-DSS"), ("healthcare_phi", "HIPAA"), ("eu_residents", "GDPR"), ("student_records", "FERPA"), ("public_finance", "SOX"))
        if data_flags.get(key)
    )
    csf_ok = all(int(csf_scores.get(fn, 0)) >= 3 for fn in ("Govern", "Identify", "Protect", "Detect", "Respond", "Recover"))
    return {
        "ale": ale,
        "mitigate": ale > control_cost,
        "regulations": regs,
        "csf_ready": csf_ok,
    }
