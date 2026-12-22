import unittest
import lab


class TestUnit10Lab(unittest.TestCase):
    def test_port_hardening(self):
        ports = [
            {"port": "Fa0/1", "role": "access", "port_security": True, "bpdu_guard": True, "dhcp_trusted": False},
            {"port": "Fa0/2", "role": "access", "port_security": False, "bpdu_guard": True, "dhcp_trusted": False},
            {"port": "Gi0/1", "role": "uplink", "port_security": False, "bpdu_guard": False, "dhcp_trusted": True},
        ]
        self.assertEqual(lab.audit_switch_port_hardening(ports)["noncompliant_access_ports"], ["Fa0/2"])

    def test_wireless_evil_twin(self):
        beacons = [
            {"ssid": "CorpWiFi", "bssid": "AA:BB:CC:11:22:33", "security": "WPA3-SAE", "wps_enabled": False},
            {"ssid": "CorpWiFi", "bssid": "DE:AD:BE:00:00:01", "security": "OPEN", "wps_enabled": False},
        ]
        self.assertEqual(lab.detect_wireless_threats(beacons, "CorpWiFi", ["AA:BB:CC"]), ["EVIL_TWIN:DE:AD:BE:00:00:01"])

    def test_hsrp_election(self):
        r = [{"name": "R1", "priority": 100, "ip": "10.0.1.2"}, {"name": "R2", "priority": 150, "ip": "10.0.1.3"}]
        self.assertEqual(lab.select_hsrp_active_router(r), "R2")


if __name__ == "__main__":
    unittest.main()
