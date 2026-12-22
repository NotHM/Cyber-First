import unittest
import lab


class TestUnit11Lab(unittest.TestCase):
    def test_longest_prefix_match(self):
        routes = [
            {"prefix": "0.0.0.0/0", "next_hop": "198.51.100.1", "ad": 1, "metric": 0},
            {"prefix": "10.20.0.0/16", "next_hop": "10.0.0.2", "ad": 110, "metric": 20},
            {"prefix": "10.20.4.0/24", "next_hop": "10.0.0.3", "ad": 110, "metric": 30},
        ]
        self.assertEqual(lab.lookup_longest_prefix("10.20.4.88", routes)["next_hop"], "10.0.0.3")
        self.assertEqual(lab.lookup_longest_prefix("203.0.113.5", routes)["next_hop"], "198.51.100.1")

    def test_dijkstra_spf(self):
        g = {
            "R1": [("R2", 10), ("R3", 50)],
            "R2": [("R1", 10), ("R3", 15)],
            "R3": [("R1", 50), ("R2", 15)],
        }
        self.assertEqual(lab.shortest_path_ospf(g, "R1"), {"R1": 0, "R2": 10, "R3": 25})

    def test_ospf_adjacency(self):
        a = {"router_id": "1.1.1.1", "area": 0, "hello_sec": 10, "dead_sec": 40, "subnet": "10.0.0.0/30", "mtu": 1500}
        b = {"router_id": "2.2.2.2", "area": 0, "hello_sec": 5, "dead_sec": 40, "subnet": "10.0.0.0/30", "mtu": 1500}
        res = lab.check_ospf_adjacency(a, b)
        self.assertFalse(res["full_adjacency"])
        self.assertEqual(res["mismatches"], ["hello_sec"])


if __name__ == "__main__":
    unittest.main()
