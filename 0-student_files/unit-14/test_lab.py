import unittest
import lab


class TestUnit14Lab(unittest.TestCase):
    def test_siem_correlation(self):
        events = [
            {"ts": 100, "event": "AUTH_FAIL", "user": "ops", "src_ip": "203.0.113.88", "bytes_out": 400},
            {"ts": 102, "event": "AUTH_FAIL", "user": "ops", "src_ip": "203.0.113.88", "bytes_out": 410},
            {"ts": 104, "event": "AUTH_FAIL", "user": "ops", "src_ip": "203.0.113.88", "bytes_out": 395},
            {"ts": 108, "event": "AUTH_SUCCESS", "user": "ops", "src_ip": "203.0.113.88", "region": "us-az", "bytes_out": 420},
            {"ts": 170, "event": "AUTH_SUCCESS", "user": "ops", "src_ip": "185.220.101.9", "region": "eu-de", "bytes_out": 430},
            {"ts": 200, "event": "EGRESS", "user": "ops", "src_ip": "185.220.101.9", "bytes_out": 1500000},
        ]
        res = lab.correlate_siem_stream(events)
        self.assertEqual(res["credential_compromise"], ["ops@203.0.113.88"])
        self.assertEqual(res["impossible_travel"], ["ops"])
        self.assertEqual(res["exfiltration_anomalies"], ["ops"])

    def test_owasp_xss_and_path_jail(self):
        res = lab.sanitize_html_and_path("<script>alert(1)</script>", "/srv/uploads", "../../etc/passwd")
        self.assertNotIn("<script>", res["safe_html"])
        self.assertFalse(res["path_allowed"])
        sib = lab.sanitize_html_and_path("ok", "/srv/uploads", "../uploads-evil/a.txt")
        self.assertFalse(sib["path_allowed"])

    def test_drp_tiers(self):
        self.assertEqual(lab.recommend_drp_tier(5, 10), "Hot Site")
        self.assertEqual(lab.recommend_drp_tier(60, 120), "Warm Site")
        self.assertEqual(lab.recommend_drp_tier(1440, 2880), "Cold Site")


if __name__ == "__main__":
    unittest.main()
