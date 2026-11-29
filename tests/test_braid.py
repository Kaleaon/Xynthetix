"""Tests for the braid spec loader and geometry simulator (v0).

Run: python -m unittest discover -s tests -v   (from the repo root)
"""

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from braid import SpecError, load_spec, mckibben_geometry, simulate
from braid.geometry import angle_from_machine, cover_factor
from braid.spec import spec_from_dict

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

BASE = {
    "spec_version": 0,
    "name": "test",
    "carriers": 16,
    "yarn": {"material": "PET", "width_mm": 1.0},
    "core": {"diameter_mm": 10.0},
    "target": {"braid_angle_deg": 45.0, "length_mm": 1000.0},
}


class TestLoader(unittest.TestCase):
    def test_examples_load(self):
        for path in sorted(EXAMPLES.glob("*.braid.json")):
            spec = load_spec(path)
            self.assertEqual(spec.spec_version, 0)

    def test_odd_carriers_rejected(self):
        bad = dict(BASE, carriers=15)
        with self.assertRaises(SpecError):
            spec_from_dict(bad)

    def test_unknown_field_rejected(self):
        bad = dict(BASE, bogus=1)
        with self.assertRaises(SpecError):
            spec_from_dict(bad)

    def test_wrong_version_rejected(self):
        bad = dict(BASE, spec_version=99)
        with self.assertRaises(SpecError):
            spec_from_dict(bad)

    def test_angle_out_of_range_rejected(self):
        bad = dict(BASE, target={"braid_angle_deg": 89.0, "length_mm": 10.0})
        with self.assertRaises(SpecError):
            spec_from_dict(bad)


class TestGeometry(unittest.TestCase):
    def test_machine_angle_45(self):
        # surface speed == takeup speed -> 45 degrees
        angle = angle_from_machine(carrier_rpm=10.0, takeup_mm_per_min=10.0 * math.pi * 10.0,
                                   core_diameter_mm=10.0)
        self.assertAlmostEqual(angle, 45.0, places=6)

    def test_machine_overrides_target(self):
        spec = spec_from_dict(dict(BASE, machine={"carrier_rpm": 12.0, "takeup_mm_per_min": 377.0}))
        result = simulate(spec)
        self.assertEqual(result.angle_source, "machine")
        self.assertAlmostEqual(result.braid_angle_deg, 45.0, delta=0.2)

    def test_yarn_consumption_at_45(self):
        result = simulate(spec_from_dict(BASE))
        self.assertAlmostEqual(result.yarn_per_metre_per_carrier_m, math.sqrt(2), places=6)

    def test_cover_factor_bounds_and_monotonic(self):
        k30 = cover_factor(16, 1.0, 10.0, 30.0)
        k60 = cover_factor(16, 1.0, 10.0, 60.0)
        for k in (k30, k60):
            self.assertGreaterEqual(k.total, 0.0)
            self.assertLessEqual(k.total, 1.0)
            self.assertFalse(k.jammed)
            self.assertAlmostEqual(k.per_direction, k.per_direction_uncapped, places=9)
        # coverage rises with angle in the practical range (yarns pack axially)
        self.assertGreater(k60.total, k30.total)

    def test_cover_factor_full_at_wide_yarn(self):
        k = cover_factor(16, 50.0, 10.0, 45.0)
        self.assertEqual(k.per_direction, 1.0)
        self.assertEqual(k.total, 1.0)
        self.assertTrue(k.jammed)
        self.assertGreater(k.per_direction_uncapped, 1.0)

    def test_stiffness_index_falls_with_angle(self):
        low = simulate(spec_from_dict(dict(BASE, target={"braid_angle_deg": 25.0, "length_mm": 100.0})))
        high = simulate(spec_from_dict(dict(BASE, target={"braid_angle_deg": 65.0, "length_mm": 100.0})))
        self.assertGreater(low.axial_stiffness_index, high.axial_stiffness_index)

    def test_mass_uses_tex(self):
        spec = spec_from_dict(dict(BASE, yarn={"material": "PET", "width_mm": 1.0,
                                               "linear_density_tex": 100.0}))
        result = simulate(spec)
        expected = result.total_yarn_m * 100.0 / 1000.0
        self.assertAlmostEqual(result.braid_mass_g, expected)

    def test_mckibben_zero_force_angle(self):
        # Volume of the ideal sleeve peaks where dV/d(theta) = 0:
        # tan^2(theta) = 2, theta ~= 54.7356 deg — the classic result.
        b, n = 300.0, 3.0
        def volume(theta):
            length, diameter = mckibben_geometry(b, n, theta)
            return math.pi * (diameter / 2) ** 2 * length
        theta_star = math.degrees(math.atan(math.sqrt(2)))
        self.assertGreater(volume(theta_star), volume(theta_star - 10))
        self.assertGreater(volume(theta_star), volume(theta_star + 10))

    def test_mckibben_length_falls_as_angle_rises(self):
        # L = b cos(theta): as a muscle pressurises and its braid angle
        # rises toward the zero-force angle, its length contracts.
        length_50, _ = mckibben_geometry(300.0, 3.0, 50.0)
        length_30, _ = mckibben_geometry(300.0, 3.0, 30.0)
        self.assertLess(length_50, length_30)


class TestCentrelineAndJamming(unittest.TestCase):
    """Validation-doc follow-ups R1/R2/R4 (docs/braid-geometry-validation.md).

    Expected numbers are computed here from the published relations, not
    copied from the simulator: centreline diameter D_c = D + t, machine
    angle tan(theta) = rpm * pi * D_c / take-up, cover f = N w /
    (2 pi D_c cos theta), K = 1 - (1 - f)^2, picks = (N/2) tan(theta) /
    (pi D_c), D_min = N w / (2 pi cos theta).
    """

    def test_centreline_angle_matches_validation_doc(self):
        # Validation doc section 3.3: tube-sleeve at D + w = 11 mm gives
        # 47.73 deg (vs 45.00 deg at the bare 10 mm core).
        angle = angle_from_machine(12.0, 377.0, 10.0, yarn_thickness_mm=1.0)
        self.assertAlmostEqual(angle, math.degrees(math.atan(12.0 * math.pi * 11.0 / 377.0)),
                               places=6)
        self.assertAlmostEqual(angle, 47.73, delta=0.01)

    def test_centreline_cover_and_picks(self):
        # Same round-yarn case, evaluated independently of the simulator.
        theta = math.radians(math.degrees(math.atan(12.0 * math.pi * 11.0 / 377.0)))
        f = 16.0 * 1.0 / (2.0 * math.pi * 11.0 * math.cos(theta))
        k = 1.0 - (1.0 - f) ** 2
        picks = 8.0 * math.tan(theta) / (math.pi * 11.0)
        result = simulate(spec_from_dict(dict(
            BASE,
            name="round-yarn",
            yarn={"material": "PET", "width_mm": 1.0, "thickness_mm": 1.0,
                  "linear_density_tex": 110.0},
            machine={"carrier_rpm": 12.0, "takeup_mm_per_min": 377.0},
        )))
        self.assertAlmostEqual(result.braid_angle_deg, 47.73, delta=0.01)
        self.assertAlmostEqual(result.cover_factor, k, places=6)
        self.assertAlmostEqual(result.cover_factor, 0.570, delta=0.001)
        self.assertAlmostEqual(result.picks_per_mm, picks, places=6)
        self.assertAlmostEqual(result.picks_per_mm, 0.2547, delta=0.0005)
        self.assertFalse(result.jammed)
        self.assertAlmostEqual(result.centreline_diameter_mm, 11.0)
        self.assertAlmostEqual(result.outer_diameter_mm, 12.0)

    def test_jamming_reported_not_hidden(self):
        # Validation doc section 4.1: N = 48, D = 10 mm, w = 1.0 mm at
        # 45 deg is jammed (uncapped f = 1.080) and needs D_min = 10.8 mm.
        result = cover_factor(48, 1.0, 10.0, 45.0)
        self.assertTrue(result.jammed)
        self.assertAlmostEqual(result.per_direction_uncapped, 1.080, delta=0.001)
        self.assertEqual(result.per_direction, 1.0)
        self.assertEqual(result.total, 1.0)
        self.assertAlmostEqual(result.min_core_diameter_mm, 10.8, delta=0.05)
        self.assertIn("JAMMED", simulate(spec_from_dict(dict(
            BASE, carriers=48,
            target={"braid_angle_deg": 45.0, "length_mm": 100.0},
        ))).summary())

    def test_min_core_diameter_formula(self):
        # D_min = N w / (2 pi cos theta); the N = 48 row of the validation
        # sweep needs 10.8 mm, the N = 16 tube-sleeve needs 3.6 mm.
        from braid.geometry import min_core_diameter_mm
        self.assertAlmostEqual(min_core_diameter_mm(48, 1.0, 45.0), 10.8, delta=0.05)
        self.assertAlmostEqual(min_core_diameter_mm(16, 1.0, 45.0), 3.6, delta=0.05)

    def test_no_thickness_falls_back_to_bare_core(self):
        # Pre-2026-11-29 examples carry no thickness_mm: their numbers
        # must reproduce exactly (validation doc section 3 simulator column).
        result = simulate(load_spec(EXAMPLES / "tube-sleeve.braid.json"))
        self.assertAlmostEqual(result.braid_angle_deg, 45.0, places=2)
        self.assertAlmostEqual(result.cover_factor, 0.591, delta=0.001)
        self.assertAlmostEqual(result.picks_per_mm, 0.255, delta=0.001)
        self.assertEqual(result.centreline_diameter_mm, 10.0)
        self.assertIsNone(result.outer_diameter_mm)
        self.assertFalse(result.jammed)

    def test_outer_diameter_none_without_thickness(self):
        result = simulate(spec_from_dict(BASE))
        self.assertIsNone(result.outer_diameter_mm)

    def test_thickness_loader_accepts_and_rejects(self):
        spec = spec_from_dict(dict(BASE, yarn={"material": "PET", "width_mm": 1.0,
                                               "thickness_mm": 0.25}))
        self.assertEqual(spec.yarn.thickness_mm, 0.25)
        with self.assertRaises(SpecError):
            spec_from_dict(dict(BASE, yarn={"material": "PET", "width_mm": 1.0,
                                            "thickness_mm": 0.0}))
        with self.assertRaises(SpecError):
            spec_from_dict(dict(BASE, yarn={"material": "PET", "width_mm": 1.0,
                                            "thickness_mm": -1.0}))


if __name__ == "__main__":
    unittest.main()
