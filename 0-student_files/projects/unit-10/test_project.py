import unittest
import project_starter


class TestUnit10Project(unittest.TestCase):
    def test_lan_wlan_posture(self):
        ports = [{"port": "Fa0/1", "role": "access", "port_security": True, "bpdu_guard": True}]
        beacons = [{"ssid": "SecLab", "bssid": "00:11:22:AA:BB:CC", "security": "WPA3-SAE"}]
        res = project_starter.audit_lan_wlan_posture(ports, beacons, "SecLab", ["00:11:22"])
        self.assertTrue(res["secure"])


if __name__ == "__main__":
    unittest.main()
