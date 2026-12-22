import unittest
import lab


class TestUnit03Lab(unittest.TestCase):
    def test_symbolic_to_octal(self):
        self.assertEqual(lab.symbolic_to_octal("-rwsr-xr-x"), "4755")
        self.assertEqual(lab.symbolic_to_octal("drwxrws---"), "2770")
        self.assertEqual(lab.symbolic_to_octal("drwxrwxrwt"), "1777")
        self.assertEqual(lab.symbolic_to_octal("rwxr-x---"), "0750")

    def test_posix_owner_precedence_trap(self):
        self.assertFalse(lab.check_posix_access("alice", "devs", "0040", "alice", ["devs"], "r"))
        self.assertTrue(lab.check_posix_access("alice", "devs", "0040", "bob", ["devs"], "r"))
        self.assertTrue(lab.check_posix_access("alice", "devs", "0000", "root", [], "w"))

    def test_normalize_path(self):
        self.assertEqual(lab.normalize_posix_path("/var/log/nginx", "../audit/./auth.log"), "/var/log/audit/auth.log")
        self.assertEqual(lab.normalize_posix_path("/home/student", "/etc/../etc/ssh/sshd_config"), "/etc/ssh/sshd_config")

    def test_pipeline_simulation(self):
        logs = [
            "FAIL sshd 203.0.113.9",
            "OK sshd 192.0.2.5",
            "FAIL sshd 198.51.100.7",
            "FAIL sshd 203.0.113.9",
        ]
        self.assertEqual(lab.simulate_log_pipeline(logs, "FAIL", 2), [("203.0.113.9", 2), ("198.51.100.7", 1)])


if __name__ == "__main__":
    unittest.main()
