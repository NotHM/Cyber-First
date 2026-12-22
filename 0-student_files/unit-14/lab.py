"""Unit 14 Student Lab — SIEM Correlation, OWASP Defense, S3 Audit & DRP Tiering."""


def correlate_siem_stream(events: list[dict], z_threshold: float = 2.5) -> dict[str, list[str]]:
    """Detect BRUTE_FORCE_COMPROMISE, IMPOSSIBLE_TRAVEL, and statistical egress Z-score anomalies."""
    raise NotImplementedError("TODO: Implement SIEM + statistical anomaly correlator.")


def sanitize_html_and_path(text: str, base_dir: str, rel_path: str) -> dict[str, object]:
    """Escape HTML special chars to stop XSS and enforce canonical base_dir traversal jail."""
    raise NotImplementedError("TODO: Implement OWASP XSS escaping and path-traversal jail.")


def recommend_drp_tier(rpo_minutes: int, rto_minutes: int) -> str:
    """Return 'Hot Site' (rto<=15 and rpo<=5), 'Warm Site' (rto<=240), or 'Cold Site'."""
    raise NotImplementedError("TODO: Implement RPO/RTO DRP site recommender.")
