"""Unit 14 Reference Solution — SIEM Correlation, OWASP Defense, S3 Audit & DRP Tiering."""

import html
import math
import os


def correlate_siem_stream(events: list[dict], z_threshold: float = 2.5) -> dict[str, list[str]]:
    fails: dict[str, int] = {}
    compromised = set()
    regions: dict[str, tuple[str, int]] = {}
    travel = set()
    egress = [float(e["bytes_out"]) for e in events if "bytes_out" in e]
    baseline = [b for b in egress if b < 50000] or egress
    mean = sum(baseline) / len(baseline) if baseline else 0.0
    var = sum((b - mean) ** 2 for b in baseline) / len(baseline) if baseline else 0.0
    std = math.sqrt(var) if var > 0 else 1.0
    exfil = set()
    for ev in events:
        ip = ev.get("src_ip", "")
        user = ev.get("user", "")
        kind = ev.get("event", "")
        ts = int(ev.get("ts", 0))
        if kind == "AUTH_FAIL":
            fails[ip] = fails.get(ip, 0) + 1
        elif kind == "AUTH_SUCCESS":
            if fails.get(ip, 0) >= 3:
                compromised.add(f"{user}@{ip}")
            reg = ev.get("region", "")
            if user in regions:
                prev_reg, prev_ts = regions[user]
                if prev_reg and reg and prev_reg != reg and abs(ts - prev_ts) <= 300:
                    travel.add(user)
            regions[user] = (reg, ts)
        if "bytes_out" in ev:
            z = (float(ev["bytes_out"]) - mean) / std
            if z >= z_threshold:
                exfil.add(user)
    return {
        "credential_compromise": sorted(compromised),
        "impossible_travel": sorted(travel),
        "exfiltration_anomalies": sorted(exfil),
    }


def sanitize_html_and_path(text: str, base_dir: str, rel_path: str) -> dict[str, object]:
    safe_html = html.escape(text, quote=True)
    root = os.path.realpath(base_dir)
    target = os.path.realpath(os.path.join(root, rel_path))
    allowed = target == root or target.startswith(root + os.sep)
    return {"safe_html": safe_html, "path_allowed": allowed, "resolved": target}


def recommend_drp_tier(rpo_minutes: int, rto_minutes: int) -> str:
    if rpo_minutes < 0 or rto_minutes < 0:
        raise ValueError("RPO/RTO must be non-negative")
    if rto_minutes <= 15 and rpo_minutes <= 5:
        return "Hot Site"
    if rto_minutes <= 240:
        return "Warm Site"
    return "Cold Site"
