import unittest
import lab


class TestUnit12Lab(unittest.TestCase):
    def test_first_match_acl_and_shadowing(self):
        rules = [
            {"action": "PERMIT", "proto": "TCP", "src": "ANY", "dst": "10.60.1.0/24", "dst_port": 443},
            {"action": "DENY", "proto": "TCP", "src": "198.51.100.44", "dst": "10.60.1.0/24", "dst_port": 443},
        ]
        pkt = {"proto": "TCP", "src_ip": "198.51.100.44", "dst_ip": "10.60.1.10", "dst_port": 443}
        # Rule 0 shadows Rule 1!
        self.assertEqual(lab.evaluate_acl(pkt, rules), {"action": "PERMIT", "matched_rule_index": 0})
        implicit = {"proto": "TCP", "src_ip": "203.0.113.5", "dst_ip": "10.60.1.10", "dst_port": 22}
        self.assertEqual(lab.evaluate_acl(implicit, rules)["action"], "DENY")

    def test_shadow_detector(self):
        rules = [
            {"action": "PERMIT", "proto": "ANY", "src": "ANY", "dst": "ANY", "dst_port": "ANY"},
            {"action": "DENY", "proto": "TCP", "src": "203.0.113.9", "dst": "10.0.0.5", "dst_port": 22},
        ]
        self.assertEqual(lab.detect_shadowed_acl_rules(rules), [1])

    def test_nat_pat(self):
        tbl = {}
        a = lab.translate_nat_pat("192.168.1.10", 51000, "203.0.113.1", tbl)
        b = lab.translate_nat_pat("192.168.1.11", 51000, "203.0.113.1", tbl)
        self.assertNotEqual(a, b)
        self.assertEqual(lab.translate_nat_pat("192.168.1.10", 51000, "203.0.113.1", tbl), a)


if __name__ == "__main__":
    unittest.main()
