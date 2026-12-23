"""Carrier / take-up schedule emitter for maypole braiders (schedule v1).

Implements the code stage of docs/carrier-schedule-design.md (2026-12-02):
given a ``.braid`` spec, a machine profile, and a list of angle segments,
emit the versioned JSON schedule a machine operator (or a future machine
controller) commands from, after running validation rules V1-V10 from
section 5 of that design note.

The schedule is a *derived* artifact, never a second source of truth: it
names the spec file and content hash it was generated from, states its
angle convention (degrees from the braid axis) in the header and on every
segment, and carries its validation results with it. A schedule that fails
validation is not written at all -- ``write_schedule`` raises and the
operator gets the failure list, not a file that looks valid.

Scope, per the design note section 6: constant circular core, single-layer
biaxial braid, open-loop speeds. No tension command (the field is present
and null until a machine in scope can sense or set tension), no per-carrier
control, no switch programs, no safety logic -- safety functions are
machine-side and a profile declares what the machine actually has.

Standard library only, like the rest of the package.

CLI:
    python -m braid.schedule <spec.braid.json> <profile.json> \
        --segment 200:35:"lead-in, open braid" \
        --segment 600:45:"main body" \
        --segment 200:55:"close, dense end" \
        [--carrier-rpm 12] [--out <file.schedule.json>]
"""

from __future__ import annotations

import hashlib
import json
import math
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .geometry import centreline_diameter_mm, cover_factor
from .spec import BraidSpec, SpecError, load_spec

SCHEDULE_VERSION = 1
ANGLE_CONVENTION = "from_braid_axis_deg"

# Occupancy pattern -> fraction of horn-gear slots carrying a carrier.
# 1F1E (one full, one empty) is the classic maypole loading.
OCCUPANCY_FRACTIONS = {"1F1E": 0.5, "2F2E": 0.5, "1F3E": 0.25}

# Practical braid-angle band (Long, via the design note section 5, V1).
# Outside it the emitter warns; outside (5, 85) it fails, matching the
# spec loader's range for the geometry model.
PRACTICAL_ANGLE_BAND_DEG = (20.0, 70.0)


class ScheduleError(ValueError):
    """Raised when a profile is malformed or a schedule fails validation."""


# --------------------------------------------------------------------------
# Pure helpers (design note section 7, step 1)
# --------------------------------------------------------------------------

def takeup_for_angle(carrier_orbit_rpm: float, centreline_diameter: float,
                     angle_deg: float) -> float:
    """Take-up speed (mm/min) that deposits ``angle_deg`` at this orbit speed.

    Inverse of the machine-angle relation: tan(theta) = circumferential
    surface speed at the yarn centreline / take-up speed, so
    take-up = pi * D_c * rpm / tan(theta). Angle from the braid axis.
    """
    if carrier_orbit_rpm <= 0 or centreline_diameter <= 0:
        raise ScheduleError("carrier rpm and centreline diameter must be positive")
    if not (0.0 < angle_deg < 90.0):
        raise ScheduleError(f"angle {angle_deg} outside (0, 90)")
    surface_speed = carrier_orbit_rpm * math.pi * centreline_diameter
    return surface_speed / math.tan(math.radians(angle_deg))


def angle_from_speeds(carrier_orbit_rpm: float, takeup_mm_per_min: float,
                      centreline_diameter: float) -> float:
    """Braid angle (deg from axis) a (carrier rpm, take-up) pair deposits."""
    if takeup_mm_per_min <= 0:
        raise ScheduleError("take-up speed must be positive")
    surface_speed = carrier_orbit_rpm * math.pi * centreline_diameter
    return math.degrees(math.atan2(surface_speed, takeup_mm_per_min))


def lay_length_mm(takeup_mm_per_min: float, carrier_orbit_rpm: float) -> float:
    """Axial length deposited per carrier orbit (mm/rev)."""
    if carrier_orbit_rpm <= 0:
        raise ScheduleError("carrier rpm must be positive")
    return takeup_mm_per_min / carrier_orbit_rpm


def picks_per_min(carriers: int, carrier_orbit_rpm: float) -> float:
    """Same-direction carrier crossings per minute.

    Identity R3 of the design note: picks/min = (N/2) * orbit rpm,
    independent of braid angle -- the cheapest self-check in the file.
    """
    return (carriers / 2) * carrier_orbit_rpm


def horn_gear_rpm(carrier_orbit_rpm: float, horn_gears: int) -> float:
    """Horn-gear speed for a carrier orbit speed on a G-gear ring.

    Orbit rpm = horn-gear rpm * 2/G (design note section 3.3, checked
    against one vendor's published numbers; open question Q1 -- confirm
    on a second machine before treating a profile's ratio as fact).
    """
    if horn_gears <= 0:
        raise ScheduleError("horn_gears must be positive")
    return carrier_orbit_rpm * horn_gears / 2.0


def carrier_orbit_rpm(horn_gear_speed_rpm: float, horn_gears: int) -> float:
    """Inverse of :func:`horn_gear_rpm`."""
    if horn_gears <= 0:
        raise ScheduleError("horn_gears must be positive")
    return horn_gear_speed_rpm * 2.0 / horn_gears


# --------------------------------------------------------------------------
# Machine profiles (design note section 7, step 2)
# --------------------------------------------------------------------------

_PROFILE_FIELDS = {
    "name", "horn_gears", "slots_per_horn_gear", "occupancy",
    "takeup_drive", "max_carrier_orbit_rpm", "max_horn_gear_rpm",
    "max_takeup_mm_per_min", "min_takeup_mm_per_min", "reverse_capable",
    "tension_target_cN", "bobbin_yarn_capacity_m_per_carrier",
    "transition_allowance_mm", "transition_allowance_calibrated",
    "limits_characterised", "safety_functions", "notes",
}


@dataclass(frozen=True)
class MachineProfile:
    name: str
    horn_gears: int
    slots_per_horn_gear: int = 4
    occupancy: str = "1F1E"
    takeup_drive: str = "speed_mm_per_min"  # or "pitch_mm_per_rev"
    max_carrier_orbit_rpm: float | None = None
    max_horn_gear_rpm: float | None = None
    max_takeup_mm_per_min: float | None = None
    min_takeup_mm_per_min: float | None = None
    reverse_capable: bool = False
    # Null in v1: no machine in scope can command or report tension.
    tension_target_cN: float | None = None
    bobbin_yarn_capacity_m_per_carrier: float | None = None
    transition_allowance_mm: float = 25.0
    transition_allowance_calibrated: bool = False
    limits_characterised: bool = False
    safety_functions: tuple[str, ...] = ()
    notes: str = ""

    @property
    def carrier_capacity(self) -> float:
        """Carriers the deck holds at the declared occupancy."""
        return (self.horn_gears * self.slots_per_horn_gear
                * OCCUPANCY_FRACTIONS[self.occupancy])

    @property
    def orbit_rpm_per_horn_gear_rpm(self) -> float:
        return 2.0 / self.horn_gears


def _profile_positive(data: dict, key: str) -> float | None:
    value = data.get(key)
    if value is None:
        return None
    if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
        raise ScheduleError(f"profile.{key}: must be a positive number or null")
    return float(value)


def profile_from_dict(data: dict) -> MachineProfile:
    if not isinstance(data, dict):
        raise ScheduleError("machine profile must be a JSON object")
    unknown = set(data) - _PROFILE_FIELDS
    if unknown:
        raise ScheduleError(f"unknown profile field(s): {sorted(unknown)}")
    # A profile that does not state its gear count cannot state its
    # transmission ratio (design note section 4.2).
    if "horn_gears" not in data:
        raise ScheduleError("profile: missing required field 'horn_gears'")
    horn_gears = data["horn_gears"]
    if not isinstance(horn_gears, int) or isinstance(horn_gears, bool) or horn_gears < 3:
        raise ScheduleError("profile.horn_gears: must be an integer >= 3")
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ScheduleError("profile.name: must be a non-empty string")
    occupancy = data.get("occupancy", "1F1E")
    if occupancy not in OCCUPANCY_FRACTIONS:
        raise ScheduleError(
            f"profile.occupancy: {occupancy!r} not one of {sorted(OCCUPANCY_FRACTIONS)}")
    takeup_drive = data.get("takeup_drive", "speed_mm_per_min")
    if takeup_drive not in ("speed_mm_per_min", "pitch_mm_per_rev"):
        raise ScheduleError(f"profile.takeup_drive: unknown value {takeup_drive!r}")
    slots = data.get("slots_per_horn_gear", 4)
    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
        raise ScheduleError("profile.slots_per_horn_gear: must be a positive integer")
    safety = data.get("safety_functions", [])
    if not isinstance(safety, list) or not all(isinstance(s, str) for s in safety):
        raise ScheduleError("profile.safety_functions: must be a list of strings")
    return MachineProfile(
        name=name,
        horn_gears=horn_gears,
        slots_per_horn_gear=slots,
        occupancy=occupancy,
        takeup_drive=takeup_drive,
        max_carrier_orbit_rpm=_profile_positive(data, "max_carrier_orbit_rpm"),
        max_horn_gear_rpm=_profile_positive(data, "max_horn_gear_rpm"),
        max_takeup_mm_per_min=_profile_positive(data, "max_takeup_mm_per_min"),
        min_takeup_mm_per_min=_profile_positive(data, "min_takeup_mm_per_min"),
        reverse_capable=bool(data.get("reverse_capable", False)),
        tension_target_cN=_profile_positive(data, "tension_target_cN"),
        bobbin_yarn_capacity_m_per_carrier=_profile_positive(
            data, "bobbin_yarn_capacity_m_per_carrier"),
        transition_allowance_mm=_profile_positive(data, "transition_allowance_mm") or 25.0,
        transition_allowance_calibrated=bool(
            data.get("transition_allowance_calibrated", False)),
        limits_characterised=bool(data.get("limits_characterised", False)),
        safety_functions=tuple(safety),
        notes=str(data.get("notes", "")),
    )


def load_profile(path: str | Path) -> MachineProfile:
    path = Path(path)
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ScheduleError(f"cannot read {path}: {exc}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ScheduleError(f"{path}: invalid JSON: {exc}") from exc
    return profile_from_dict(data)


# --------------------------------------------------------------------------
# Emitter and validator (design note section 7, step 3)
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Segment:
    """One angle over one length. Speeds are derived, never authored."""

    length_mm: float
    target_angle_deg: float
    purpose: str = ""
    carrier_orbit_rpm: float | None = None  # None: use the job default
    transition_allowance_mm: float | None = None  # None: use the profile's


@dataclass(frozen=True)
class Finding:
    rule: str        # "V1" .. "V10"
    severity: str    # "fail" or "warn"
    message: str

    def __str__(self) -> str:
        return f"{self.rule} [{self.severity}] {self.message}"


def _r(value: float, places: int = 4) -> float:
    return round(value, places)


def build_schedule(
    spec: BraidSpec,
    profile: MachineProfile,
    segments: list[Segment],
    *,
    carrier_orbit_rpm_default: float | None = None,
    spec_file: str = "",
    spec_sha256: str = "",
    profile_file: str = "",
    generated_utc: str | None = None,
    events: list[dict] | None = None,
) -> dict:
    """Build the schedule document, validation block included.

    The returned document may carry ``validation.passed == False``;
    :func:`write_schedule` refuses to write such a document. Segment
    take-up speeds are derived from the target angles -- to check a
    hand-authored speed pair against its claimed angle, edit the
    document and run :func:`validate_schedule` (rule V8).
    """
    if not segments:
        raise ScheduleError("a schedule needs at least one segment")
    default_rpm = carrier_orbit_rpm_default
    if default_rpm is None:
        default_rpm = spec.machine.carrier_rpm
    if default_rpm is None and any(s.carrier_orbit_rpm is None for s in segments):
        raise ScheduleError(
            "no carrier orbit rpm: pass carrier_orbit_rpm_default, set it "
            "per segment, or file machine.carrier_rpm in the spec")

    diameter_c = centreline_diameter_mm(spec.core.diameter_mm, spec.yarn.thickness_mm)
    seg_docs = []
    total_length = total_duration = total_yarn_m = total_picks_exact = 0.0
    yarn_per_carrier_m = 0.0
    for index, seg in enumerate(segments, start=1):
        if seg.length_mm <= 0:
            raise ScheduleError(f"segment {index}: length must be positive")
        rpm = seg.carrier_orbit_rpm if seg.carrier_orbit_rpm is not None else default_rpm
        takeup = takeup_for_angle(rpm, diameter_c, seg.target_angle_deg)
        cover = cover_factor(spec.carriers, spec.yarn.width_mm,
                             spec.core.diameter_mm, seg.target_angle_deg,
                             spec.yarn.thickness_mm)
        duration = seg.length_mm / takeup
        yarn_m = (seg.length_mm / math.cos(math.radians(seg.target_angle_deg))
                  * spec.carriers / 1000.0)
        picks_per_mm = ((spec.carriers / 2)
                        * math.tan(math.radians(seg.target_angle_deg))
                        / (math.pi * diameter_c))
        allowance = (seg.transition_allowance_mm
                     if seg.transition_allowance_mm is not None
                     else profile.transition_allowance_mm)
        seg_docs.append({
            "id": f"S{index}",
            "purpose": seg.purpose,
            "length_mm": _r(seg.length_mm),
            "target_angle_deg": _r(seg.target_angle_deg),
            "angle_convention": ANGLE_CONVENTION,
            "carrier_orbit_rpm": _r(rpm),
            "horn_gear_rpm": _r(horn_gear_rpm(rpm, profile.horn_gears)),
            "takeup_mm_per_min": _r(takeup),
            "lay_length_mm": _r(lay_length_mm(takeup, rpm)),
            "duration_min": _r(duration),
            "expected_cover_K": _r(cover.total),
            "per_direction_cover_uncapped": _r(cover.per_direction_uncapped),
            "expected_picks_per_mm": _r(picks_per_mm),
            "picks_per_min": _r(picks_per_min(spec.carriers, rpm)),
            "yarn_m": _r(yarn_m),
            "transition_allowance_mm": _r(allowance),
        })
        total_length += seg.length_mm
        total_duration += duration
        total_yarn_m += yarn_m
        yarn_per_carrier_m += yarn_m / spec.carriers
        total_picks_exact += picks_per_min(spec.carriers, rpm) * duration

    if events is None:
        first_rpm = seg_docs[0]["carrier_orbit_rpm"]
        events = [
            {"at": "start", "action": "ramp", "carrier_orbit_rpm_from": 0,
             "carrier_orbit_rpm_to": first_rpm, "over_seconds": 10},
            {"at": "end", "action": "stop",
             "note": "cut and tie off; see operator checklist (not in this file)"},
        ]

    doc = {
        "schedule_version": SCHEDULE_VERSION,
        "angle_convention": ANGLE_CONVENTION,
        "generated_from": {
            "spec_file": spec_file,
            "spec_sha256": spec_sha256,
            "generated_by": "braid.schedule (schedule v1)",
            "generated_utc": generated_utc or datetime.now(timezone.utc)
                .strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
        "machine": {
            "profile": profile_file,
            "name": profile.name,
            "horn_gears": profile.horn_gears,
            "slots_per_horn_gear": profile.slots_per_horn_gear,
            "occupancy": profile.occupancy,
            "carrier_orbit_rpm_per_horn_gear_rpm": _r(profile.orbit_rpm_per_horn_gear_rpm),
            "takeup_drive": profile.takeup_drive,
            "max_carrier_orbit_rpm": profile.max_carrier_orbit_rpm,
            "max_horn_gear_rpm": profile.max_horn_gear_rpm,
            "max_takeup_mm_per_min": profile.max_takeup_mm_per_min,
            "min_takeup_mm_per_min": profile.min_takeup_mm_per_min,
            "reverse_capable": profile.reverse_capable,
            "tension_target_cN": profile.tension_target_cN,
            "bobbin_yarn_capacity_m_per_carrier":
                profile.bobbin_yarn_capacity_m_per_carrier,
            "transition_allowance_calibrated": profile.transition_allowance_calibrated,
            "limits_characterised": profile.limits_characterised,
            "safety_functions": list(profile.safety_functions),
            "notes": profile.notes,
        },
        "job": {
            "name": spec.name,
            "carriers": spec.carriers,
            "core_diameter_mm": _r(spec.core.diameter_mm),
            "yarn_width_mm": _r(spec.yarn.width_mm),
            "yarn_thickness_mm": spec.yarn.thickness_mm,
            "yarn_centreline_diameter_mm": _r(diameter_c),
            "spec_target_length_mm": _r(spec.target.length_mm),
            "total_length_mm": _r(total_length),
            "total_duration_min": _r(total_duration),
            "total_yarn_m": _r(total_yarn_m),
            "yarn_per_carrier_m": _r(yarn_per_carrier_m),
            "total_picks": int(round(total_picks_exact)),
        },
        "segments": seg_docs,
        "events": events,
        "assumptions": [
            "constant circular core, single-layer biaxial braid",
            "open-loop speeds: no braid-point feedback, no take-up slip compensation",
            "horn-gear ratio orbit = horn-gear * 2/G is a stated assumption "
            "(design note Q1), not yet confirmed on a second machine",
        ],
    }
    findings = validate_schedule(doc)
    doc["validation"] = {
        "passed": not any(f.severity == "fail" for f in findings),
        "checks": [
            "V1 angle range", "V2 jamming", "V3 occupancy", "V4 limits",
            "V5 bobbin yarn", "V6 transition length", "V7 convention labelled",
            "V8 speed/angle consistency", "V9 length totals",
            "V10 reverse capability",
        ],
        "warnings": [str(f) for f in findings if f.severity == "warn"],
        "failures": [str(f) for f in findings if f.severity == "fail"],
    }
    return doc


def validate_schedule(doc: dict) -> list[Finding]:
    """Run V1-V10 against a schedule document; return every finding.

    Works on the document alone (no spec or profile objects), so a
    hand-edited or stale schedule can be re-audited without re-emitting.
    """
    findings: list[Finding] = []
    machine = doc.get("machine", {})
    job = doc.get("job", {})
    segments = doc.get("segments", [])
    carriers = job.get("carriers", 0)
    diameter_c = job.get("yarn_centreline_diameter_mm", 0.0)

    # V7 first: an unlabelled angle poisons every other check's reading.
    if doc.get("angle_convention") != ANGLE_CONVENTION:
        findings.append(Finding("V7", "fail",
                                "angle_convention missing or not "
                                f"'{ANGLE_CONVENTION}'"))
    for seg in segments:
        if seg.get("angle_convention") != ANGLE_CONVENTION:
            findings.append(Finding("V7", "fail",
                                    f"{seg.get('id', '?')}: angle_convention "
                                    "missing or wrong"))

    low, high = PRACTICAL_ANGLE_BAND_DEG
    for seg in segments:
        sid = seg.get("id", "?")
        angle = seg.get("target_angle_deg", 0.0)
        # V1 angle range
        if not (5.0 < angle < 85.0):
            findings.append(Finding("V1", "fail",
                                    f"{sid}: angle {angle} outside (5, 85)"))
        elif not (low <= angle <= high):
            findings.append(Finding("V1", "warn",
                                    f"{sid}: angle {angle} outside the practical "
                                    f"{low:.0f}-{high:.0f} band"))
        # V2 jamming (recomputed, not trusted from the segment block)
        if carriers and diameter_c:
            cover = cover_factor(carriers, job.get("yarn_width_mm", 0.0),
                                 job.get("core_diameter_mm", 0.0), angle,
                                 job.get("yarn_thickness_mm"))
            if cover.jammed:
                findings.append(Finding(
                    "V2", "fail",
                    f"{sid}: jammed -- per-direction cover "
                    f"{cover.per_direction_uncapped:.3f} > 1 at {angle} deg; "
                    f"single layer needs a core >= "
                    f"{cover.min_core_diameter_mm:.1f} mm"))
        # V4 machine limits
        for key, label in (("carrier_orbit_rpm", "carrier orbit rpm"),
                           ("horn_gear_rpm", "horn-gear rpm"),
                           ("takeup_mm_per_min", "take-up mm/min")):
            limit = machine.get(f"max_{key}")
            if limit is not None and seg.get(key, 0.0) > limit:
                findings.append(Finding("V4", "fail",
                                        f"{sid}: {label} {seg[key]} exceeds "
                                        f"profile maximum {limit}"))
        min_takeup = machine.get("min_takeup_mm_per_min")
        if min_takeup is not None and seg.get("takeup_mm_per_min", 0.0) < min_takeup:
            findings.append(Finding("V4", "fail",
                                    f"{sid}: take-up {seg['takeup_mm_per_min']} "
                                    f"below profile minimum {min_takeup}"))
        # V8 speed/angle consistency
        if diameter_c and seg.get("takeup_mm_per_min"):
            deposited = angle_from_speeds(seg["carrier_orbit_rpm"],
                                          seg["takeup_mm_per_min"], diameter_c)
            if abs(deposited - angle) > 0.1:
                findings.append(Finding(
                    "V8", "fail",
                    f"{sid}: commanded {seg['carrier_orbit_rpm']} rpm / "
                    f"{seg['takeup_mm_per_min']} mm/min deposits "
                    f"{deposited:.1f} deg, not the target {angle} deg"))
    if machine.get("limits_characterised") is False:
        findings.append(Finding("V4", "warn",
                                "machine limits are placeholders until the "
                                "machine is characterised"))

    # V3 carrier occupancy
    horn_gears = machine.get("horn_gears")
    occupancy = machine.get("occupancy")
    if horn_gears and occupancy in OCCUPANCY_FRACTIONS:
        capacity = (horn_gears * machine.get("slots_per_horn_gear", 4)
                    * OCCUPANCY_FRACTIONS[occupancy])
        if carriers > capacity:
            findings.append(Finding("V3", "fail",
                                    f"{carriers} carriers do not fit a "
                                    f"{horn_gears}-gear deck at {occupancy} "
                                    f"(capacity {capacity:.0f})"))
        elif carriers < capacity:
            findings.append(Finding("V3", "warn",
                                    f"{carriers} carriers on a deck holding "
                                    f"{capacity:.0f} at {occupancy}: partial "
                                    "loading is not modelled"))

    # V5 bobbin yarn (warn-only in v1: no DIY profile states a capacity)
    capacity_m = machine.get("bobbin_yarn_capacity_m_per_carrier")
    per_carrier = job.get("yarn_per_carrier_m", 0.0)
    if capacity_m is None:
        findings.append(Finding("V5", "warn",
                                "bobbin yarn capacity not stated in profile; "
                                f"job needs {per_carrier:.2f} m per carrier"))
    elif per_carrier > capacity_m:
        findings.append(Finding("V5", "warn",
                                f"job needs {per_carrier:.2f} m per carrier, "
                                f"bobbin capacity is {capacity_m} m"))

    # V6 transition length
    for seg in segments[1:]:
        allowance = seg.get("transition_allowance_mm", 0.0)
        if seg.get("length_mm", 0.0) < 2.0 * allowance:
            findings.append(Finding("V6", "warn",
                                    f"{seg.get('id', '?')}: length "
                                    f"{seg['length_mm']} mm is under twice the "
                                    f"{allowance} mm transition allowance"))
    if segments and machine.get("transition_allowance_calibrated") is False:
        findings.append(Finding("V6", "warn",
                                "transition_allowance_mm is uncalibrated "
                                "(design note Q3)"))

    # V9 length totals
    seg_length = sum(s.get("length_mm", 0.0) for s in segments)
    if abs(seg_length - job.get("spec_target_length_mm", seg_length)) > 0.01:
        findings.append(Finding("V9", "fail",
                                f"segments sum to {seg_length} mm, spec target "
                                f"is {job.get('spec_target_length_mm')} mm"))
    for total_key, seg_key in (("total_duration_min", "duration_min"),
                               ("total_yarn_m", "yarn_m")):
        seg_sum = sum(s.get(seg_key, 0.0) for s in segments)
        if abs(seg_sum - job.get(total_key, seg_sum)) > 0.01:
            findings.append(Finding("V9", "fail",
                                    f"job.{total_key} {job.get(total_key)} does "
                                    f"not match segment sum {seg_sum:.4f}"))

    # V10 reverse capability
    if not machine.get("reverse_capable", False):
        for event in doc.get("events", []):
            if event.get("action") == "reverse":
                findings.append(Finding("V10", "fail",
                                        "reverse event on a profile that does "
                                        "not declare reverse_capable"))
        for seg in segments:
            if seg.get("carrier_orbit_rpm", 0.0) < 0 or seg.get("takeup_mm_per_min", 0.0) < 0:
                findings.append(Finding("V10", "fail",
                                        f"{seg.get('id', '?')}: negative speed "
                                        "on a non-reversing profile"))
    return findings


def write_schedule(doc: dict, path: str | Path) -> Path:
    """Write a schedule document as JSON, only if validation passed."""
    findings = validate_schedule(doc)
    failures = [f for f in findings if f.severity == "fail"]
    if failures:
        raise ScheduleError("schedule failed validation, not written: "
                            + "; ".join(str(f) for f in failures))
    path = Path(path)
    path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return path


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _parse_segment(text: str) -> Segment:
    parts = text.split(":", 2)
    if len(parts) < 2:
        raise ScheduleError(f"--segment {text!r}: expected LENGTH:ANGLE[:PURPOSE]")
    try:
        length, angle = float(parts[0]), float(parts[1])
    except ValueError:
        raise ScheduleError(f"--segment {text!r}: length and angle must be numbers")
    return Segment(length_mm=length, target_angle_deg=angle,
                   purpose=parts[2] if len(parts) > 2 else "")


def main(argv: list[str]) -> int:
    positional: list[str] = []
    segments: list[Segment] = []
    carrier_rpm: float | None = None
    out: str | None = None
    generated_utc: str | None = None
    i = 0
    try:
        while i < len(argv):
            arg = argv[i]
            if arg == "--segment":
                i += 1
                segments.append(_parse_segment(argv[i]))
            elif arg == "--carrier-rpm":
                i += 1
                carrier_rpm = float(argv[i])
            elif arg == "--out":
                i += 1
                out = argv[i]
            elif arg == "--generated-utc":
                i += 1
                generated_utc = argv[i]
            elif arg.startswith("--"):
                raise ScheduleError(f"unknown option {arg}")
            else:
                positional.append(arg)
            i += 1
        if len(positional) != 2 or not segments:
            print(__doc__.strip(), file=sys.stderr)
            return 2
        spec_path, profile_path = positional
        spec = load_spec(spec_path)
        profile = load_profile(profile_path)
        doc = build_schedule(
            spec, profile, segments,
            carrier_orbit_rpm_default=carrier_rpm,
            spec_file=spec_path,
            spec_sha256=hashlib.sha256(Path(spec_path).read_bytes()).hexdigest(),
            profile_file=profile_path,
            generated_utc=generated_utc,
        )
        if out:
            write_schedule(doc, out)
            print(f"wrote {out}: {doc['job']['total_length_mm']} mm in "
                  f"{doc['job']['total_duration_min']} min, "
                  f"{doc['job']['total_yarn_m']} m yarn, "
                  f"{len(doc['validation']['warnings'])} warning(s)")
            for warning in doc["validation"]["warnings"]:
                print(f"  warning: {warning}", file=sys.stderr)
        else:
            failures = doc["validation"]["failures"]
            if failures:
                for failure in failures:
                    print(failure, file=sys.stderr)
                return 1
            print(json.dumps(doc, indent=2))
    except (ScheduleError, SpecError, IndexError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
