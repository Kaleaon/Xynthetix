"""Xynthetix safety package: contact force limits model (v0.1.0).

Standard library only. Executable form of section 4 of
docs/safety-standards-personal-robots.md — see
docs/contact-force-limits-model.md for the validation table and
limitations. The underlying table is a secondary-source
reproduction of ISO/TS 15066 Annex A, not the standard itself.
"""

from .contact import (
    BODY_LOCATIONS,
    BODY_REGIONS,
    BodyLocation,
    BodyRegion,
    ContactCheck,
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
    summary,
    weight_equivalent_kg,
)

__all__ = [
    "BODY_LOCATIONS",
    "BODY_REGIONS",
    "BodyLocation",
    "BodyRegion",
    "ContactCheck",
    "check_contact",
    "deflection_at_limit_mm",
    "effective_robot_mass_kg",
    "energy_limit_j",
    "fraction_of_body_weight",
    "impact_force_n",
    "location",
    "max_relative_speed_m_s",
    "min_contact_area_cm2",
    "pressure_n_per_cm2",
    "reduced_mass_kg",
    "region",
    "series_spring_n_per_mm",
    "speed_floor_m_s",
    "speed_table",
    "summary",
    "weight_equivalent_kg",
]

__version__ = "0.1.0"
