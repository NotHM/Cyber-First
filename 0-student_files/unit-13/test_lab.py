import unittest
import lab


class TestUnit13Lab(unittest.TestCase):
    def test_pbkdf2_and_timing_safe(self):
        salt = b"0123456789abcdef"
        ok = lab.hash_and_verify_password("CorrectHorse#99", salt, "CorrectHorse#99")
        bad = lab.hash_and_verify_password("CorrectHorse#99", salt, "WrongPassword")
        self.assertTrue(ok["verified"])
        self.assertFalse(bad["verified"])
        self.assertEqual(len(ok["digest_hex"]), 64)

    def test_zero_trust_pdp(self):
        perms = {"analyst": {"read_logs"}, "admin": {"read_logs", "rotate_keys"}}
        req = {"authenticated": True, "mfa_verified": True, "device_compliant": True, "role": "analyst", "role_permissions": perms, "action": "rotate_keys"}
        res = lab.evaluate_zero_trust_access(req)
        self.assertFalse(res["allow"])
        self.assertIn("RBAC_DENIED", res["reasons"])

    def test_x509_chain(self):
        chain = [
            {"subject": "web.corp", "issuer": "IntCA", "not_before": 100, "not_after": 500, "revoked": False},
            {"subject": "IntCA", "issuer": "RootCA", "not_before": 50, "not_after": 1000, "revoked": False},
        ]
        self.assertTrue(lab.verify_x509_chain_record(chain, 250)["valid"])
        chain[0]["revoked"] = True
        self.assertFalse(lab.verify_x509_chain_record(chain, 250)["valid"])


if __name__ == "__main__":
    unittest.main()
