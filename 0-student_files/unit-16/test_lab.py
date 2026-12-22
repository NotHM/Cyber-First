import unittest
import lab


class TestUnit16Lab(unittest.TestCase):
    def test_quantitative_risk(self):
        res = lab.compute_quantitative_risk(100000.0, 0.40, 0.50, 12000.0)
        self.assertEqual(res["sle"], 40000.0)
        self.assertEqual(res["ale"], 20000.0)
        self.assertEqual(res["recommend"], "MITIGATE")
        self.assertEqual(res["net_annual_savings"], 8000.0)

    def test_compliance_mapper(self):
        prof = {"cardholder": True, "healthcare_phi": True, "eu_residents": False, "student_records": True, "public_finance": False}
        self.assertEqual(lab.map_compliance_frameworks(prof), ["FERPA", "HIPAA", "PCI-DSS"])

    def test_nist_csf_2(self):
        tiers = {"Govern": 4, "Identify": 3, "Protect": 4, "Detect": 3, "Respond": 3, "Recover": 2}
        res = lab.score_nist_csf_maturity(tiers)
        self.assertFalse(res["compliant"])
        self.assertEqual(res["gaps"], ["Recover"])


if __name__ == "__main__":
    unittest.main()
