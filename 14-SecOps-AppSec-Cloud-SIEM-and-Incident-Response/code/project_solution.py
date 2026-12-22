"""Unit 14 Capstone Solution — Cloud S3, OWASP & PICERL Incident Suite."""


def audit_cloud_and_ir(s3_buckets: list[dict], rpo_min: int, rto_min: int) -> dict[str, object]:
    exposed = [b["name"] for b in s3_buckets if b.get("public_acl") or not b.get("encrypted")]
    drp = "Hot Site" if (rto_min <= 15 and rpo_min <= 5) else ("Warm Site" if rto_min <= 240 else "Cold Site")
    return {"exposed_buckets": sorted(exposed), "drp_tier": drp, "cloud_compliant": not exposed}
