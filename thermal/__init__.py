"""Xynthetix thermal package: power & thermal budget model (v0.1.0).

Standard library only. Executable form of
docs/power-thermal-budget.md — see docs/power-thermal-budget-model.md
for the validation table and limitations.
"""

from .budget import (
    Budget,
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

__all__ = [
    "Budget",
    "battery_for_day",
    "clo_heat_loss_w",
    "dry_heat_loss_w",
    "du_bois_area_m2",
    "evaporative_water_kg_per_h",
    "max_passive_rejection_w",
    "pack_mass_kg",
    "reference_body_budget",
    "runtime_hours",
    "series_pack_wh",
]

__version__ = "0.1.0"
