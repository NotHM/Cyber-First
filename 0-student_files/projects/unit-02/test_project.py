import unittest
import project_starter


class TestUnit02Project(unittest.TestCase):
    def test_fleet_audit(self):
        vms = [{"name": "sensor", "ram_gb": 8, "vcpus": 2}, {"name": "siem", "ram_gb": 12, "vcpus": 4}]
        sec = {"disk_encryption": True, "host_firewall": True, "auto_updates": True, "least_priv_user": True, "backup_321": True}
        res = project_starter.audit_lab_fleet(32, 8, vms, sec)
        self.assertTrue(res["ready"])
        bad = project_starter.audit_lab_fleet(16, 8, vms, sec)
        self.assertFalse(bad["ready"])


if __name__ == "__main__":
    unittest.main()
