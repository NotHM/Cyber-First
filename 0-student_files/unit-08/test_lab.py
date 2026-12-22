import unittest
import lab


class TestUnit08Lab(unittest.TestCase):
    def test_ipv4_subnet(self):
        res = lab.compute_ipv4_subnet("192.168.10.99/26")
        self.assertEqual(res["network"], "192.168.10.64")
        self.assertEqual(res["broadcast"], "192.168.10.127")
        self.assertEqual(res["netmask"], "255.255.255.192")
        self.assertEqual(res["wildcard"], "0.0.0.63")
        self.assertEqual(res["usable_hosts"], 62)

    def test_vlsm_allocation(self):
        allocs = lab.allocate_vlsm("10.20.0.0/24", [("LAN_B", 25), ("LAN_A", 100), ("WAN", 2)])
        self.assertEqual([a["cidr"] for a in allocs], ["10.20.0.0/25", "10.20.0.128/27", "10.20.0.160/30"])

    def test_ipv4_scopes_and_ports(self):
        self.assertEqual(lab.classify_ipv4_scope("169.254.12.8"), "APIPA")
        self.assertEqual(lab.classify_ipv4_scope("172.16.5.4"), "RFC1918_PRIVATE")
        self.assertEqual(lab.classify_ipv4_scope("198.51.100.10"), "PUBLIC")
        self.assertEqual(lab.classify_iana_port(443), "WELL_KNOWN")
        self.assertEqual(lab.classify_iana_port(5432), "REGISTERED")
        self.assertEqual(lab.classify_iana_port(55000), "DYNAMIC")


if __name__ == "__main__":
    unittest.main()
