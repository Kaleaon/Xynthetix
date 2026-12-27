"""Tests for the knee-extensor actuator model (actuators/knee.py).

Every expected value is the number printed in
docs/knee-extensor-problem.md, recomputed here from the inputs in
that note (not copied from the model), so a regression in the model
shows up as a test failure against the doc. The derived-findings
tests pin arithmetic the model adds on top of the note; their
assumptions are stated in docs/knee-extensor-model.md.

Run: python -m unittest discover -s tests -v   (from the repo root)
"""

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from actuators import (
    dea_units,
    electric_units,
    hasel_electrode_area_cm2,
    hasel_units,
    hydraulic_force_n,
    joint_torque_nm,
    lever_penalty,
    max_body_mass_kg,
    mckibben_derated_force_n,
    mckibben_units,
    rest_length_mm,
    sma_wires,
    summary_table,
    tcp_fibre_area_mm2,
    tcp_fibre_mass_kg,
    tendon_excursion_mm,
    tendon_force_n,
    units_needed,
)

ARM = 46.0  # mm, measured moment arm (note section 1)


class TestDemand(unittest.TestCase):
    def test_reference_table_at_46mm(self):
        # Note section 1 table, 46 mm column.
        for torque, force in [(116, 2522), (150, 3261), (200, 4348),
                              (300, 6522), (350, 7609)]:
            self.assertAlmostEqual(tendon_force_n(torque, ARM), force, delta=1)

    def test_reference_table_at_40mm(self):
        for torque, force in [(116, 2900), (150, 3750), (200, 5000),
                              (300, 7500), (350, 8750)]:
            self.assertAlmostEqual(tendon_force_n(torque, 40.0), force, delta=1)

    def test_excursion(self):
        # 0.046 m x 2.094 rad ~ 96 mm.
        self.assertAlmostEqual(tendon_excursion_mm(ARM, 120.0), 96.3, delta=0.5)

    def test_torque_force_roundtrip(self):
        self.assertAlmostEqual(joint_torque_nm(tendon_force_n(200.0)), 200.0)

    def test_stroke_filter_rest_lengths(self):
        # Note section 2 table (computed there from the rounded
        # 96 mm excursion; the model uses 96.3 mm, hence delta).
        for strain, length in [(0.25, 384), (0.21, 457), (0.11, 873),
                               (0.10, 960), (0.04, 2400)]:
            self.assertAlmostEqual(rest_length_mm(strain), length, delta=10)


class TestElectric(unittest.TestCase):
    def test_peak_units_and_mass(self):
        # 4x AK10-9 at 53 Nm peak = 212 Nm for 3.76 kg.
        self.assertEqual(electric_units(200.0, peak=True), 4)
        self.assertAlmostEqual(4 * 0.940, 3.76)

    def test_rated_units_and_mass(self):
        # 12x at 18 Nm rated = 11.3 kg.
        self.assertEqual(electric_units(200.0, peak=False), 12)
        self.assertAlmostEqual(12 * 0.940, 11.3, delta=0.05)


class TestHydraulic(unittest.TestCase):
    def test_25mm_bore(self):
        # 491 mm^2; 10,308 N at 210 bar -> 474 Nm; 226 Nm at 100 bar.
        self.assertAlmostEqual(hydraulic_force_n(25, 210), 10308, delta=2)
        self.assertAlmostEqual(joint_torque_nm(hydraulic_force_n(25, 210)), 474, delta=1)
        self.assertAlmostEqual(joint_torque_nm(hydraulic_force_n(25, 100)), 226, delta=1)

    def test_32mm_bore(self):
        self.assertAlmostEqual(joint_torque_nm(hydraulic_force_n(32, 210)), 777, delta=1)


class TestMcKibben(unittest.TestCase):
    def test_dmsp40(self):
        # One DMSP-40 = 6,000 N -> 276 Nm; ~136 g per 400 mm.
        self.assertEqual(mckibben_units(40), 1)
        self.assertAlmostEqual(joint_torque_nm(6000.0), 276, delta=1)
        self.assertAlmostEqual(0.340 * 0.400 * 1000, 136, delta=1)

    def test_dmsp20_and_10(self):
        # Three DMSP-20s (207 Nm) or seven DMSP-10s (203 Nm).
        self.assertEqual(mckibben_units(20), 3)
        self.assertAlmostEqual(joint_torque_nm(3 * 1500.0), 207, delta=1)
        self.assertEqual(mckibben_units(10), 7)
        self.assertAlmostEqual(joint_torque_nm(7 * 630.0), 203, delta=1)


class TestHasel(unittest.TestCase):
    def test_units(self):
        # 172 triple-stacks for 4,348 N at 25.3 N.
        self.assertEqual(hasel_units(), 172)

    def test_electrode_area(self):
        # 0.3 MPa needs 145 cm^2 for the reference force.
        self.assertAlmostEqual(hasel_electrode_area_cm2(), 145, delta=1)


class TestDea(unittest.TestCase):
    def test_counts(self):
        # 50 at the 87 N record; 66 at Hau's 66 N; 133 commercial.
        self.assertEqual(dea_units(87.0), 50)
        self.assertEqual(dea_units(66.0), 66)
        self.assertEqual(dea_units(32.82), 133)


class TestTcp(unittest.TestCase):
    def test_fibre_area_and_diameter(self):
        # 198 mm^2 at 22 MPa, ~16 mm diameter solid bundle.
        area = tcp_fibre_area_mm2()
        self.assertAlmostEqual(area, 198, delta=1)
        self.assertAlmostEqual(2 * math.sqrt(area / math.pi), 16, delta=0.5)

    def test_fibre_mass(self):
        # 2.48 kJ/kg specific work -> 81 g for 200 J.
        self.assertAlmostEqual(tcp_fibre_mass_kg(200.0) * 1000, 81, delta=1)


class TestSma(unittest.TestCase):
    def test_wires_current_power(self):
        # 125 wires, 500 A total, ~20.6 kW peak Joule heat.
        self.assertEqual(sma_wires(), 125)
        self.assertEqual(125 * 4, 500)
        self.assertAlmostEqual(125 * 164.8 / 1000, 20.6, delta=0.1)


class TestSummaryTable(unittest.TestCase):
    def test_counts_match_note_section_4(self):
        rows = {r.name: r.units for r in summary_table()}
        self.assertEqual(rows["Electric (AK10-9 peak)"], "4")
        self.assertEqual(rows["McKibben DMSP-40"], "1")
        self.assertEqual(rows["McKibben DMSP-20"], "3")
        self.assertEqual(rows["HASEL (Peano triple-stack)"], "172")
        self.assertEqual(rows["DEA (87 N record)"], "50")
        self.assertEqual(rows["DEA (commercial stack)"], "133")
        self.assertEqual(rows["SMA (500 um Flexinol)"], "125 wires")


class TestDerivedFindings(unittest.TestCase):
    """Arithmetic beyond the note, on the note's own inputs."""

    def test_flexed_moment_arm(self):
        # MRI arm at 60 deg is 36.2 mm: force rises 27% over 46 mm.
        force = tendon_force_n(200.0, 36.2)
        self.assertAlmostEqual(force, 5525, delta=2)
        self.assertAlmostEqual(force / tendon_force_n(200.0, ARM), 1.27, delta=0.01)
        self.assertEqual(dea_units(87.0, moment_arm_mm=36.2), 64)
        self.assertEqual(hasel_units(moment_arm_mm=36.2), 219)
        self.assertEqual(sma_wires(moment_arm_mm=36.2), 158)
        # One DMSP-40 still passes, but its margin falls 38% -> 9%.
        self.assertEqual(mckibben_units(40, moment_arm_mm=36.2), 1)
        self.assertAlmostEqual(6000.0 / force - 1, 0.086, delta=0.005)

    def test_mckibben_measured_derating(self):
        # 235/630 = 37% measured/theoretical, applied to DMSP-40:
        # ~2,238 N = ~103 Nm, so the honest count is 2, not 1.
        self.assertAlmostEqual(mckibben_derated_force_n(40), 2238, delta=2)
        self.assertAlmostEqual(joint_torque_nm(mckibben_derated_force_n(40)), 103, delta=1)
        self.assertEqual(
            units_needed(tendon_force_n(200.0), mckibben_derated_force_n(40)), 2
        )

    def test_lever_penalty(self):
        # In a 400 mm package: DEA x2.19, HASEL x2.41, SMA x6.02;
        # McKibben fits directly (penalty 1.0). TCP is the borderline
        # case made exact: 21% of 400 mm is 84 mm of stroke against
        # 96 mm of excursion, a x1.15 penalty (x1.02 even at 450 mm).
        self.assertAlmostEqual(lever_penalty(0.11), 2.19, delta=0.01)
        self.assertAlmostEqual(lever_penalty(0.10), 2.41, delta=0.01)
        self.assertAlmostEqual(lever_penalty(0.04), 6.02, delta=0.01)
        self.assertEqual(lever_penalty(0.25), 1.0)
        self.assertAlmostEqual(lever_penalty(0.21), 1.15, delta=0.01)
        self.assertAlmostEqual(lever_penalty(0.21, 450.0), 1.02, delta=0.01)
        # Levered unit counts at the record forces.
        f = tendon_force_n(200.0)
        self.assertEqual(units_needed(f * lever_penalty(0.11), 87.0), 110)
        self.assertEqual(units_needed(f * lever_penalty(0.10), 25.3), 414)
        self.assertEqual(units_needed(f * lever_penalty(0.04), 35.0), 748)

    def test_body_mass_ceilings(self):
        # At 2.0 Nm/kg: 4x AK10-9 peak (212 Nm) caps at 106 kg;
        # one DMSP-40 (276 Nm) at 138 kg, 109 kg at the flexed arm.
        self.assertAlmostEqual(max_body_mass_kg(4 * 53.0), 106, delta=0.5)
        self.assertAlmostEqual(max_body_mass_kg(joint_torque_nm(6000.0)), 138, delta=0.5)
        self.assertAlmostEqual(
            max_body_mass_kg(joint_torque_nm(6000.0, 36.2)), 109, delta=0.5
        )


class TestInputValidation(unittest.TestCase):
    def test_rejects_nonpositive(self):
        with self.assertRaises(ValueError):
            tendon_force_n(200.0, 0.0)
        with self.assertRaises(ValueError):
            rest_length_mm(0.0)
        with self.assertRaises(ValueError):
            units_needed(100.0, 0.0)
        with self.assertRaises(ValueError):
            hydraulic_force_n(0.0, 210.0)
        with self.assertRaises(ValueError):
            lever_penalty(0.11, 0.0)


if __name__ == "__main__":
    unittest.main()
