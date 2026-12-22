import unittest
import lab


class TestUnit04Lab(unittest.TestCase):
    def test_lint_bash_script(self):
        bad = "#!/bin/bash\nrm -rf $TARGET\nNOW=`date`\n"
        self.assertEqual(
            lab.lint_bash_script(bad),
            ["MISSING_SHEBANG", "MISSING_STRICT_MODE", "UNQUOTED_RM_VAR", "LEGACY_BACKTICKS"],
        )
        good = '#!/usr/bin/env bash\nset -euo pipefail\nrm -rf "${TARGET:?}"\n'
        self.assertEqual(lab.lint_bash_script(good), [])

    def test_extract_iocs(self):
        log = "Failed password for invalid user deploy from 203.0.113.44\nAlert CVE-2024-3094 on 198.51.100.9\n"
        res = lab.extract_iocs_regex(log)
        self.assertEqual(res["ipv4_addrs"], ["198.51.100.9", "203.0.113.44"])
        self.assertEqual(res["cve_ids"], ["CVE-2024-3094"])
        self.assertEqual(res["failed_users"], ["deploy"])

    def test_password_policy(self):
        self.assertTrue(lab.evaluate_password_policy("Tigers#Climb2026!")["valid"])
        weak = lab.evaluate_password_policy("Password123!")
        self.assertFalse(weak["valid"])
        self.assertIn("COMMON_PATTERN", weak["reasons"])

    def test_cia_classification(self):
        self.assertEqual(lab.classify_cia_impact("data_leak"), "Confidentiality")
        self.assertEqual(lab.classify_cia_impact("checksum_tamper"), "Integrity")
        self.assertEqual(lab.classify_cia_impact("ddos_outage"), "Availability")


if __name__ == "__main__":
    unittest.main()
