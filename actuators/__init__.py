"""Xynthetix actuators package: knee-extensor actuator model (v0.1.0).

Standard library only. Executable form of
docs/knee-extensor-problem.md — see docs/knee-extensor-model.md
for the validation table and limitations.
"""

from .knee import (
    ClassVerdict,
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
    summary,
    summary_table,
    tcp_fibre_area_mm2,
    tcp_fibre_mass_kg,
    tendon_excursion_mm,
    tendon_force_n,
    units_needed,
)

__all__ = [
    "ClassVerdict",
    "dea_units",
    "electric_units",
    "hasel_electrode_area_cm2",
    "hasel_units",
    "hydraulic_force_n",
    "joint_torque_nm",
    "lever_penalty",
    "max_body_mass_kg",
    "mckibben_derated_force_n",
    "mckibben_units",
    "rest_length_mm",
    "sma_wires",
    "summary",
    "summary_table",
    "tcp_fibre_area_mm2",
    "tcp_fibre_mass_kg",
    "tendon_excursion_mm",
    "tendon_force_n",
    "units_needed",
]

__version__ = "0.1.0"
