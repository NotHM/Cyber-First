import unittest
import lab


class TestUnit02Lab(unittest.TestCase):
    def test_os_roles(self):
        self.assertEqual(lab.classify_os_role("ESXi"), "hypervisor")
        self.assertEqual(lab.classify_os_role("RHEL"), "server")
        self.assertEqual(lab.classify_os_role("Android"), "mobile")

    def test_vm_allocation(self):
        guests = [{"name": "kali", "ram_gb": 8, "vcpus": 2}, {"name": "rhel", "ram_gb": 8, "vcpus": 2}]
        res = lab.allocate_vm_resources(32, 8, guests)
        self.assertTrue(res["fits"])
        self.assertEqual(res["usable_ram_gb"], 28)
        over = lab.allocate_vm_resources(16, 4, guests)
        self.assertFalse(over["fits"])

    def test_license_compliance(self):
        self.assertTrue(lab.evaluate_license_compliance("MIT", True)["allowed"])
        gpl = lab.evaluate_license_compliance("GPL-3.0", True)
        self.assertFalse(gpl["allowed"])
        self.assertTrue(gpl["requires_source_disclosure"])

    def test_sqlite_unpatched(self):
        rows = [("ws-02", "Windows 11", 4), ("srv-01", "RHEL", 9), ("ws-01", "Linux", 2)]
        self.assertEqual(lab.query_unpatched_hosts(rows, 5), ["ws-01", "ws-02"])

    def test_endpoint_hardening(self):
        cfg = {"disk_encryption": True, "host_firewall": True, "auto_updates": True, "least_priv_user": True, "mfa_enabled": False}
        res = lab.score_endpoint_hardening(cfg)
        self.assertEqual(res["score"], 80)
        self.assertFalse(res["hardened"])
        self.assertEqual(res["missing"], ["mfa_enabled"])


if __name__ == "__main__":
    unittest.main()
