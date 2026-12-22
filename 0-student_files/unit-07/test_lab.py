import unittest
import lab


class TestUnit07Lab(unittest.TestCase):
    def test_osi_layers(self):
        self.assertEqual(lab.map_osi_layer(2), {"name": "Data Link", "pdu": "Frame", "tcpip": "Network Access"})
        self.assertEqual(lab.map_osi_layer(3)["pdu"], "Packet")
        self.assertEqual(lab.map_osi_layer(4)["pdu"], "Segment")

    def test_cam_switch(self):
        events = [
            ("Gi0/1", "AA:AA:AA:00:00:01", "AA:AA:AA:00:00:02"),
            ("Gi0/2", "AA:AA:AA:00:00:02", "AA:AA:AA:00:00:01"),
        ]
        res = lab.simulate_cam_switch(events)
        self.assertEqual(res["actions"], ["FLOOD_EXCEPT:Gi0/1", "FORWARD:Gi0/1"])

    def test_arp_spoof_detection(self):
        arp = [("192.168.1.1", "00:11:22:33:44:55"), ("192.168.1.10", "AA:BB:CC:DD:EE:01"), ("192.168.1.1", "DE:AD:BE:EF:00:01")]
        self.assertEqual(lab.detect_arp_spoofing(arp), ["192.168.1.1"])


if __name__ == "__main__":
    unittest.main()
