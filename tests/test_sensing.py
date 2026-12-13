"""Tests for the tendon force sensing model (sensing/tendon.py).

Each test pins a number from docs/tendon-force-sensing.md, recomputed
here from the formula the note states, or one of the three derived
findings in docs/tendon-force-sensing-model.md (labelled as such).
"""

import math
import unittest

from sensing import tendon as t


class DesignPointsTest(unittest.TestCase):
    def test_knee_peak_from_torque(self):
        # Note section 2: 200 Nm at 46 mm is 4,348 N.
        self.assertAlmostEqual(t.tension_from_torque_n(200.0, 0.046), 4348.0, delta=1.0)

    def test_near_maximal_saturates(self):
        # Note section 2: 300 Nm needs 6,522 N, past the 6,000 N FS.
        self.assertAlmostEqual(t.tension_from_torque_n(300.0, 0.046), 6522.0, delta=1.0)
        self.assertGreater(t.tension_from_torque_n(300.0, 0.046), t.KNEE_FS_N)

    def test_resolution_and_accuracy_as_torque(self):
        # Note section 2: 6 N is 0.28 Nm; +/-30 N is +/-1.4 Nm at 46 mm.
        self.assertAlmostEqual(t.torque_from_tension_nm(6.0, 0.046), 0.28, delta=0.01)
        self.assertAlmostEqual(t.torque_from_tension_nm(30.0, 0.046), 1.4, delta=0.05)

    def test_knee_headroom(self):
        # Note section 2: 6,000 N FS covers the peak with 38% headroom.
        self.assertAlmostEqual(t.headroom_fraction(4348.0, 6000.0), 0.38, delta=0.01)

    def test_tll_utilisation_and_overload(self):
        # Note section 7.2: 4,348 N is 49% of 8,896 N; 150% is 13,344 N.
        self.assertAlmostEqual(t.utilisation(4348.0, 8896.0), 0.49, delta=0.01)
        self.assertAlmostEqual(t.overload_capacity_n(8896.0, 1.5), 13344.0, delta=1.0)

    def test_safety_trip_torque(self):
        # Note section 7.2: a 7,500 N trip is the ~350 Nm equivalent.
        self.assertAlmostEqual(t.torque_from_tension_nm(7500.0, 0.046), 345.0, delta=1.0)


class CapstanTest(unittest.TestCase):
    def test_note_table(self):
        # Note section 4 table, all twelve entries.
        expected = {
            0.05: (0.924, 0.855, 0.730),
            0.10: (0.855, 0.730, 0.533),
            0.20: (0.730, 0.533, 0.285),
            0.30: (0.624, 0.390, 0.152),
        }
        wraps = (math.pi / 2, math.pi, 2 * math.pi)
        for mu, row in expected.items():
            for wrap, want in zip(wraps, row):
                self.assertAlmostEqual(t.capstan_transmission(mu, wrap), want, delta=0.001)

    def test_distal_and_proximal_are_inverses(self):
        distal = t.distal_tension_n(100.0, 0.1, math.pi)
        self.assertAlmostEqual(t.proximal_tension_required_n(distal, 0.1, math.pi), 100.0)

    def test_proximal_full_scale_trap(self):
        # Derived: delivering the knee peak through mu=0.1, wrap=pi
        # routing needs ~5,953 N proximally, ~99% of the 6,000 N FS;
        # mu=0.2 needs ~8,150 N, past FS and near the 9,000 N overload.
        prox = t.proximal_tension_required_n(t.KNEE_PEAK_N, 0.10, math.pi)
        self.assertAlmostEqual(prox, 5953.0, delta=2.0)
        self.assertAlmostEqual(t.utilisation(prox, t.KNEE_FS_N), 0.99, delta=0.01)
        prox2 = t.proximal_tension_required_n(t.KNEE_PEAK_N, 0.20, math.pi)
        self.assertAlmostEqual(prox2, 8150.0, delta=2.0)
        self.assertGreater(prox2, t.KNEE_FS_N)
        self.assertLess(prox2, t.KNEE_OVERLOAD_N)

    def test_proximal_trap_at_finger_scale(self):
        # Derived: 50 N delivered at a finger joint is ~68 N proximal
        # at mu=0.1, wrap=pi -- past the 50 N FS, inside 150 N overload.
        prox = t.proximal_tension_required_n(50.0, 0.10, math.pi)
        self.assertAlmostEqual(prox, 68.5, delta=0.5)
        self.assertGreater(prox, t.FINGER_FS_N)
        self.assertLess(prox, t.FINGER_OVERLOAD_N)

    def test_hysteresis_band(self):
        # Derived from note section 4's two sliding limits.
        low, high, factor = t.hysteresis_band(0.10, math.pi)
        self.assertAlmostEqual(low, 0.730, delta=0.001)
        self.assertAlmostEqual(high, 1.369, delta=0.001)
        self.assertAlmostEqual(factor, 1.87, delta=0.01)
        _, _, factor2 = t.hysteresis_band(0.20, 2 * math.pi)
        self.assertAlmostEqual(factor2, 12.3, delta=0.1)

    def test_identify_mu_theta_round_trip(self):
        distal = t.distal_tension_n(100.0, 0.1, math.pi)
        self.assertAlmostEqual(t.identify_mu_theta(100.0, distal), 0.1 * math.pi, places=9)

    def test_identification_uncertainty_needs_load(self):
        # Derived: +/-0.25 N accuracy gives mu*theta uncertainty
        # ~0.0085 near finger full scale, ~0.085 at a tenth of it.
        near = t.identify_mu_theta_uncertainty(50.0, 36.52, 0.25, 0.25)
        low = t.identify_mu_theta_uncertainty(5.0, 3.652, 0.25, 0.25)
        self.assertAlmostEqual(near, 0.0085, delta=0.0005)
        self.assertAlmostEqual(low, 0.085, delta=0.005)
        self.assertAlmostEqual(low / near, 10.0, delta=0.1)


class SeriesElasticTest(unittest.TestCase):
    def test_note_table(self):
        # Note section 5.2: (force, spring, deflection mm, resolution N
        # with 10 um displacement sensing).
        rows = [
            (50.0, 50e3, 1.0, 0.5),
            (50.0, 10e3, 5.0, 0.1),
            (4348.0, 2.17e6, 2.0, 21.7),
            (4348.0, 0.87e6, 5.0, 8.7),
        ]
        for force, k, mm, res in rows:
            self.assertAlmostEqual(t.sea_deflection_m(force, k) * 1000, mm, delta=0.05)
            self.assertAlmostEqual(t.sea_resolution_n(k, 10e-6), res, delta=0.05)

    def test_spring_for_resolution_target(self):
        # Derived: the section 2 targets with 10 um readout need
        # k <= 5 kN/m at the finger (10 mm at 50 N) and k <= 0.60 MN/m
        # at the knee (7.2 mm at 4,348 N).
        k_finger = t.sea_spring_for_resolution_n_per_m(0.05, 10e-6)
        self.assertAlmostEqual(k_finger, 5000.0, delta=1.0)
        self.assertAlmostEqual(t.sea_deflection_m(50.0, k_finger) * 1000, 10.0, delta=0.1)
        k_knee = t.sea_spring_for_resolution_n_per_m(6.0, 10e-6)
        self.assertAlmostEqual(k_knee, 600000.0, delta=100.0)
        self.assertAlmostEqual(t.sea_deflection_m(4348.0, k_knee) * 1000, 7.2, delta=0.1)

    def test_displacement_resolution_needed(self):
        # Derived inverse: the note's springs need 1 um (finger,
        # 50 kN/m) and 2.8 um (knee, 2.17 MN/m) readout for target.
        self.assertAlmostEqual(
            t.sea_displacement_resolution_needed_m(0.05, 50e3) * 1e6, 1.0, delta=0.05)
        self.assertAlmostEqual(
            t.sea_displacement_resolution_needed_m(6.0, 2.17e6) * 1e6, 2.8, delta=0.1)


class CantileverTest(unittest.TestCase):
    def test_finger_flexure(self):
        # Note section 5.3: aluminium 20x10x2 mm at 50 N gives
        # 2,092 microstrain and 0.28 mm tip deflection.
        r = t.cantilever(50.0, 0.020, 0.010, 0.002, 71.7e9)
        self.assertAlmostEqual(r.surface_microstrain, 2092.0, delta=2.0)
        self.assertAlmostEqual(r.tip_deflection_m * 1000, 0.28, delta=0.01)

    def test_finger_flexure_stress(self):
        # Derived: 150 MPa at full scale, 450 MPa at the 3x overload
        # point -- the stress an alloy choice must clear.
        fs = t.cantilever(50.0, 0.020, 0.010, 0.002, 71.7e9)
        overload = t.cantilever(150.0, 0.020, 0.010, 0.002, 71.7e9)
        self.assertAlmostEqual(fs.surface_stress_pa / 1e6, 150.0, delta=1.0)
        self.assertAlmostEqual(overload.surface_stress_pa / 1e6, 450.0, delta=2.0)

    def test_knee_flexure(self):
        # Note section 5.3: steel 50x30x15 mm at 6,000 N gives
        # 1,333 microstrain and 267 MPa; 1.5x overload is 400 MPa.
        r = t.cantilever(6000.0, 0.050, 0.030, 0.015, 200e9)
        self.assertAlmostEqual(r.surface_microstrain, 1333.0, delta=2.0)
        self.assertAlmostEqual(r.surface_stress_pa / 1e6, 267.0, delta=1.0)
        overload = t.cantilever(9000.0, 0.050, 0.030, 0.015, 200e9)
        self.assertAlmostEqual(overload.surface_stress_pa / 1e6, 400.0, delta=2.0)


class FbgTest(unittest.TestCase):
    def test_sensitivities(self):
        # Note section 5.4: 24 pm/N finger, 0.2 pm/N knee at
        # 1,000 microstrain full scale.
        self.assertAlmostEqual(t.fbg_sensitivity_pm_per_n(50.0), 24.0, delta=0.01)
        self.assertAlmostEqual(t.fbg_sensitivity_pm_per_n(6000.0), 0.2, delta=0.001)

    def test_resolution_and_stability_floor(self):
        # Note section 5.4: 1.5 pm resolves 0.063 N / 7.5 N;
        # 5 pm stability floors accuracy at 0.21 N / 25 N.
        self.assertAlmostEqual(t.fbg_resolution_n(1.5, 24.0), 0.063, delta=0.002)
        self.assertAlmostEqual(t.fbg_resolution_n(1.5, 0.2), 7.5, delta=0.05)
        self.assertAlmostEqual(t.fbg_resolution_n(5.0, 24.0), 0.21, delta=0.01)
        self.assertAlmostEqual(t.fbg_resolution_n(5.0, 0.2), 25.0, delta=0.1)

    def test_temperature_error(self):
        # Note section 5.4: 0.42 N/degC finger, 50 N/degC knee.
        self.assertAlmostEqual(t.fbg_temperature_error_n_per_c(24.0), 0.42, delta=0.01)
        self.assertAlmostEqual(t.fbg_temperature_error_n_per_c(0.2), 50.0, delta=0.1)

    def test_bare_fibre_stiffness(self):
        # Note section 5.4: EA ~ 884 N for a 125 um silica fibre.
        self.assertAlmostEqual(t.fibre_axial_stiffness_n(125e-6, 72e9), 884.0, delta=2.0)


class PulleyTest(unittest.TestCase):
    def test_axle_force(self):
        # Note section 5.7: 1.414T at 90 degrees, 2T at 180.
        self.assertAlmostEqual(t.pulley_axle_force_n(100.0, math.pi / 2), 141.4, delta=0.1)
        self.assertAlmostEqual(t.pulley_axle_force_n(100.0, math.pi), 200.0, delta=0.1)

    def test_three_pulley_scaling(self):
        # Small deflection angle scales force down: 2T sin(alpha).
        self.assertAlmostEqual(
            t.three_pulley_force_n(6000.0, math.radians(5)), 1046.0, delta=2.0)


class SamplingTest(unittest.TestCase):
    def test_loop_bandwidth_rule(self):
        # Note section 3.1: 500 Hz sampling for a 50 Hz loop;
        # 80 SPS supports ~8 Hz.
        self.assertAlmostEqual(t.max_loop_bandwidth_hz(500.0), 50.0)
        self.assertAlmostEqual(t.max_loop_bandwidth_hz(80.0), 8.0)

    def test_muxed_rate(self):
        # Note section 3.1: 4 kSPS over six channels is ~667 SPS each.
        self.assertAlmostEqual(t.muxed_sample_rate_hz(4000.0, 6), 667.0, delta=1.0)

    def test_body_data_rate(self):
        # Note section 3.4: 60 x 500 Hz x 16 bit = 480 kbit/s.
        self.assertAlmostEqual(t.body_data_rate_bps(60, 500.0, 16), 480000.0)


class ValidationTest(unittest.TestCase):
    def test_rejects_nonpositive(self):
        with self.assertRaises(ValueError):
            t.tension_from_torque_n(200.0, 0.0)
        with self.assertRaises(ValueError):
            t.capstan_transmission(-0.1, math.pi)
        with self.assertRaises(ValueError):
            t.identify_mu_theta(0.0, 10.0)
        with self.assertRaises(ValueError):
            t.cantilever(50.0, 0.020, 0.010, 0.0, 71.7e9)
        with self.assertRaises(ValueError):
            t.muxed_sample_rate_hz(4000.0, 0)


if __name__ == "__main__":
    unittest.main()
