"""Reference braid geometry simulator (v0).

Implements the derived quantities defined in docs/braid-spec.md.
This is an ideal-helix geometry model: it assumes a circular core,
inextensible yarns, no inter-yarn friction, and no yarn flattening.
Read the Limitations section of the spec before trusting a number.

Diameter convention (since 2026-11-29, validation R1): geometry is
evaluated at the yarn-centreline diameter ``D_c = D + t`` (core diameter
plus yarn thickness), not at the bare core diameter. The cable-shield
standards bound is ``D + 2t``. When a spec carries no ``thickness_mm``
the simulator falls back to the bare core diameter, so pre-2026-11-29
examples reproduce their original numbers exactly.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .spec import BraidSpec


@dataclass(frozen=True)
class CoverResult:
    total: float                    # 0..1 fraction of core surface covered (capped model)
    per_direction: float            # 0..1 coverage of one yarn system, capped at 1
    per_direction_uncapped: float   # coverage before the jamming cap; > 1 means jammed
    jammed: bool                    # True when the yarns cannot all lie in one layer
    min_core_diameter_mm: float     # smallest core that fits one layer at this angle


@dataclass(frozen=True)
class BraidResult:
    name: str
    braid_angle_deg: float          # as-built angle (machine-derived if possible, else target)
    angle_source: str               # "machine" or "target"
    cover_factor: float             # 0..1 fraction of core surface covered
    per_direction_cover: float      # 0..1 coverage of one yarn system (capped at 1)
    per_direction_cover_uncapped: float  # coverage before the jamming cap
    jammed: bool                    # True when per-direction coverage exceeds 1
    min_core_diameter_mm: float     # smallest core that fits one layer at this angle
    centreline_diameter_mm: float   # D + yarn thickness (or D when thickness unknown)
    outer_diameter_mm: float | None  # D + 2 * thickness; None when thickness unknown
    yarn_per_metre_per_carrier_m: float  # metres of yarn consumed per metre of braid, per carrier
    total_yarn_m: float             # total yarn consumed for the finished length, all carriers
    picks_per_mm: float             # same-direction carrier crossings per mm of braid length
    braid_mass_g: float | None      # None unless yarn tex was given
    axial_stiffness_index: float    # normalised cos^4 index, 0..1 — comparison only, NOT a modulus

    def summary(self) -> str:
        mass = f"{self.braid_mass_g:.1f} g" if self.braid_mass_g is not None else "n/a (no tex)"
        lines = [
            self.name,
            f"  braid angle (deg, from {self.angle_source}): {self.braid_angle_deg:.1f}",
        ]
        if self.outer_diameter_mm is not None:
            lines.append(
                f"  diameters (mm): centreline {self.centreline_diameter_mm:.2f}, "
                f"outer {self.outer_diameter_mm:.2f}"
            )
        cover = (
            f"  cover factor: {self.cover_factor:.3f} "
            f"(per-direction {self.per_direction_cover:.3f})"
        )
        if self.jammed:
            cover += (
                f" — JAMMED: uncapped per-direction cover "
                f"{self.per_direction_cover_uncapped:.3f}; single layer needs a core "
                f">= {self.min_core_diameter_mm:.1f} mm at this angle"
            )
        lines.append(cover)
        lines.extend([
            f"  yarn use: {self.yarn_per_metre_per_carrier_m:.3f} m per metre per carrier; "
            f"{self.total_yarn_m:.1f} m total",
            "  picks per mm (same-direction carrier crossings): "
            f"{self.picks_per_mm:.3f}",
            f"  finished braid mass: {mass}",
            "  axial stiffness index (cos^4, comparison only): "
            f"{self.axial_stiffness_index:.3f}",
        ])
        return "\n".join(lines)


def centreline_diameter_mm(core_diameter_mm: float, yarn_thickness_mm: float | None = None) -> float:
    """Yarn-path diameter: core diameter plus yarn thickness.

    The yarn centreline sits half a thickness above the core surface on
    each side, so the path diameter is ``D + t``. With no thickness
    given this is the bare core diameter (the pre-2026-11-29 behaviour).
    The cable-shield standards bound is ``D + 2t`` (see
    outer_diameter_mm); the truth for a real braid lies between the two
    depending on nesting and flattening.
    """
    if yarn_thickness_mm is None:
        return core_diameter_mm
    return core_diameter_mm + yarn_thickness_mm


def outer_diameter_mm(core_diameter_mm: float, yarn_thickness_mm: float | None = None) -> float | None:
    """Finished braid outer diameter ``D + 2t``; None when thickness is unknown."""
    if yarn_thickness_mm is None:
        return None
    return core_diameter_mm + 2.0 * yarn_thickness_mm


def min_core_diameter_mm(carriers: int, yarn_width_mm: float, angle_deg: float) -> float:
    """Smallest core diameter that fits one layer of braid at this angle.

    Set the per-direction coverage f = 1 in the cover relation
    (``f = N w / (2 pi D cos theta)``) and solve for D:
    ``D_min = N w / (2 pi cos theta)``. A core smaller than this at the
    given angle and yarn width is jammed — the yarns cannot all lie in
    one layer and must flatten, nest, or ride up into a second layer.
    """
    return carriers * yarn_width_mm / (2.0 * math.pi * math.cos(math.radians(angle_deg)))


def angle_from_machine(
    carrier_rpm: float,
    takeup_mm_per_min: float,
    core_diameter_mm: float,
    yarn_thickness_mm: float | None = None,
) -> float:
    """Braid angle (deg from axis) determined by machine speeds.

    tan(theta) = circumferential surface speed at the yarn centreline /
    take-up speed, with surface speed = carrier rpm * pi * centreline
    diameter (mm/min). The angle is measured from the braid axis; keep
    that convention attached to any angle exported to a machine schedule
    or another tool — part of the literature measures from the
    circumferential direction, which would read as a ~40 deg error at 45 deg.
    """
    diameter = centreline_diameter_mm(core_diameter_mm, yarn_thickness_mm)
    surface_speed = carrier_rpm * math.pi * diameter
    return math.degrees(math.atan2(surface_speed, takeup_mm_per_min))


def cover_factor(
    carriers: int,
    yarn_width_mm: float,
    core_diameter_mm: float,
    angle_deg: float,
    yarn_thickness_mm: float | None = None,
) -> CoverResult:
    """Cover factor under the ideal-helix model, evaluated at the centreline diameter.

    On the unwrapped cylinder, adjacent parallel yarns of one system are
    offset by pi*D_c/(N/2) circumferentially; their perpendicular spacing is
    that offset * cos(theta). Per-direction coverage f = yarn width /
    perpendicular spacing. Two systems overlap independently:
    K = 1 - (1 - f)^2, with f capped at 1 for K only.

    The uncapped f is always reported: f > 1 is the published jamming
    condition, not a perfect braid. The literal published K formula is
    non-monotonic past f = 1 (it turns back down), so the cap is kept
    for K and the infeasibility is flagged instead of hidden.
    """
    theta = math.radians(angle_deg)
    diameter = centreline_diameter_mm(core_diameter_mm, yarn_thickness_mm)
    per_system = carriers // 2
    spacing = (math.pi * diameter / per_system) * math.cos(theta)
    f_uncapped = yarn_width_mm / spacing
    f = min(1.0, f_uncapped)
    return CoverResult(
        total=1.0 - (1.0 - f) ** 2,
        per_direction=f,
        per_direction_uncapped=f_uncapped,
        jammed=f_uncapped > 1.0,
        min_core_diameter_mm=min_core_diameter_mm(carriers, yarn_width_mm, angle_deg),
    )


def simulate(spec: BraidSpec) -> BraidResult:
    diameter_c = centreline_diameter_mm(spec.core.diameter_mm, spec.yarn.thickness_mm)
    machine = spec.machine
    if machine.carrier_rpm is not None and machine.takeup_mm_per_min is not None:
        angle = angle_from_machine(
            machine.carrier_rpm, machine.takeup_mm_per_min,
            spec.core.diameter_mm, spec.yarn.thickness_mm,
        )
        angle_source = "machine"
    else:
        angle = spec.target.braid_angle_deg
        angle_source = "target"

    theta = math.radians(angle)
    cover = cover_factor(
        spec.carriers, spec.yarn.width_mm, spec.core.diameter_mm, angle,
        spec.yarn.thickness_mm,
    )

    yarn_per_metre = 1.0 / math.cos(theta)
    length_m = spec.target.length_mm / 1000.0
    total_yarn_m = yarn_per_metre * length_m * spec.carriers

    # Picks: same-direction carrier crossings per unit length, per
    # A-A-59569's definition (P = C * tan(theta) / (2 * pi * D_c)).
    # This counts one yarn system's crossings, not every crossover point.
    picks_per_mm = (spec.carriers / 2) * math.tan(theta) / (math.pi * diameter_c)

    mass_g = None
    if spec.yarn.linear_density_tex is not None:
        # tex = grams per 1000 m of yarn
        mass_g = total_yarn_m * spec.yarn.linear_density_tex / 1000.0

    return BraidResult(
        name=spec.name,
        braid_angle_deg=angle,
        angle_source=angle_source,
        cover_factor=cover.total,
        per_direction_cover=cover.per_direction,
        per_direction_cover_uncapped=cover.per_direction_uncapped,
        jammed=cover.jammed,
        min_core_diameter_mm=cover.min_core_diameter_mm,
        centreline_diameter_mm=diameter_c,
        outer_diameter_mm=outer_diameter_mm(spec.core.diameter_mm, spec.yarn.thickness_mm),
        yarn_per_metre_per_carrier_m=yarn_per_metre,
        total_yarn_m=total_yarn_m,
        picks_per_mm=picks_per_mm,
        braid_mass_g=mass_g,
        axial_stiffness_index=math.cos(theta) ** 4,
    )


def mckibben_geometry(yarn_length_mm: float, turns: float, angle_deg: float) -> tuple[float, float]:
    """(length_mm, diameter_mm) of an ideal braided (McKibben) sleeve.

    Standard inextensible-yarn model: with yarn length b wound in n turns,
    L = b * cos(theta) and D = b * sin(theta) / (n * pi). Contraction of a
    muscle pressurised from rest angle theta0 to theta is
    1 - cos(theta)/cos(theta0). Friction and bladder elasticity are ignored.
    """
    theta = math.radians(angle_deg)
    length = yarn_length_mm * math.cos(theta)
    diameter = yarn_length_mm * math.sin(theta) / (turns * math.pi)
    return length, diameter
