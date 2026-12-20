"""Contact force / pressure limits and the transient speed model.

Executable form of section 4 of
``docs/safety-standards-personal-robots.md`` — see
``docs/contact-force-limits-model.md`` for the validation table,
the derived findings, and the limitations.

Provenance warning, carried over from the note: the 29-location
table below is a *secondary-source reproduction* of ISO/TS 15066
Annex A, Table A.2 (DGUV FB HM-080 and a Fraunhofer IGCV template,
as compiled by Physical AI Lab, cross-checked against Pilz's HRC
poster). The authoritative values are in the paid standard
(ISO/TS 15066:2016 Annex A, retained in ISO 10218-2:2025 Annex M).
Secondary sources disagree on some rows. Nothing here is a
compliance claim; verify against the standard text before any
certification-relevant decision.

The limits are pain-onset thresholds, not injury thresholds, and
not targets to design up to.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

G = 9.81  # m/s^2, for weight-equivalent conversions only


def _positive(name: str, value: float) -> float:
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a positive finite number, got {value!r}")
    return value


# ---------------------------------------------------------------------------
# Section 4.2 — the 29-location force/pressure table
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BodyLocation:
    """One row of the Annex A table (note section 4.2).

    ``head_or_face`` rows get no transient multiplier: transient
    limits equal the quasi-static ones, and the guidance is to
    exclude head contact by layout rather than limit it.
    """

    name: str
    quasi_static_pressure_n_per_cm2: float
    quasi_static_force_n: float
    head_or_face: bool = False

    @property
    def _multiplier(self) -> float:
        return 1.0 if self.head_or_face else 2.0

    @property
    def transient_pressure_n_per_cm2(self) -> float:
        return self.quasi_static_pressure_n_per_cm2 * self._multiplier

    @property
    def transient_force_n(self) -> float:
        return self.quasi_static_force_n * self._multiplier

    def force_limit_n(self, transient: bool = False) -> float:
        return self.transient_force_n if transient else self.quasi_static_force_n

    def pressure_limit_n_per_cm2(self, transient: bool = False) -> float:
        if transient:
            return self.transient_pressure_n_per_cm2
        return self.quasi_static_pressure_n_per_cm2

    @property
    def crossover_area_cm2(self) -> float:
        """Contact area where the force and pressure limits bind equally.

        Derived (not in the note): at the force limit, the pressure
        limit is met exactly when area = F_limit / p_limit. Above
        this area the force limit binds first; below it, pressure
        does. The ratio is the same for quasi-static and transient
        contact, because both limits scale by the same multiplier
        (2x, or 1x for head/face).
        """
        return self.quasi_static_force_n / self.quasi_static_pressure_n_per_cm2


BODY_LOCATIONS: tuple[BodyLocation, ...] = (
    BodyLocation("Forehead (skull/forehead)", 130, 130, head_or_face=True),
    BodyLocation("Temple (skull/forehead)", 110, 130, head_or_face=True),
    BodyLocation("Masticatory muscle (face)", 110, 65, head_or_face=True),
    BodyLocation("Neck muscle", 140, 150),
    BodyLocation("7th neck vertebra", 210, 150),
    BodyLocation("Shoulder joint", 160, 210),
    BodyLocation("5th lumbar vertebra", 210, 210),
    BodyLocation("Sternum (chest)", 120, 140),
    BodyLocation("Pectoral muscle (chest)", 170, 140),
    BodyLocation("Abdominal muscle", 140, 110),
    BodyLocation("Pelvic bone", 210, 180),
    BodyLocation("Deltoid muscle", 190, 150),
    BodyLocation("Humerus (upper arm)", 220, 150),
    BodyLocation("Radial bone (forearm)", 190, 160),
    BodyLocation("Forearm muscle", 180, 160),
    BodyLocation("Arm nerve", 180, 160),
    BodyLocation("Forefinger pad, dominant hand", 300, 140),
    BodyLocation("Forefinger pad, non-dominant hand", 270, 140),
    BodyLocation("Forefinger end joint, dominant", 280, 140),
    BodyLocation("Forefinger end joint, non-dominant", 220, 140),
    BodyLocation("Thenar eminence", 200, 140),
    BodyLocation("Palm, dominant hand", 260, 140),
    BodyLocation("Palm, non-dominant hand", 260, 140),
    BodyLocation("Back of hand, dominant", 200, 140),
    BodyLocation("Back of hand, non-dominant", 190, 140),
    BodyLocation("Thigh muscle", 250, 220),
    BodyLocation("Kneecap", 220, 220),
    BodyLocation("Middle of shin", 220, 130),
    BodyLocation("Calf muscle", 210, 130),
)


def location(name: str) -> BodyLocation:
    """Look up a table row by its exact name."""
    for row in BODY_LOCATIONS:
        if row.name == name:
            return row
    raise KeyError(f"unknown body location: {name!r}")


def pressure_n_per_cm2(force_n: float, area_cm2: float) -> float:
    """Mean contact pressure (note section 4.1: 140 N over 1 cm2 is
    140 N/cm2; over 10 cm2 it is 14 N/cm2)."""
    _positive("area_cm2", area_cm2)
    if force_n < 0:
        raise ValueError(f"force_n must not be negative, got {force_n!r}")
    return force_n / area_cm2


def min_contact_area_cm2(force_n: float, pressure_limit_n_per_cm2: float) -> float:
    """Smallest patch that keeps ``force_n`` within a pressure limit."""
    _positive("pressure_limit_n_per_cm2", pressure_limit_n_per_cm2)
    if force_n < 0:
        raise ValueError(f"force_n must not be negative, got {force_n!r}")
    return force_n / pressure_limit_n_per_cm2


@dataclass(frozen=True)
class ContactCheck:
    """A force + patch checked against both limits at once.

    Both a force limit and a pressure limit apply simultaneously;
    exceeding either one fails the check (note section 4.1).
    ``binding`` names whichever limit is closer to (or further past)
    its ceiling, by utilisation.
    """

    location: BodyLocation
    transient: bool
    force_n: float
    area_cm2: float
    pressure_n_per_cm2: float
    force_limit_n: float
    pressure_limit_n_per_cm2: float

    @property
    def force_utilisation(self) -> float:
        return self.force_n / self.force_limit_n

    @property
    def pressure_utilisation(self) -> float:
        return self.pressure_n_per_cm2 / self.pressure_limit_n_per_cm2

    @property
    def ok(self) -> bool:
        return self.force_utilisation <= 1.0 and self.pressure_utilisation <= 1.0

    @property
    def binding(self) -> str:
        if math.isclose(
            self.force_utilisation, self.pressure_utilisation, rel_tol=1e-9
        ):
            return "both"
        return "force" if self.force_utilisation > self.pressure_utilisation else "pressure"


def check_contact(
    where: str | BodyLocation,
    force_n: float,
    area_cm2: float,
    transient: bool = False,
) -> ContactCheck:
    """Check a contact against the force and pressure limits together."""
    row = location(where) if isinstance(where, str) else where
    return ContactCheck(
        location=row,
        transient=transient,
        force_n=force_n,
        area_cm2=area_cm2,
        pressure_n_per_cm2=pressure_n_per_cm2(force_n, area_cm2),
        force_limit_n=row.force_limit_n(transient),
        pressure_limit_n_per_cm2=row.pressure_limit_n_per_cm2(transient),
    )


def weight_equivalent_kg(force_n: float) -> float:
    """Mass whose weight equals ``force_n`` (derived; note section 4.2
    limits read as resting loads)."""
    return force_n / G


def fraction_of_body_weight(force_n: float, body_mass_kg: float = 100.0) -> float:
    """``force_n`` as a fraction of a body's weight (derived)."""
    _positive("body_mass_kg", body_mass_kg)
    return force_n / (body_mass_kg * G)


# ---------------------------------------------------------------------------
# Section 4.3 — the body model: from force limits to speed limits
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BodyRegion:
    """One row of the TS 15066 Table A.3 body model (note section 4.3):
    transient force limit, body spring constant, effective body mass."""

    name: str
    transient_force_n: float
    spring_n_per_mm: float
    body_mass_kg: float

    @property
    def spring_n_per_m(self) -> float:
        return self.spring_n_per_mm * 1000.0


BODY_REGIONS: tuple[BodyRegion, ...] = (
    BodyRegion("Hands and fingers", 280, 75, 0.6),
    BodyRegion("Lower arms and wrists", 320, 40, 2),
    BodyRegion("Upper arms and elbows", 300, 30, 3),
    BodyRegion("Back and shoulders", 420, 35, 40),
    BodyRegion("Chest", 280, 25, 40),
    BodyRegion("Abdomen", 220, 10, 40),
    BodyRegion("Pelvis", 360, 25, 40),
    BodyRegion("Thighs and knees", 440, 50, 75),
    BodyRegion("Lower legs", 260, 60, 75),
)


def region(name: str) -> BodyRegion:
    """Look up a body-model row by its exact name."""
    for row in BODY_REGIONS:
        if row.name == name:
            return row
    raise KeyError(f"unknown body region: {name!r}")


def reduced_mass_kg(body_mass_kg: float, robot_effective_mass_kg: float) -> float:
    """mu = 1 / (1/m_H + 1/m_R) (note section 4.3)."""
    _positive("body_mass_kg", body_mass_kg)
    _positive("robot_effective_mass_kg", robot_effective_mass_kg)
    return 1.0 / (1.0 / body_mass_kg + 1.0 / robot_effective_mass_kg)


def effective_robot_mass_kg(moving_mass_kg: float, payload_kg: float = 0.0) -> float:
    """m_R = M/2 + m_L: half the moving mass plus payload (note 4.3).

    The note's example: 20 kg moving mass + 2 kg payload = 12 kg.
    """
    _positive("moving_mass_kg", moving_mass_kg)
    if payload_kg < 0:
        raise ValueError(f"payload_kg must not be negative, got {payload_kg!r}")
    return moving_mass_kg / 2.0 + payload_kg


def energy_limit_j(where: str | BodyRegion) -> float:
    """E = F^2 / (2k): energy at the transient limit (note section 4.3).

    Note what is absent: robot mass. The energy ceiling is fixed by
    the region alone; a heavier robot must simply arrive slower.
    """
    row = region(where) if isinstance(where, str) else where
    return row.transient_force_n**2 / (2.0 * row.spring_n_per_m)


def deflection_at_limit_mm(where: str | BodyRegion) -> float:
    """Body-spring compression at the force limit, x = F/k (derived)."""
    row = region(where) if isinstance(where, str) else where
    return row.transient_force_n / row.spring_n_per_mm


def series_spring_n_per_mm(*springs_n_per_mm: float) -> float:
    """Springs in series: 1/k_eff = sum(1/k_i) (derived — padding on
    the robot side compresses in series with the body spring)."""
    if not springs_n_per_mm:
        raise ValueError("at least one spring is required")
    for k in springs_n_per_mm:
        _positive("spring_n_per_mm", k)
    return 1.0 / sum(1.0 / k for k in springs_n_per_mm)


def max_relative_speed_m_s(
    where: str | BodyRegion,
    robot_effective_mass_kg: float,
    padding_spring_n_per_mm: float | None = None,
) -> float:
    """v = F / sqrt(mu * k) (note section 4.3).

    ``padding_spring_n_per_mm`` (derived extension): a compliant
    layer on the robot side puts its spring in series with the body
    spring, lowering k_eff and raising the allowed speed by
    sqrt(k / k_eff) — at the cost of proportionally more total
    compression before the force limit is reached, and only while
    the padding does not bottom out. The standard's model has no
    padding term; treat this as design exploration, not compliance.
    """
    row = region(where) if isinstance(where, str) else where
    mu = reduced_mass_kg(row.body_mass_kg, robot_effective_mass_kg)
    k_n_per_m = row.spring_n_per_m
    if padding_spring_n_per_mm is not None:
        k_n_per_m = series_spring_n_per_mm(
            row.spring_n_per_mm, padding_spring_n_per_mm
        ) * 1000.0
    return row.transient_force_n / math.sqrt(mu * k_n_per_m)


def speed_floor_m_s(where: str | BodyRegion) -> float:
    """Allowed speed as robot effective mass tends to infinity (derived).

    mu tends to m_H, so v tends to F / sqrt(m_H * k): mass past a
    point stops costing speed, because the person's own effective
    mass caps the reduced mass.
    """
    row = region(where) if isinstance(where, str) else where
    return row.transient_force_n / math.sqrt(row.body_mass_kg * row.spring_n_per_m)


def impact_force_n(
    where: str | BodyRegion,
    relative_speed_m_s: float,
    robot_effective_mass_kg: float,
    padding_spring_n_per_mm: float | None = None,
) -> float:
    """Inverse of the speed model: F = v * sqrt(mu * k) (derived)."""
    row = region(where) if isinstance(where, str) else where
    if relative_speed_m_s < 0:
        raise ValueError(
            f"relative_speed_m_s must not be negative, got {relative_speed_m_s!r}"
        )
    mu = reduced_mass_kg(row.body_mass_kg, robot_effective_mass_kg)
    k_n_per_m = row.spring_n_per_m
    if padding_spring_n_per_mm is not None:
        k_n_per_m = series_spring_n_per_mm(
            row.spring_n_per_mm, padding_spring_n_per_mm
        ) * 1000.0
    return relative_speed_m_s * math.sqrt(mu * k_n_per_m)


def speed_table(robot_effective_mass_kg: float) -> list[dict]:
    """The section 4.3 table recomputed for any effective robot mass."""
    _positive("robot_effective_mass_kg", robot_effective_mass_kg)
    rows = []
    for row in BODY_REGIONS:
        rows.append(
            {
                "region": row.name,
                "transient_force_n": row.transient_force_n,
                "spring_n_per_mm": row.spring_n_per_mm,
                "body_mass_kg": row.body_mass_kg,
                "reduced_mass_kg": reduced_mass_kg(
                    row.body_mass_kg, robot_effective_mass_kg
                ),
                "energy_limit_j": energy_limit_j(row),
                "max_relative_speed_m_s": max_relative_speed_m_s(
                    row, robot_effective_mass_kg
                ),
                "speed_floor_m_s": speed_floor_m_s(row),
            }
        )
    return rows


def summary() -> str:
    """Design points and derived findings, for ``python -m safety``."""
    lines = [
        "Contact force limits — executable model of "
        "docs/safety-standards-personal-robots.md section 4",
        "(secondary-source reproduction of ISO/TS 15066 Annex A; "
        "not a compliance claim)",
        "",
        "Speed table at the note's example (m_R = 12 kg: 20 kg moving "
        "+ 2 kg payload),",
        "at m_R = 50 kg (a 100 kg body's M/2, no payload), and the "
        "infinite-mass floor:",
        f"{'Region':<24} {'mu@12':>6} {'v@12':>6} {'v@50':>6} "
        f"{'v floor':>8} {'E (J)':>6} {'x (mm)':>7}",
    ]
    for row in BODY_REGIONS:
        lines.append(
            f"{row.name:<24} "
            f"{reduced_mass_kg(row.body_mass_kg, 12):6.2f} "
            f"{max_relative_speed_m_s(row, 12):6.2f} "
            f"{max_relative_speed_m_s(row, 50):6.2f} "
            f"{speed_floor_m_s(row):8.2f} "
            f"{energy_limit_j(row):6.2f} "
            f"{deflection_at_limit_mm(row):7.1f}"
        )
    crossover = [row.crossover_area_cm2 for row in BODY_LOCATIONS]
    lines += [
        "",
        "Derived findings:",
        f"1. Crossover patch area F/p spans {min(crossover):.2f}-"
        f"{max(crossover):.2f} cm2 over all 29 locations: padding a "
        "contact past",
        "   ~1.3 cm2 buys nothing under this table (the force limit "
        "binds), while a",
        "   sub-0.5 cm2 point contact is pressure-bound everywhere.",
        "2. Mass costs speed only where the person is heavy: hands go "
        "1.35 -> 1.33 m/s",
        "   from m_R 12 to 50 kg, chest 0.58 -> 0.38, lower legs "
        "0.33 -> 0.19, and",
        "   every region has a floor (chest 0.28, lower legs 0.12) "
        "that no mass",
        "   increase can push below — mu saturates at m_H.",
        "3. Resting weight busts quasi-static limits on its own: the "
        "sternum's 140 N",
        f"   is {weight_equivalent_kg(140):.1f} kg of resting load "
        f"({fraction_of_body_weight(140):.0%} of a 100 kg body's "
        "weight), the abdomen's",
        f"   110 N is {weight_equivalent_kg(110):.1f} kg, the face's "
        f"65 N is {weight_equivalent_kg(65):.1f} kg. Speed limiting "
        "does not",
        "   cover leaning; the body must actively unload.",
        "4. Padding in series is a real speed lever with a travel "
        "price: chest",
        "   padding as soft as the body spring (25 N/mm) raises the "
        "allowed speed",
        f"   x{max_relative_speed_m_s('Chest', 12, padding_spring_n_per_mm=25) / max_relative_speed_m_s('Chest', 12):.2f} "
        f"but doubles compression at the limit "
        f"({deflection_at_limit_mm('Chest'):.1f} -> "
        f"{280 / series_spring_n_per_mm(25, 25):.1f} mm),",
        "   and only until the padding bottoms out.",
    ]
    return "\n".join(lines)
