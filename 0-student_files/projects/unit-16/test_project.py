import unittest
import project_starter


class TestUnit16Project(unittest.TestCase):
    def test_enterprise_capstone(self):
        flags = {"cardholder": True, "healthcare_phi": True}
        csf = {"Govern": 4, "Identify": 4, "Protect": 3, "Detect": 3, "Respond": 4, "Recover": 3}
        res = project_starter.run_enterprise_capstone(250000.0, 0.5, 0.4, 20000.0, flags, csf)
        self.assertEqual(res["ale"], 50000.0)
        self.assertTrue(res["mitigate"])
        self.assertEqual(res["regulations"], ["HIPAA", "PCI-DSS"])
        self.assertTrue(res["csf_ready"])


if __name__ == "__main__":
    unittest.main()
