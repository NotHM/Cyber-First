import unittest
import lab


class TestUnit06Lab(unittest.TestCase):
    def test_cron_validation(self):
        self.assertTrue(lab.validate_cron_expression("15 2 * * 1-5"))
        self.assertTrue(lab.validate_cron_expression("*/5 * * * *"))
        self.assertFalse(lab.validate_cron_expression("65 2 * * *"))
        self.assertFalse(lab.validate_cron_expression("* * *"))

    def test_selinux_and_firewall(self):
        ok = lab.audit_selinux_and_firewall("Enforcing", "httpd_sys_content_t", ["443/tcp"], "443/tcp")
        self.assertTrue(ok["secure_posture"])
        self.assertTrue(ok["web_accessible"])
        bad = lab.audit_selinux_and_firewall("Permissive", "user_home_t", ["22/tcp"], "443/tcp")
        self.assertFalse(bad["secure_posture"])
        self.assertFalse(bad["web_accessible"])

    def test_journal_anomalies(self):
        rows = [
            {"ts": 100, "event": "AUTH_FAIL", "src_ip": "203.0.113.5"},
            {"ts": 102, "event": "AUTH_FAIL", "src_ip": "203.0.113.5"},
            {"ts": 99, "event": "AUTH_FAIL", "src_ip": "203.0.113.5"},
        ]
        res = lab.detect_ntp_and_auth_anomalies(rows)
        self.assertTrue(res["ntp_skew_detected"])
        self.assertEqual(res["brute_force_ips"], ["203.0.113.5"])


if __name__ == "__main__":
    unittest.main()
