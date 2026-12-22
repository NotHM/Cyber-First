import unittest
import project_starter


class TestUnit12Project(unittest.TestCase):
    def test_edge_firewall(self):
        rules = [
            {"action": "DENY", "src": "198.51.100.44/32", "dst_port": 443},
            {"action": "PERMIT", "src": "ANY", "dst_port": 443},
        ]
        pkts = [{"src_ip": "198.51.100.44", "dst_port": 443}, {"src_ip": "203.0.113.10", "dst_port": 443}]
        vpn = {"ike_version": 2, "protocol": "ESP", "cipher": "AES-256-GCM"}
        res = project_starter.verify_edge_firewall(pkts, rules, vpn)
        self.assertEqual(res["decisions"], ["DENY", "PERMIT"])
        self.assertTrue(res["vpn_secure"])


if __name__ == "__main__":
    unittest.main()
