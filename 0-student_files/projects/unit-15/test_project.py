import unittest
import project_starter


class TestUnit15Project(unittest.TestCase):
    def test_pentest_triage(self):
        vulns = [{"id": "CVE-2024-9999", "cvss": 9.1}, {"id": "CVE-2024-1111", "cvss": 3.5}]
        res = project_starter.build_pentest_triage("10.20.0.5", ["10.20.0.0/24"], True, vulns, ["/usr/bin/vim"])
        self.assertTrue(res["authorized"])
        self.assertEqual(res["urgent_cves"], ["CVE-2024-9999"])
        self.assertEqual(res["suid_privesc_risks"], ["/usr/bin/vim"])


if __name__ == "__main__":
    unittest.main()
