"""Unit 15 Paper-to-Code Verification Check."""

P1_ROE_REQUIREMENT = ""    # TODO: Mandatory document required BEFORE any active testing ('Signed Rules of Engagement')
P2_OT_PROTOCOL_RISK = ""   # TODO: Why flat IT/OT networks endanger SCADA/ICS ('segmentation' or 'safety')
P3_CVSS_CRITICAL_MIN = 0.0 # TODO: Minimum CVSS v3 score for Critical severity (e.g. 9.0)


def is_high_or_critical_cvss(score: float) -> bool:
    """Return True iff 7.0 <= score <= 10.0."""
    raise NotImplementedError("TODO: Implement CVSS >= 7.0 filter.")
