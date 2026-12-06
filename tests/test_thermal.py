"""Tests for the power & thermal budget model (thermal/budget.py).

Every expected value is the number printed in docs/power-thermal-budget.md,
recomputed here from the formula in that note (not copied from the model),
so a regression in the model shows up as a test failure against the doc.

Run: python -m unittest discover -s tests -v   (from the repo root)
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from thermal import (
    battery_for_day,
    clo_heat_loss_w,
    dry_heat_loss_w,
    du_bois_area_m2,
    evaporative_water_kg_per_h,
    max_passive_rejection_w,
    pack_mass_kg,
    reference_body_budget,
    runtime_hours,
    series_pack_wh,
)

AREA = 1.9  # reference body, m^2 (note section 1.1)
H = 7.8     # combined coefficient, W/(m^2 K) (note section 1.2)


class TestSurfaceArea(unittest.TestCase):
    def test_du_bois_standard_person(self):
        # Note section 1.1: 70 kg, 1.73 m -> ~1.8 m^2.
        self.assertAlmostEqual(du_bois_area_m2(70.0, 1.73), 1.8, delta=0.05)

    def test_du_bois_reference_body(self):
        # Note section 1.1: 75 kg, 1.75 m -> ~1.9 m^2.
        self.assertAlmostEqual(du_bois_area_m2(75.0, 1.75), 1.9, delta=0.05)

    def test_du_bois_rejects_nonpositive(self):
        with self.assertRaises(ValueError):
            du_bois_area_m2(0.0, 1.75)
        with self.assertRaises(ValueError):
            du_bois_area_m2(75.0, -1.0)


class TestDryHeatLoss(unittest.TestCase):
    def test_bare_skin_36_21(self):
        # Note section 1.2 table: 7.8 x 1.9 x 15 = 222.3 -> ~222 W.
        self.assertAlmostEqual(dry_heat_loss_w(AREA, 36.0, 21.0), 7.8 * 1.9 * 15, places=6)
        self.assertAlmostEqual(dry_heat_loss_w(AREA, 36.0, 21.0), 222.0, delta=1.0)

    def test_bare_skin_35_24(self):
        # Note section 1.2 table: ~163 W.
        self.assertAlmostEqual(dry_heat_loss_w(AREA, 35.0, 24.0), 7.8 * 1.9 * 11, places=6)
        self.assertAlmostEqual(dry_heat_loss_w(AREA, 35.0, 24.0), 163.0, delta=1.0)

    def test_loss_scales_with_area_and_delta_t(self):
        self.assertAlmostEqual(dry_heat_loss_w(2 * AREA, 36.0, 21.0),
                               2 * dry_heat_loss_w(AREA, 36.0, 21.0), places=9)
        self.assertAlmostEqual(dry_heat_loss_w(AREA, 36.0, 21.0),
                               2 * dry_heat_loss_w(AREA, 28.5, 21.0), places=9)


class TestCloHeatLoss(unittest.TestCase):
    def test_one_clo_36_21(self):
        # Note section 1.2: R = 1/7.8 + 0.155 = 0.283, q = 1.9*15/0.283 -> ~101 W.
        expected = 1.9 * 15 / (1 / 7.8 + 0.155)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 36.0, 21.0, 1.0), expected, places=6)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 36.0, 21.0, 1.0), 101.0, delta=1.0)

    def test_two_clo_36_21(self):
        # Note section 1.2 table: ~65 W.
        expected = 1.9 * 15 / (1 / 7.8 + 2 * 0.155)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 36.0, 21.0, 2.0), expected, places=6)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 36.0, 21.0, 2.0), 65.0, delta=1.0)

    def test_one_clo_35_24(self):
        # Note section 1.2 table: ~74 W.
        expected = 1.9 * 11 / (1 / 7.8 + 0.155)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 35.0, 24.0, 1.0), expected, places=6)
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 35.0, 24.0, 1.0), 74.0, delta=1.0)

    def test_zero_clo_matches_bare(self):
        self.assertAlmostEqual(clo_heat_loss_w(AREA, 36.0, 21.0, 0.0),
                               dry_heat_loss_w(AREA, 36.0, 21.0), places=9)

    def test_first_clo_saves_most(self):
        # The note's section 1.4 says each clo is "worth roughly 50-60 W",
        # but the arithmetic says otherwise for the FIRST clo: bare 222.3 W
        # -> 100.6 W at 1 clo is a 121.7 W saving, while the second clo
        # (100.6 -> 65.0 W) saves only 35.6 W. The model doc records this
        # correction; the test pins the precise split.
        bare = dry_heat_loss_w(AREA, 36.0, 21.0)
        one_clo = clo_heat_loss_w(AREA, 36.0, 21.0, 1.0)
        two_clo = clo_heat_loss_w(AREA, 36.0, 21.0, 2.0)
        self.assertAlmostEqual(bare - one_clo, 121.7, delta=0.5)
        self.assertAlmostEqual(one_clo - two_clo, 35.6, delta=0.5)
        self.assertGreater(bare - one_clo, one_clo - two_clo)

    def test_negative_clo_rejected(self):
        with self.assertRaises(ValueError):
            clo_heat_loss_w(AREA, 36.0, 21.0, -0.5)


class TestPassiveRejection(unittest.TestCase):
    def test_rejection_at_21c_room(self):
        # Note section 3.2: 7.8 x 1.9 x (37-21) = 237.1 -> ~237 W.
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 21.0),
                               7.8 * 1.9 * 16, places=6)
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 21.0), 237.0, delta=1.0)

    def test_rejection_at_30c_room(self):
        # Note section 3.2: ~104 W.
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 30.0),
                               7.8 * 1.9 * 7, places=6)
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 30.0), 104.0, delta=1.0)

    def test_rejection_at_35c_room(self):
        # Note section 3.2: ~30 W — a warm day nearly defeats passive rejection.
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 35.0),
                               7.8 * 1.9 * 2, places=6)
        self.assertAlmostEqual(max_passive_rejection_w(AREA, 37.0, 35.0), 30.0, delta=1.0)

    def test_hot_room_goes_negative(self):
        # Room hotter than the skin limit: passive rejection is impossible.
        self.assertLess(max_passive_rejection_w(AREA, 37.0, 40.0), 0.0)


class TestEvaporativeCooling(unittest.TestCase):
    def test_100w_costs_016_kg_per_h(self):
        # Note section 3.3: 100 x 3600 / 2.257e6 = 0.1595 -> ~0.16 kg/h.
        self.assertAlmostEqual(evaporative_water_kg_per_h(100.0),
                               100.0 * 3600.0 / 2_257_000.0, places=6)
        self.assertAlmostEqual(evaporative_water_kg_per_h(100.0), 0.16, delta=0.005)

    def test_water_scales_linearly(self):
        self.assertAlmostEqual(evaporative_water_kg_per_h(200.0),
                               2 * evaporative_water_kg_per_h(100.0), places=9)


class TestBatteries(unittest.TestCase):
    def test_g1_pack_energy(self):
        # Note section 2.3: 13-series, 3.6 V, 9 Ah -> 421.2 Wh, ~420 Wh.
        self.assertAlmostEqual(series_pack_wh(13, 3.6, 9.0), 421.2, places=6)
        self.assertAlmostEqual(series_pack_wh(13, 3.6, 9.0), 420.0, delta=2.0)

    def test_pack_mass_planning_figure(self):
        # Note section 2.2: 1 kWh -> ~5.6 kg; 2.25 kWh -> ~12.5 kg at 180 Wh/kg.
        self.assertAlmostEqual(pack_mass_kg(1.0), 1000.0 / 180.0, places=6)
        self.assertAlmostEqual(pack_mass_kg(1.0), 5.6, delta=0.1)
        self.assertAlmostEqual(pack_mass_kg(2.25), 12.5, delta=0.1)

    def test_g1_implied_draw(self):
        # Note section 2.3: ~420 Wh over ~2 h -> ~210 W average.
        self.assertAlmostEqual(series_pack_wh(13, 3.6, 9.0) / 2.0, 210.0, delta=2.0)

    def test_figure_implied_draw(self):
        # Note section 2.3: 2.25 kWh over a 5 h target -> ~450 W average.
        self.assertAlmostEqual(2250.0 / 5.0, 450.0, places=6)


class TestRuntime(unittest.TestCase):
    def test_runtime_table_rows(self):
        # Note section 2.4, 80% usable: rows for the 0.42 / 1 / 2.25 kWh packs.
        for pack, usable_wh, draws in (
                (0.42, 336.0, {50: 6.7, 100: 3.4, 250: 1.3, 450: 0.75}),
                (1.0, 800.0, {50: 16.0, 100: 8.0, 250: 3.2, 450: 1.8}),
                (2.25, 1800.0, {50: 36.0, 100: 18.0, 250: 7.2, 450: 4.0})):
            for draw_w, hours in draws.items():
                self.assertAlmostEqual(runtime_hours(pack, draw_w), usable_wh / draw_w,
                                       places=6)
                self.assertAlmostEqual(runtime_hours(pack, draw_w), hours, delta=0.1)

    def test_runtime_rejects_bad_inputs(self):
        with self.assertRaises(ValueError):
            runtime_hours(1.0, 0.0)
        with self.assertRaises(ValueError):
            runtime_hours(1.0, 100.0, usable_fraction=0.0)
        with self.assertRaises(ValueError):
            runtime_hours(1.0, 100.0, usable_fraction=1.5)


class TestBatteryForDay(unittest.TestCase):
    def test_eight_hour_day_at_235w(self):
        # Note section 4: 8 h at 235 W -> 1.88 kWh usable, 2.35 kWh
        # nameplate, ~13 kg of battery at 180 Wh/kg.
        nameplate, mass = battery_for_day(235.0, 8.0)
        self.assertAlmostEqual(nameplate, 235.0 * 8.0 / 1000.0 / 0.8, places=6)
        self.assertAlmostEqual(nameplate, 2.35, delta=0.01)
        self.assertAlmostEqual(mass, 2.35 * 1000.0 / 180.0, places=6)
        self.assertAlmostEqual(mass, 13.0, delta=0.2)

    def test_ten_watts_is_half_a_kilo(self):
        # Note section 4: every 10 W shaved off an 8 h day is ~0.55 kg.
        _, mass_235 = battery_for_day(235.0, 8.0)
        _, mass_225 = battery_for_day(225.0, 8.0)
        self.assertAlmostEqual(mass_235 - mass_225, 0.55, delta=0.05)


class TestReferenceBudget(unittest.TestCase):
    def test_default_budget_reproduces_note(self):
        # Note section 4: gross heating ~100 W (1-clo case), net ~40 W
        # after 60 W recovered waste heat, total ~235 W, ~7.7 h runtime.
        # The model computes the gross line (100.6 W) instead of rounding
        # it to 100, so its total is 235.6 W and its runtime 7.6 h.
        budget = reference_body_budget()
        self.assertAlmostEqual(budget.skin_heating_gross_w, 101.0, delta=1.0)
        self.assertAlmostEqual(budget.skin_heating_net_w, 41.0, delta=1.0)
        self.assertAlmostEqual(budget.total_w, 235.0, delta=1.0)
        self.assertAlmostEqual(budget.runtime_h(), 7.7, delta=0.1)

    def test_budget_lines_add_up(self):
        budget = reference_body_budget()
        expected = (30.0 + 15.0 + 120.0 + budget.skin_heating_net_w + 10.0 + 20.0)
        self.assertAlmostEqual(budget.total_w, expected, places=9)

    def test_sleep_variant(self):
        # Note section 4: sleep/standby ~85 W total -> ~21 h on 1.8 kWh usable.
        self.assertAlmostEqual(runtime_hours(2.25, 85.0), 1800.0 / 85.0, places=6)
        self.assertAlmostEqual(runtime_hours(2.25, 85.0), 21.0, delta=0.5)

    def test_hard_work_variant(self):
        # Note section 4: 450 W total -> 4 h on the 2.25 kWh pack.
        self.assertAlmostEqual(runtime_hours(2.25, 450.0), 4.0, places=6)

    def test_bare_skin_raises_the_bill(self):
        # Bare skin (0 clo) costs ~222 W gross vs ~101 W at 1 clo: the
        # budget total must rise by roughly the ~121 W difference.
        bare = reference_body_budget(clo=0.0)
        covered = reference_body_budget(clo=1.0)
        self.assertAlmostEqual(bare.total_w - covered.total_w,
                               dry_heat_loss_w(AREA, 36.0, 21.0)
                               - clo_heat_loss_w(AREA, 36.0, 21.0, 1.0),
                               places=6)
        self.assertGreater(bare.total_w - covered.total_w, 100.0)

    def test_summary_mentions_total_and_runtime(self):
        summary = reference_body_budget().summary()
        self.assertIn("TOTAL", summary)
        self.assertIn("7.6 h", summary)


if __name__ == "__main__":
    unittest.main()
