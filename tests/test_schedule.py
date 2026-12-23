"""Tests for the carrier schedule emitter (schedule v1).

Pins the worked example of docs/carrier-schedule-design.md sections 3.2
and 4.3: the three-segment round-yarn tube sleeve at a constant 12 rpm
carrier orbit, and the validation rules V1-V10 of its section 5.

Run: python -m unittest discover -s tests -v   (from the repo root)
"""

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from braid.schedule import (
    ScheduleError, Segment, angle_from_speeds, build_schedule,
    carrier_orbit_rpm, horn_gear_rpm, lay_length_mm, load_profile,
    picks_per_min, profile_from_dict, takeup_for_angle, validate_schedule,
    write_schedule,
)
from braid.spec import spec_from_dict

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
PROFILE_PATH = ROOT / "machines" / "diy-8gear-ring.json"
GOLDEN_PATH = EXAMPLES / "round-yarn-tube-sleeve.schedule.json"
SPEC_PATH = EXAMPLES / "round-yarn-tube-sleeve.braid.json"
GENERATED_UTC = "2026-12-23T00:00:00Z"

SEGMENTS = [
    Segment(200.0, 35.0, "lead-in, open braid"),
    Segment(600.0, 45.0, "main body"),
    Segment(200.0, 55.0, "close, dense end"),
]


def worked_schedule():
    from braid import load_spec
    spec = load_spec(SPEC_PATH)
    profile = load_profile(PROFILE_PATH)
    return build_schedule(
        spec, profile, SEGMENTS,
        spec_file="examples/round-yarn-tube-sleeve.braid.json",
        spec_sha256=hashlib.sha256(SPEC_PATH.read_bytes()).hexdigest(),
        profile_file="machines/diy-8gear-ring.json",
        generated_utc=GENERATED_UTC,
    )


def failures(doc, rule=None):
    return [f for f in validate_schedule(doc)
            if f.severity == "fail" and (rule is None or f.rule == rule)]


def warnings(doc, rule=None):
    return [f for f in validate_schedule(doc)
            if f.severity == "warn" and (rule is None or f.rule == rule)]


class TestHelpers(unittest.TestCase):
    def test_takeup_numbers_from_design_note(self):
        # Section 3.2/4.3: D_c = 11 mm, 12 rpm orbit.
        self.assertAlmostEqual(takeup_for_angle(12.0, 11.0, 45.0), 414.7, places=1)
        self.assertAlmostEqual(takeup_for_angle(12.0, 11.0, 35.0), 592.2, places=1)
        self.assertAlmostEqual(takeup_for_angle(12.0, 11.0, 55.0), 290.4, places=1)

    def test_filed_point_deposits_47_7_not_45(self):
        # The mismatch V8 exists to catch (design note section 3.2).
        self.assertAlmostEqual(angle_from_speeds(12.0, 377.0, 11.0), 47.7, places=1)

    def test_lay_length(self):
        self.assertAlmostEqual(lay_length_mm(592.2, 12.0), 49.4, places=1)
        self.assertAlmostEqual(lay_length_mm(414.7, 12.0), 34.6, places=1)
        self.assertAlmostEqual(lay_length_mm(290.4, 12.0), 24.2, places=1)

    def test_picks_per_min_independent_of_angle(self):
        # R3 identity: (N/2) * orbit rpm at every angle.
        for angle in (35.0, 45.0, 55.0):
            takeup = takeup_for_angle(12.0, 11.0, angle)
            picks_per_mm = 8 * (12.0 * 3.141592653589793 * 11.0 / takeup) / (
                3.141592653589793 * 11.0)
            self.assertAlmostEqual(picks_per_mm * takeup, 96.0, places=6)
        self.assertEqual(picks_per_min(16, 12.0), 96.0)

    def test_horn_gear_ratio_and_mmbt_crosscheck(self):
        self.assertEqual(horn_gear_rpm(12.0, 8), 48.0)
        # MMBT: 300 horn-gear rpm -> 600 peaks/min at 16 carriers implies
        # 75 rpm orbit on an 8-gear ring (design note section 3.3).
        self.assertEqual(carrier_orbit_rpm(300.0, 8), 75.0)
        self.assertEqual(picks_per_min(16, 75.0), 600.0)


class TestProfileLoader(unittest.TestCase):
    def test_shipped_profile_validates(self):
        profile = load_profile(PROFILE_PATH)
        self.assertEqual(profile.horn_gears, 8)
        self.assertEqual(profile.carrier_capacity, 16)
        self.assertEqual(profile.orbit_rpm_per_horn_gear_rpm, 0.25)
        self.assertIsNone(profile.tension_target_cN)

    def test_missing_gear_count_rejected(self):
        with self.assertRaises(ScheduleError):
            profile_from_dict({"name": "no gears"})

    def test_unknown_field_rejected(self):
        with self.assertRaises(ScheduleError):
            profile_from_dict({"name": "x", "horn_gears": 8, "bogus": 1})

    def test_unknown_occupancy_rejected(self):
        with self.assertRaises(ScheduleError):
            profile_from_dict({"name": "x", "horn_gears": 8, "occupancy": "3F1E"})


class TestWorkedExample(unittest.TestCase):
    def test_three_segment_table(self):
        doc = worked_schedule()
        expected = [  # takeup, lay, duration, cover K, picks/mm (section 4.3)
            (592.2, 49.4, 0.34, 0.485, 0.1621),
            (414.7, 34.6, 1.45, 0.548, 0.2315),
            (290.4, 24.2, 0.69, 0.644, 0.3306),
        ]
        for seg, (takeup, lay, duration, cover, picks) in zip(doc["segments"], expected):
            self.assertAlmostEqual(seg["takeup_mm_per_min"], takeup, places=1)
            self.assertAlmostEqual(seg["lay_length_mm"], lay, places=1)
            self.assertAlmostEqual(seg["duration_min"], duration, places=2)
            self.assertAlmostEqual(seg["expected_cover_K"], cover, places=3)
            self.assertAlmostEqual(seg["expected_picks_per_mm"], picks, places=4)
            self.assertEqual(seg["carrier_orbit_rpm"], 12.0)
            self.assertEqual(seg["horn_gear_rpm"], 48.0)
            self.assertEqual(seg["picks_per_min"], 96.0)

    def test_totals(self):
        job = worked_schedule()["job"]
        self.assertEqual(job["total_length_mm"], 1000.0)
        self.assertAlmostEqual(job["total_duration_min"], 2.47, places=2)
        self.assertAlmostEqual(job["total_yarn_m"], 23.1, places=1)
        # Design note sums segment-rounded 244 + 849 + 349 = 1,442 mm;
        # unrounded arithmetic gives 1,441.4 mm.
        self.assertAlmostEqual(job["yarn_per_carrier_m"], 1.441, places=3)
        self.assertEqual(job["total_picks"], 237)

    def test_passes_with_declared_warnings_only(self):
        doc = worked_schedule()
        self.assertTrue(doc["validation"]["passed"])
        self.assertEqual(doc["validation"]["failures"], [])
        # Placeholder limits, unknown bobbin capacity, uncalibrated
        # transition allowance: warned, never silently assumed.
        warned_rules = {w.split(" ")[0] for w in doc["validation"]["warnings"]}
        self.assertEqual(warned_rules, {"V4", "V5", "V6"})

    def test_golden_file_matches(self):
        golden = json.loads(GOLDEN_PATH.read_text(encoding="utf-8"))
        self.assertEqual(worked_schedule(), golden)

    def test_single_segment_minimal_form(self):
        from braid import load_spec
        doc = build_schedule(load_spec(SPEC_PATH), load_profile(PROFILE_PATH),
                             [Segment(1000.0, 45.0, "main body")],
                             generated_utc=GENERATED_UTC)
        self.assertAlmostEqual(doc["segments"][0]["takeup_mm_per_min"], 414.7, places=1)
        self.assertAlmostEqual(doc["job"]["total_duration_min"], 2.41, places=2)
        self.assertAlmostEqual(doc["job"]["total_yarn_m"], 22.6, places=1)
        self.assertTrue(doc["validation"]["passed"])


class TestValidationRules(unittest.TestCase):
    def test_v8_catches_filed_speed_mismatch(self):
        doc = worked_schedule()
        doc["segments"][1]["takeup_mm_per_min"] = 377.0  # deposits 47.7, claims 45
        self.assertTrue(failures(doc, "V8"))

    def test_v2_jammed_spec_refused(self):
        # Validation doc's N=48 row: f = 1.080, D_min = 10.8 mm on a 10 mm
        # core. That row predates the centreline convention, so no
        # thickness_mm here -- with 1.0 mm thickness the yarn path moves
        # to 11 mm and f drops to 0.982, which is not jammed.
        spec = spec_from_dict({
            "spec_version": 0, "name": "jammed", "carriers": 48,
            "yarn": {"material": "PET", "width_mm": 1.0},
            "core": {"diameter_mm": 10.0},
            "target": {"braid_angle_deg": 45.0, "length_mm": 1000.0},
            "machine": {"carrier_rpm": 12.0},
        })
        profile = profile_from_dict({"name": "big ring", "horn_gears": 24})
        doc = build_schedule(spec, profile, [Segment(1000.0, 45.0)])
        self.assertFalse(doc["validation"]["passed"])
        self.assertTrue(failures(doc, "V2"))
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ScheduleError):
                write_schedule(doc, Path(tmp) / "jammed.schedule.json")
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_v3_carriers_must_fit_deck(self):
        doc = worked_schedule()
        doc["job"]["carriers"] = 24
        self.assertTrue(failures(doc, "V3"))

    def test_v4_limits_enforced(self):
        doc = worked_schedule()
        doc["segments"][0]["carrier_orbit_rpm"] = 120.0
        doc["segments"][0]["takeup_mm_per_min"] = takeup_for_angle(120.0, 11.0, 35.0)
        self.assertTrue(failures(doc, "V4"))

    def test_v6_short_segment_warns(self):
        from braid import load_spec
        doc = build_schedule(
            load_spec(SPEC_PATH), load_profile(PROFILE_PATH),
            [Segment(960.0, 45.0), Segment(40.0, 55.0)],
            generated_utc=GENERATED_UTC)
        self.assertTrue(doc["validation"]["passed"])
        self.assertTrue(any("S2" in str(w) for w in warnings(doc, "V6")))

    def test_v7_unlabelled_angle_fails(self):
        doc = worked_schedule()
        del doc["angle_convention"]
        self.assertTrue(failures(doc, "V7"))
        doc = worked_schedule()
        doc["segments"][0]["angle_convention"] = "from_circumference_deg"
        self.assertTrue(failures(doc, "V7"))

    def test_v9_length_mismatch_fails(self):
        from braid import load_spec
        doc = build_schedule(load_spec(SPEC_PATH), load_profile(PROFILE_PATH),
                             [Segment(900.0, 45.0)], generated_utc=GENERATED_UTC)
        self.assertTrue(failures(doc, "V9"))

    def test_v10_reverse_on_non_reversing_profile_fails(self):
        doc = worked_schedule()
        doc["events"].append({"at": "segment:S2", "action": "reverse"})
        self.assertTrue(failures(doc, "V10"))

    def test_v1_practical_band_warns(self):
        doc = copy.deepcopy(worked_schedule())
        doc["segments"][0]["target_angle_deg"] = 75.0
        doc["segments"][0]["takeup_mm_per_min"] = takeup_for_angle(12.0, 11.0, 75.0)
        self.assertTrue(warnings(doc, "V1"))
        self.assertFalse(failures(doc, "V1"))


class TestWriteSchedule(unittest.TestCase):
    def test_write_round_trip(self):
        doc = worked_schedule()
        with tempfile.TemporaryDirectory() as tmp:
            path = write_schedule(doc, Path(tmp) / "out.schedule.json")
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), doc)


if __name__ == "__main__":
    unittest.main()
