import unittest
import project_starter


class TestUnit04Project(unittest.TestCase):
    def test_capstone_audit(self):
        good = '#!/usr/bin/env bash\nset -euo pipefail\necho "safe"\n'
        log = "Failed password for ops from 203.0.113.19\nDetected CVE-2025-1001"
        res = project_starter.run_script_and_log_audit(good, log)
        self.assertTrue(res["script_safe"])
        self.assertEqual(res["ips"], ["203.0.113.19"])
        self.assertEqual(res["cves"], ["CVE-2025-1001"])


if __name__ == "__main__":
    unittest.main()
