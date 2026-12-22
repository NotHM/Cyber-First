import unittest
import project_starter


class TestUnit13Project(unittest.TestCase):
    def test_iam_pki_gate(self):
        salt = b"randomsalt123456"
        zt = {"mfa_verified": True, "device_compliant": True}
        chain = [{"subject": "app", "not_before": 10, "not_after": 999, "revoked": False}]
        res = project_starter.evaluate_iam_pki_gate("Strong#Pass2026", salt, "Strong#Pass2026", zt, chain, 500)
        self.assertTrue(res["access_granted"])


if __name__ == "__main__":
    unittest.main()
