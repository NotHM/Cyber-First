import unittest
import project_starter


class TestUnit08Project(unittest.TestCase):
    def test_campus_design(self):
        res = project_starter.design_small_campus("10.50.0.0/24", [("Servers", 50), ("Clients", 100)], [22, 443, 23])
        self.assertEqual(res["allocations"][0]["cidr"], "10.50.0.0/25")
        self.assertEqual(res["insecure_ports"], [23])
        self.assertFalse(res["hardened"])


if __name__ == "__main__":
    unittest.main()
