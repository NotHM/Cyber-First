import unittest
import project_starter


class TestUnit06Project(unittest.TestCase):
    def test_rhcsa_remediation(self):
        good = {
            "selinux_mode": "Enforcing",
            "firewall_ports": ["443/tcp"],
            "journal_storage": "persistent",
            "chrony_synced": True,
            "container_rootless": True,
        }
        self.assertTrue(project_starter.evaluate_rhcsa_remediation(good)["passed"])


if __name__ == "__main__":
    unittest.main()
