import unittest
import project_starter


class TestUnit09Project(unittest.TestCase):
    def test_switched_campus(self):
        sw = [{"name": "CORE1", "priority": 4096, "mac": "00:00:11:22:33:44"}, {"name": "ACC1", "priority": 32768, "mac": "00:00:00:00:00:01"}]
        t1 = {"native_vlan": 999, "allowed_vlans": [10, 20, 30]}
        t2 = {"native_vlan": 999, "allowed_vlans": [10, 20, 30]}
        res = project_starter.audit_switched_campus(sw, t1, t2)
        self.assertEqual(res["root_bridge"], "CORE1")
        self.assertTrue(res["trunk_secure"])


if __name__ == "__main__":
    unittest.main()
