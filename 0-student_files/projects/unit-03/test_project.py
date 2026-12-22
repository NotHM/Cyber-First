import unittest
import project_starter


class TestUnit03Project(unittest.TestCase):
    def test_audit_findings(self):
        entries = [
            {"path": "/tmp", "octal": "1777", "is_dir": True},
            {"path": "/var/www/upload.sh", "octal": "0777", "is_dir": False},
            {"path": "/usr/local/bin/vim", "octal": "4755", "is_dir": False},
            {"path": "/etc/app/api.key", "octal": "0644", "is_dir": False},
            {"path": "/etc/app/good.key", "octal": "0600", "is_dir": False},
        ]
        res = project_starter.audit_directory_tree(entries)
        self.assertEqual(res["world_writable"], ["/var/www/upload.sh"])
        self.assertEqual(res["suid_risks"], ["/usr/local/bin/vim"])
        self.assertEqual(res["secret_leaks"], ["/etc/app/api.key"])


if __name__ == "__main__":
    unittest.main()
