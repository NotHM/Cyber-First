import unittest
import project_starter


class TestUnit11Project(unittest.TestCase):
    def test_branch_routing(self):
        g = {"HQ": [("B1", 10), ("B2", 40)], "B1": [("B2", 5)], "B2": []}
        res = project_starter.plan_branch_routing(g, "HQ", 150)
        self.assertEqual(res["ospf_costs"]["B2"], 15)
        self.assertTrue(res["floating_static_valid"])


if __name__ == "__main__":
    unittest.main()
