import unittest
import project_starter


class TestUnit01Project(unittest.TestCase):
    def test_approved_server_build(self):
        spec = {
            "component_watts": [125, 180, 45, 50],
            "psu_rated_watts": 650,
            "raid_level": "RAID10",
            "drive_count": 4,
            "drive_tb": 2.0,
            "safety": {"esd_strap_grounded": True, "ac_unplugged_discharged": True, "psu_sealed": True, "epa_ewaste": True},
        }
        res = project_starter.evaluate_build_spec(spec)
        self.assertTrue(res["approved"])
        self.assertEqual(res["recommended_psu"], 500)
        self.assertEqual(res["usable_tb"], 4.0)

    def test_rejects_underpowered_or_unsafe(self):
        spec = {
            "component_watts": [200, 300],
            "psu_rated_watts": 550,
            "raid_level": "RAID5",
            "drive_count": 3,
            "drive_tb": 4.0,
            "safety": {"esd_strap_grounded": False, "ac_unplugged_discharged": True, "psu_sealed": True, "epa_ewaste": True},
        }
        res = project_starter.evaluate_build_spec(spec)
        self.assertFalse(res["approved"])
        self.assertFalse(res["psu_ok"])
        self.assertFalse(res["safety_ok"])


if __name__ == "__main__":
    unittest.main()
