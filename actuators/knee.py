"""Xynthetix knee-extensor actuator model (v0.1.0).

Executable form of docs/knee-extensor-problem.md: every number in that
note that is arithmetic (rather than a sourced measurement) is computed
here from the same inputs, so the per-class verdicts can be re-run,
varied, and regression-tested instead of re-typed.

Standard library only. Units: Nm, N, mm, kg, bar unless noted.

What this model is NOT:
- not a dynamics simulation (no gait cycle, no torque-angle curve --
  the demand is the note's single 200 Nm reference peak);
- not a thermal model (rated-vs-peak duty for motors, TCP/SMA heating
  and cooling live in the note and the TCP deep dive, not here);
- not a packaging model (unit counts are force counts; whether 172
  HASEL stacks physically fit anywhere is a separate, worse problem).

Inputs marked "note section" are sourced figures from the note, which
carries the citations. Derived findings beyond the note (moment-arm
sensitivity, mid-stroke derating, lever penalty, body-mass limits)
are labelled as such where they are computed and in
docs/knee-extensor-model.md.
"""

import math
from dataclasses import dataclass

# --- Demand (note section 1) -------------------------------------------------

#: Reference peak knee torque at 100 kg body mass, Nm. The functional
#: band is ~110-200 Nm; 200 Nm is the design point (low-chair rise).
REFERENCE_TORQUE_NM = 200.0
REFERENCE_MASS_KG = 100.0

#: Patellar-tendon moment arm, mm: ~46 mm measured in vivo, nearly
#: constant 0-70 deg flexion. MRI figures: 42.6 mm at 0 deg falling
#: to 36.2 mm at 60 deg (note section 1) -- see the sensitivity
#: functions below; the note's own table uses 46 and 40 mm.
MOMENT_ARM_MM = 46.0
MOMENT_ARM_MRI_0DEG_MM = 42.6
MOMENT_ARM_MRI_60DEG_MM = 36.2

#: Knee flexion range the tendon excursion is computed over, degrees.
FLEXION_RANGE_DEG = 120.0

#: Work per knee extension, J (200 Nm over ~1 rad of power phase).
WORK_PER_EXTENSION_J = 200.0

#: Human thigh length, mm (note section 2: ~400-450 mm). The lever
#: penalty uses the 400 mm lower bound as the package length.
THIGH_LENGTH_MM = 400.0

# --- Per-class sourced inputs (note section 3) -------------------------------

# Electric: CubeMars AK10-9 V3.0.
AK10_9_RATED_NM = 18.0
AK10_9_PEAK_NM = 53.0
AK10_9_MASS_KG = 0.940

# Hydraulic: Parker HMI bores / nominal pressure.
HYDRAULIC_MAX_PRESSURE_BAR = 210.0

# McKibben: Festo DMSP theoretical force at 6 bar, zero contraction.
DMSP_FORCE_N = {40: 6000.0, 20: 1500.0, 10: 630.0}
DMSP_40_MASS_PER_M_KG = 0.340
#: Measured DMSP-10 force at 6 bar vs 630 N theoretical (note 3).
DMSP_10_MEASURED_N = 235.0

# HASEL: best absolute force found (triple-stack Peano-HASEL, initial
# position; collapses with stroke) and donut-HASEL stress.
HASEL_STACK_FORCE_N = 25.3
HASEL_STRESS_MPA = 0.3

# DEA: largest single-device compression force; largest tensile;
# best commercial stack.
DEA_RECORD_FORCE_N = 87.0
DEA_TENSILE_RECORD_N = 66.0
DEA_COMMERCIAL_FORCE_N = 32.82

# TCP: contraction stress and specific work (Haines et al.).
TCP_STRESS_MPA = 22.0
TCP_SPECIFIC_WORK_J_PER_KG = 2480.0

# SMA: Flexinol 500 um wire pull and drive current. Per-wire Joule
# power is derived from the note's bundle total (~20.6 kW / 125
# wires); the note does not state a per-wire voltage.
SMA_WIRE_FORCE_N = 35.0
SMA_WIRE_CURRENT_A = 4.0
SMA_WIRE_POWER_W = 164.8

#: Usable strain per class (note section 2 stroke filter).
USABLE_STRAIN = {
    "McKibben PAM": 0.25,
    "TCP / coiled nylon": 0.21,
    "DEA": 0.11,
    "HASEL": 0.10,
    "SMA": 0.04,
}


def _positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


# --- Demand conversions ------------------------------------------------------


def tendon_force_n(torque_nm: float, moment_arm_mm: float = MOMENT_ARM_MM) -> float:
    """Tendon force (N) for a joint torque at a moment arm."""
    _positive("moment_arm_mm", moment_arm_mm)
    return torque_nm / (moment_arm_mm / 1000.0)


def joint_torque_nm(force_n: float, moment_arm_mm: float = MOMENT_ARM_MM) -> float:
    """Joint torque (Nm) from a tendon force at a moment arm."""
    _positive("moment_arm_mm", moment_arm_mm)
    return force_n * moment_arm_mm / 1000.0


def tendon_excursion_mm(
    moment_arm_mm: float = MOMENT_ARM_MM,
    flexion_deg: float = FLEXION_RANGE_DEG,
) -> float:
    """Tendon travel (mm) over the flexion range at a constant arm.

    Note section 1: 0.046 m x 2.094 rad ~ 96 mm.
    """
    _positive("moment_arm_mm", moment_arm_mm)
    return moment_arm_mm * math.radians(flexion_deg)


def rest_length_mm(strain: float, excursion_mm: float | None = None) -> float:
    """Actuator rest length (mm) to deliver the excursion at a strain."""
    _positive("strain", strain)
    if excursion_mm is None:
        excursion_mm = tendon_excursion_mm()
    return excursion_mm / strain


def units_needed(required: float, per_unit: float) -> int:
    """Whole units to meet a force/torque demand (ceiling)."""
    _positive("per_unit", per_unit)
    if required <= 0:
        raise ValueError("required must be positive")
    return math.ceil(required / per_unit)


# --- Per-class worked figures (note sections 3-4) ----------------------------


def electric_units(torque_nm: float = REFERENCE_TORQUE_NM, peak: bool = True) -> int:
    """AK10-9 units for a knee torque, at peak or rated torque."""
    return units_needed(torque_nm, AK10_9_PEAK_NM if peak else AK10_9_RATED_NM)


def hydraulic_force_n(bore_mm: float, pressure_bar: float) -> float:
    """Cylinder force F = P*A (N). 1 bar = 1e5 Pa."""
    _positive("bore_mm", bore_mm)
    _positive("pressure_bar", pressure_bar)
    area_m2 = math.pi * (bore_mm / 2000.0) ** 2
    return pressure_bar * 1e5 * area_m2


def mckibben_units(
    size_mm: int,
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> int:
    """DMSP units of a size for the knee, at theoretical force."""
    return units_needed(tendon_force_n(torque_nm, moment_arm_mm), DMSP_FORCE_N[size_mm])


def hasel_units(
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> int:
    """Triple-stack Peano-HASEL units for the knee (initial-position force)."""
    return units_needed(tendon_force_n(torque_nm, moment_arm_mm), HASEL_STACK_FORCE_N)


def hasel_electrode_area_cm2(
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> float:
    """Electrode area (cm^2) at donut-HASEL stress for the knee force."""
    force_n = tendon_force_n(torque_nm, moment_arm_mm)
    return force_n / (HASEL_STRESS_MPA * 1e6) * 1e4


def dea_units(
    per_unit_n: float = DEA_RECORD_FORCE_N,
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> int:
    """DEA units for the knee at a stated per-device force."""
    return units_needed(tendon_force_n(torque_nm, moment_arm_mm), per_unit_n)


def tcp_fibre_area_mm2(
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> float:
    """TCP fibre cross-section (mm^2) at contraction stress.

    1 MPa = 1 N/mm^2, so area = force / stress directly.
    """
    return tendon_force_n(torque_nm, moment_arm_mm) / TCP_STRESS_MPA


def tcp_fibre_mass_kg(work_j: float = WORK_PER_EXTENSION_J) -> float:
    """TCP fibre mass (kg) from specific work for one extension."""
    return work_j / TCP_SPECIFIC_WORK_J_PER_KG


def sma_wires(
    torque_nm: float = REFERENCE_TORQUE_NM,
    moment_arm_mm: float = MOMENT_ARM_MM,
) -> int:
    """500 um Flexinol wires for the knee force."""
    return units_needed(tendon_force_n(torque_nm, moment_arm_mm), SMA_WIRE_FORCE_N)


# --- Derived findings beyond the note ---------------------------------------
# Each is arithmetic on the note's own sourced inputs; the assumptions
# are stated in the docstring and in docs/knee-extensor-model.md.


def mckibben_derated_force_n(size_mm: int) -> float:
    """DMSP force scaled by the measured/theoretical ratio.

    Derived: the only measured point in the note is DMSP-10 at
    235 N vs 630 N theoretical (37%). Applying the same fraction to
    other sizes is an extrapolation, not a measurement -- but it is
    the honest planning figure until a mid-stroke curve is in hand.
    """
    return DMSP_FORCE_N[size_mm] * DMSP_10_MEASURED_N / DMSP_FORCE_N[10]


def lever_penalty(strain: float, package_mm: float = THIGH_LENGTH_MM) -> float:
    """Force multiplier when a lever fits the stroke into a package.

    Derived: a direct-drive actuator of package length delivers
    strain x package of stroke; if that is short of the tendon
    excursion, a lever trading stroke for force multiplies the
    force demand by excursion / available stroke. Returns 1.0 when
    the class fits directly.
    """
    _positive("strain", strain)
    _positive("package_mm", package_mm)
    available = strain * package_mm
    return max(1.0, tendon_excursion_mm() / available)


def max_body_mass_kg(
    torque_capacity_nm: float,
    reference_torque_nm: float = REFERENCE_TORQUE_NM,
    reference_mass_kg: float = REFERENCE_MASS_KG,
) -> float:
    """Body mass at which a torque capacity meets the reference peak.

    Derived: assumes the reference peak scales linearly with body
    mass (2.0 Nm/kg at the design point, consistent with the note's
    per-kg functional band). A scaling-laws treatment is in
    docs/scaling-laws-body-size.md; this is the local linear form.
    """
    return reference_mass_kg * torque_capacity_nm / reference_torque_nm


# --- Summary table (note section 4) ------------------------------------------


@dataclass(frozen=True)
class ClassVerdict:
    name: str
    units: str
    actuator_mass: str
    verdict: str


def summary_table() -> list[ClassVerdict]:
    """The note's section 4 table, with counts computed, not typed."""
    f = tendon_force_n(REFERENCE_TORQUE_NM)
    return [
        ClassVerdict(
            "Electric (AK10-9 peak)",
            str(electric_units()),
            f"{electric_units() * AK10_9_MASS_KG:.2f} kg",
            "passes -- the baseline; thermal duty is the caveat",
        ),
        ClassVerdict(
            "Hydraulic cylinder 25 mm @ 210 bar",
            "1",
            "? (gap)",
            "passes on force; power-pack mass unknown",
        ),
        ClassVerdict(
            "McKibben DMSP-40",
            str(mckibben_units(40)),
            "~0.14 kg + fittings",
            "passes on force; needs compressor",
        ),
        ClassVerdict(
            "McKibben DMSP-20",
            str(mckibben_units(20)),
            "? (gap)",
            "passes on force; needs compressor",
        ),
        ClassVerdict("HASEL (Peano triple-stack)", str(hasel_units()), "--", "fails"),
        ClassVerdict("DEA (87 N record)", str(dea_units()), "--", "fails"),
        ClassVerdict(
            "DEA (commercial stack)",
            str(dea_units(DEA_COMMERCIAL_FORCE_N)),
            "--",
            "fails",
        ),
        ClassVerdict(
            "TCP (22 MPa)",
            f"1 bundle, {tcp_fibre_area_mm2():.0f} mm^2",
            f"{tcp_fibre_mass_kg() * 1000:.0f} g fibre (theory)",
            "passes on paper; fails on cooling/power",
        ),
        ClassVerdict(
            "SMA (500 um Flexinol)",
            f"{sma_wires()} wires",
            "~0.38 kg wire",
            "fails on bandwidth/power",
        ),
    ]


def summary() -> str:
    """Printable demand, stroke filter, verdicts, and derived findings."""
    lines = [
        "Knee-extensor model -- 200 Nm reference peak, 100 kg body",
        f"  tendon force @ 46 mm arm: {tendon_force_n(REFERENCE_TORQUE_NM):,.0f} N"
        f"   excursion 0-120 deg: {tendon_excursion_mm():.0f} mm",
        "",
        "Stroke filter (rest length for full excursion):",
    ]
    for name, strain in USABLE_STRAIN.items():
        length = rest_length_mm(strain)
        fits = "fits" if length <= 450 else "borderline" if length <= 500 else "does not fit"
        lines.append(
            f"  {name:<22} {strain:>4.0%}  {rest_length_mm(strain):>6,.0f} mm  {fits} a thigh"
        )
    lines += ["", "Per-class verdicts (counts computed):"]
    for row in summary_table():
        lines.append(f"  {row.name:<36} {row.units:>16}  {row.actuator_mass:<18} {row.verdict}")
    lines += [
        "",
        "Derived findings (arithmetic on the note's inputs):",
        f"  flexed arm 36.2 mm: force {tendon_force_n(200, MOMENT_ARM_MRI_60DEG_MM):,.0f} N;"
        f" DEA {dea_units(moment_arm_mm=MOMENT_ARM_MRI_60DEG_MM)} units,"
        f" HASEL {hasel_units(moment_arm_mm=MOMENT_ARM_MRI_60DEG_MM)},"
        f" SMA {sma_wires(moment_arm_mm=MOMENT_ARM_MRI_60DEG_MM)} wires;"
        f" DMSP-40 margin {(DMSP_FORCE_N[40] / tendon_force_n(200, MOMENT_ARM_MRI_60DEG_MM) - 1):.0%}",
        f"  DMSP-40 at measured derating ({DMSP_10_MEASURED_N:.0f}/{DMSP_FORCE_N[10]:.0f} N):"
        f" {mckibben_derated_force_n(40):,.0f} N"
        f" = {joint_torque_nm(mckibben_derated_force_n(40)):.0f} Nm ->"
        f" {units_needed(tendon_force_n(200), mckibben_derated_force_n(40))} units, not 1",
        f"  lever penalty in a 400 mm package: TCP x{lever_penalty(0.21):.2f},"
        f" DEA x{lever_penalty(0.11):.2f}, HASEL x{lever_penalty(0.10):.2f},"
        f" SMA x{lever_penalty(0.04):.2f} force (McKibben x1.00, fits)",
        f"  body-mass ceilings at 2.0 Nm/kg: 4x AK10-9 peak"
        f" {max_body_mass_kg(4 * AK10_9_PEAK_NM):.0f} kg,"
        f" one DMSP-40 {max_body_mass_kg(joint_torque_nm(DMSP_FORCE_N[40])):.0f} kg"
        f" ({max_body_mass_kg(joint_torque_nm(DMSP_FORCE_N[40], MOMENT_ARM_MRI_60DEG_MM)):.0f} kg"
        " at the flexed arm)",
    ]
    return "\n".join(lines)
