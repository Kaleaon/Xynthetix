"""Tests for the contact force limits model (safety/).

Expected values are the numbers printed in section 4 of
docs/safety-standards-personal-robots.md, plus derived quantities
recomputed here from the note's formulas independently of the
model code.
"""

import math
import unittest

from safety import (
    BODY_LOCATIONS,
    BODY_REGIONS,
    check_contact,
    deflection_at_limit_mm,
    effective_robot_mass_kg,
    energy_limit_j,
    fraction_of_body_weight,
    impact_force_n,
    location,
    max_relative_speed_m_s,
    min_contact_area_cm2,
    pressure_n_per_cm2,
    reduced_mass_kg,
    region,
    series_spring_n_per_mm,
    speed_floor_m_s,
    speed_table,
    weight_equivalent_kg,
)

# Note section 4.3 table, m_R = 12 kg:
# region -> (transient F N, k N/mm, m_H kg, mu kg, E J, v m/s)
DOC_SPEED_TABLE = {
    "Hands and fingers": (280, 75, 0.6, 0.57, 0.52, 1.35),
    "Lower arms and wrists": (320, 40, 2, 1.71, 1.28, 1.22),
    "Upper arms and elbows": (300, 30, 3, 2.40, 1.50, 1.12),
    "Back and shoulders": (420, 35, 40, 9.23, 2.52, 0.74),
    "Chest": (280, 25, 40, 9.23, 1.57, 0.58),
    "Abdomen": (220, 10, 40, 9.23, 2.42, 0.72),
    "Pelvis": (360, 25, 40, 9.23, 2.59, 0.75),
    "Thighs and knees": (440, 50, 75, 10.34, 1.94, 0.61),
    "Lower legs": (260, 60, 75, 10.34, 0.56, 0.33),
}


class TestLocationTable(unittest.TestCase):
    def test_29_locations(self):
        self.assertEqual(len(BODY_LOCATIONS), 29)

    def test_binding_numbers_from_note(self):
        # "the face tolerates 65 N quasi-static, the chest 140 N,
        # the abdomen 110 N, the shin and calf 130 N"
        self.assertEqual(location("Masticatory muscle (face)").quasi_static_force_n, 65)
        self.assertEqual(location("Sternum (chest)").quasi_static_force_n, 140)
        self.assertEqual(location("Abdominal muscle").quasi_static_force_n, 110)
        self.assertEqual(location("Middle of shin").quasi_static_force_n, 130)
        self.assertEqual(location("Calf muscle").quasi_static_force_n, 130)

    def test_transient_is_double_except_head_and_face(self):
        for row in BODY_LOCATIONS:
            factor = 1 if row.head_or_face else 2
            self.assertEqual(row.transient_force_n, factor * row.quasi_static_force_n)
            self.assertEqual(
                row.transient_pressure_n_per_cm2,
                factor * row.quasi_static_pressure_n_per_cm2,
            )

    def test_exactly_three_head_face_rows(self):
        head = [r.name for r in BODY_LOCATIONS if r.head_or_face]
        self.assertEqual(
            head,
            [
                "Forehead (skull/forehead)",
                "Temple (skull/forehead)",
                "Masticatory muscle (face)",
            ],
        )

    def test_unknown_location_raises(self):
        with self.assertRaises(KeyError):
            location("Elbow")


class TestPressureAndContactCheck(unittest.TestCase):
    def test_note_pressure_example(self):
        # 140 N over 1 cm2 is 140 N/cm2; over 10 cm2 it is 14 N/cm2.
        self.assertEqual(pressure_n_per_cm2(140, 1), 140)
        self.assertEqual(pressure_n_per_cm2(140, 10), 14)

    def test_min_contact_area(self):
        self.assertAlmostEqual(min_contact_area_cm2(140, 120), 140 / 120)

    def test_both_limits_apply_at_once(self):
        # 140 N on the sternum is exactly the quasi-static force
        # limit, but on a 0.5 cm2 patch the pressure (280 N/cm2)
        # is past the 120 N/cm2 limit: force passes, check fails.
        check = check_contact("Sternum (chest)", 140, 0.5)
        self.assertEqual(check.force_utilisation, 1.0)
        self.assertGreater(check.pressure_utilisation, 1.0)
        self.assertFalse(check.ok)
        self.assertEqual(check.binding, "pressure")

    def test_wide_patch_is_force_bound(self):
        check = check_contact("Sternum (chest)", 140, 10)
        self.assertTrue(check.ok)
        self.assertEqual(check.binding, "force")

    def test_transient_doubles_both_limits(self):
        # A 280 N palm squeeze: at the transient limit, twice the
        # quasi-static (clamping) limit.
        self.assertTrue(check_contact("Palm, dominant hand", 280, 10, transient=True).ok)
        self.assertFalse(check_contact("Palm, dominant hand", 280, 10).ok)

    def test_face_gets_no_transient_relief(self):
        check = check_contact("Masticatory muscle (face)", 100, 10, transient=True)
        self.assertEqual(check.force_limit_n, 65)
        self.assertFalse(check.ok)

    def test_crossover_area_range(self):
        # Derived: F/p over all 29 rows spans 0.47-1.31 cm2.
        areas = {r.name: r.crossover_area_cm2 for r in BODY_LOCATIONS}
        self.assertAlmostEqual(min(areas.values()), 140 / 300)  # forefinger pad
        self.assertAlmostEqual(max(areas.values()), 210 / 160)  # shoulder joint
        self.assertLess(max(areas.values()), 1.32)
        self.assertGreater(min(areas.values()), 0.46)

    def test_at_crossover_both_bind(self):
        row = location("Sternum (chest)")
        check = check_contact(row, row.quasi_static_force_n, row.crossover_area_cm2)
        self.assertTrue(check.ok)
        self.assertEqual(check.binding, "both")

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            pressure_n_per_cm2(10, 0)
        with self.assertRaises(ValueError):
            check_contact("Sternum (chest)", -1, 1)


class TestWeightEquivalents(unittest.TestCase):
    def test_sternum_resting_load(self):
        self.assertAlmostEqual(weight_equivalent_kg(140), 140 / 9.81)
        self.assertAlmostEqual(fraction_of_body_weight(140, 100), 140 / 981)

    def test_face_and_abdomen(self):
        self.assertAlmostEqual(weight_equivalent_kg(65), 6.63, places=2)
        self.assertAlmostEqual(weight_equivalent_kg(110), 11.21, places=2)


class TestBodyModel(unittest.TestCase):
    def test_nine_regions(self):
        self.assertEqual(len(BODY_REGIONS), 9)

    def test_effective_robot_mass_example(self):
        # 20 kg moving mass + 2 kg payload -> m_R = 12 kg.
        self.assertEqual(effective_robot_mass_kg(20, 2), 12)

    def test_reduced_mass(self):
        self.assertAlmostEqual(reduced_mass_kg(40, 12), 1 / (1 / 40 + 1 / 12))
        self.assertAlmostEqual(reduced_mass_kg(0.6, 12), 0.571, places=3)

    def test_doc_speed_table_reproduces(self):
        for name, (force, k, m_h, mu, energy, speed) in DOC_SPEED_TABLE.items():
            row = region(name)
            self.assertEqual(row.transient_force_n, force, name)
            self.assertEqual(row.spring_n_per_mm, k, name)
            self.assertEqual(row.body_mass_kg, m_h, name)
            self.assertAlmostEqual(reduced_mass_kg(m_h, 12), mu, places=2, msg=name)
            self.assertAlmostEqual(energy_limit_j(row), energy, places=2, msg=name)
            self.assertAlmostEqual(
                max_relative_speed_m_s(row, 12), speed, places=2, msg=name
            )

    def test_speed_table_helper_matches(self):
        rows = speed_table(12)
        self.assertEqual(len(rows), 9)
        chest = next(r for r in rows if r["region"] == "Chest")
        self.assertAlmostEqual(chest["max_relative_speed_m_s"], 0.58, places=2)

    def test_energy_at_speed_limit(self):
        # 0.5 * mu * v^2 at the speed limit equals F^2 / (2k).
        for row in BODY_REGIONS:
            mu = reduced_mass_kg(row.body_mass_kg, 12)
            v = max_relative_speed_m_s(row, 12)
            self.assertAlmostEqual(0.5 * mu * v * v, energy_limit_j(row), places=9)

    def test_impact_force_inverts_speed_model(self):
        for row in BODY_REGIONS:
            v = max_relative_speed_m_s(row, 12)
            self.assertAlmostEqual(
                impact_force_n(row, v, 12), row.transient_force_n, places=9
            )

    def test_deflection_at_limit(self):
        self.assertAlmostEqual(deflection_at_limit_mm("Abdomen"), 22.0)
        self.assertAlmostEqual(deflection_at_limit_mm("Chest"), 11.2)
        self.assertAlmostEqual(deflection_at_limit_mm("Hands and fingers"), 280 / 75)

    def test_speed_falls_with_robot_mass(self):
        for row in BODY_REGIONS:
            speeds = [max_relative_speed_m_s(row, m) for m in (5, 12, 50, 500)]
            self.assertEqual(speeds, sorted(speeds, reverse=True), row.name)
            self.assertGreater(speeds[-1], speed_floor_m_s(row), row.name)

    def test_speed_floor_values(self):
        # Derived: v -> F / sqrt(m_H * k) as m_R -> infinity.
        self.assertAlmostEqual(speed_floor_m_s("Chest"), 280 / math.sqrt(40 * 25000))
        self.assertAlmostEqual(speed_floor_m_s("Chest"), 0.28, places=2)
        self.assertAlmostEqual(speed_floor_m_s("Lower legs"), 0.12, places=2)
        self.assertAlmostEqual(speed_floor_m_s("Hands and fingers"), 1.32, places=2)

    def test_heavy_body_speeds(self):
        # Derived: m_R = 50 kg (100 kg body, M/2, no payload).
        self.assertAlmostEqual(max_relative_speed_m_s("Chest", 50), 0.38, places=2)
        self.assertAlmostEqual(max_relative_speed_m_s("Lower legs", 50), 0.19, places=2)
        # Hands barely move: the person's 0.6 kg caps mu.
        self.assertAlmostEqual(
            max_relative_speed_m_s("Hands and fingers", 50), 1.33, places=2
        )

    def test_unknown_region_raises(self):
        with self.assertRaises(KeyError):
            region("Neck")


class TestPadding(unittest.TestCase):
    def test_series_spring(self):
        self.assertAlmostEqual(series_spring_n_per_mm(25, 25), 12.5)
        self.assertAlmostEqual(series_spring_n_per_mm(25), 25)

    def test_equal_padding_raises_speed_by_sqrt2(self):
        bare = max_relative_speed_m_s("Chest", 12)
        padded = max_relative_speed_m_s("Chest", 12, padding_spring_n_per_mm=25)
        self.assertAlmostEqual(padded / bare, math.sqrt(2))

    def test_padding_deflection_doubles(self):
        # Compression at the 280 N limit: 11.2 mm bare, 22.4 mm with
        # an equal-rate pad in series.
        k_eff = series_spring_n_per_mm(25, 25)
        self.assertAlmostEqual(280 / k_eff, 2 * deflection_at_limit_mm("Chest"))

    def test_impact_force_with_padding(self):
        v = max_relative_speed_m_s("Chest", 12, padding_spring_n_per_mm=25)
        self.assertAlmostEqual(
            impact_force_n("Chest", v, 12, padding_spring_n_per_mm=25), 280, places=9
        )

    def test_invalid_padding_raises(self):
        with self.assertRaises(ValueError):
            max_relative_speed_m_s("Chest", 12, padding_spring_n_per_mm=0)
        with self.assertRaises(ValueError):
            series_spring_n_per_mm()


if __name__ == "__main__":
    unittest.main()
