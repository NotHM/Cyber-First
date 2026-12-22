import unittest
import project_starter


class TestUnit07Project(unittest.TestCase):
    def test_l2_diagnostics(self):
        ev = [("Gi0/1", "00:11:22:00:00:01", "FF:FF:FF:FF:FF:FF")]
        arp = [("10.0.0.1", "00:11:22:00:00:01"), ("10.0.0.1", "DE:AD:00:00:00:02")]
        res = project_starter.analyze_l2_segment(ev, arp, 400)
        self.assertEqual(res["medium"], "MMF")
        self.assertEqual(res["floods"], 1)
        self.assertEqual(res["arp_spoof_ips"], ["10.0.0.1"])


if __name__ == "__main__":
    unittest.main()
