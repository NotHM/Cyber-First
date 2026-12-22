import unittest
import lab


class TestUnit09Lab(unittest.TestCase):
    def test_trunk_audit(self):
        a = {"native_vlan": 99, "allowed_vlans": [10, 20, 99]}
        b = {"native_vlan": 1, "allowed_vlans": [10, 20, 99]}
        res = lab.audit_trunk_native_vlans(a, b)
        self.assertFalse(res["healthy"])
        self.assertFalse(res["native_match"])

    def test_stp_root_election(self):
        switches = [
            {"name": "SW-DIST", "priority": 24576, "mac": "00:11:22:33:44:55"},
            {"name": "SW-CORE", "priority": 4096, "mac": "00:aa:bb:cc:dd:ee"},
            {"name": "SW-ACC", "priority": 32768, "mac": "00:00:00:00:00:01"},
        ]
        self.assertEqual(lab.elect_stp_root_bridge(switches), "SW-CORE")

    def test_etherchannel(self):
        p1 = {"speed_mbps": 1000, "duplex": "full", "allowed_vlans": [10, 20], "lacp_mode": "passive"}
        p2 = {"speed_mbps": 1000, "duplex": "full", "allowed_vlans": [10, 20], "lacp_mode": "passive"}
        res = lab.check_etherchannel_compatibility(p1, p2)
        self.assertFalse(res["bundle_up"])
        self.assertIn("BOTH_PASSIVE_NO_NEGOTIATION", res["reasons"])
        p2["lacp_mode"] = "active"
        self.assertTrue(lab.check_etherchannel_compatibility(p1, p2)["bundle_up"])


if __name__ == "__main__":
    unittest.main()
