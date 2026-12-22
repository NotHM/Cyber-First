import unittest
import lab


class TestUnit01Lab(unittest.TestCase):
    def test_notational_conversions(self):
        self.assertEqual(lab.convert_notational_value("173", 10), {"decimal": 173, "binary": "0b10101101", "hex": "0xAD"})
        self.assertEqual(lab.convert_notational_value("0xFF", 16)["decimal"], 255)
        self.assertEqual(lab.convert_notational_value("11000000", 2)["hex"], "0xC0")
        with self.assertRaises(ValueError):
            lab.convert_notational_value("123", 8)

    def test_psu_wattage_budget(self):
        self.assertEqual(lab.calculate_psu_wattage([65, 220, 45, 30]), 450)
        self.assertEqual(lab.calculate_psu_wattage([101], 1.25), 127)
        with self.assertRaises(ValueError):
            lab.calculate_psu_wattage([100, -5])

    def test_raid_capacity(self):
        self.assertEqual(lab.calculate_raid_capacity("RAID0", 4, 2.0), {"usable_tb": 8.0, "fault_tolerance": 0})
        self.assertEqual(lab.calculate_raid_capacity("RAID5", 4, 4.0), {"usable_tb": 12.0, "fault_tolerance": 1})
        self.assertEqual(lab.calculate_raid_capacity("RAID10", 4, 2.0), {"usable_tb": 4.0, "fault_tolerance": 1})
        with self.assertRaises(ValueError):
            lab.calculate_raid_capacity("RAID5", 2, 4.0)

    def test_filesystem_selection(self):
        self.assertEqual(lab.select_filesystem("Windows", 12.0, True), "exFAT")
        self.assertEqual(lab.select_filesystem("Windows", 12.0, False), "NTFS")
        self.assertEqual(lab.select_filesystem("macOS", 50.0, False), "APFS")
        self.assertEqual(lab.select_filesystem("Linux", 20000.0, False), "XFS")

    def test_safety_audit(self):
        ok = {"esd_strap_grounded": True, "ac_unplugged_discharged": True, "psu_sealed": True, "li_ion_epa_routed": True, "ewaste_r2_certified": True}
        self.assertTrue(lab.audit_hardware_safety(ok)["passed"])
        bad = dict(ok, psu_sealed=False)
        res = lab.audit_hardware_safety(bad)
        self.assertFalse(res["passed"])
        self.assertIn("psu_sealed", res["violations"])


if __name__ == "__main__":
    unittest.main()
