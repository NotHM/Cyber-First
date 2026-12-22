import unittest
import project_starter


class TestUnit14Project(unittest.TestCase):
    def test_cloud_and_drp(self):
        buckets = [{"name": "backups", "public_acl": False, "encrypted": True}, {"name": "staging", "public_acl": True, "encrypted": False}]
        res = project_starter.audit_cloud_and_ir(buckets, 5, 10)
        self.assertEqual(res["exposed_buckets"], ["staging"])
        self.assertEqual(res["drp_tier"], "Hot Site")


if __name__ == "__main__":
    unittest.main()
