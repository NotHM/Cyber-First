import unittest
import lab


class TestUnit15Lab(unittest.TestCase):
    def test_roe_gate(self):
        self.assertTrue(lab.authorize_pentest_target("10.10.20.5", ["10.10.20.0/24"], True))
        self.assertFalse(lab.authorize_pentest_target("10.10.20.5", ["10.10.20.0/24"], False))
        self.assertFalse(lab.authorize_pentest_target("198.51.100.5", ["10.10.20.0/24"], True))

    def test_cvss_triage(self):
        items = [{"id": "CVE-B", "cvss": 6.5}, {"id": "CVE-A", "cvss": 9.8}, {"id": "CVE-C", "cvss": 7.5}]
        res = lab.prioritize_vulnerabilities(items)
        self.assertEqual([(r["id"], r["severity"]) for r in res], [("CVE-A", "CRITICAL"), ("CVE-C", "HIGH"), ("CVE-B", "MEDIUM")])

    def test_gtfobins_audit(self):
        bins = ["/usr/bin/passwd", "/usr/bin/find", "/usr/bin/python3", "/usr/bin/sudo"]
        self.assertEqual(lab.audit_suid_gtfobins(bins), ["/usr/bin/find", "/usr/bin/python3"])


if __name__ == "__main__":
    unittest.main()
