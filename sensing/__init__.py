"""Xynthetix sensing package: tendon force sensing model (v0.1.0).

Standard library only. Executable form of
docs/tendon-force-sensing.md — see docs/tendon-force-sensing-model.md
for the validation table and limitations.
"""

from .tendon import (
    CantileverResult,
    body_data_rate_bps,
    cantilever,
    capstan_transmission,
    distal_tension_n,
    fbg_resolution_n,
    fbg_sensitivity_pm_per_n,
    fbg_temperature_error_n_per_c,
    fibre_axial_stiffness_n,
    headroom_fraction,
    hysteresis_band,
    identify_mu_theta,
    identify_mu_theta_uncertainty,
    max_loop_bandwidth_hz,
    muxed_sample_rate_hz,
    overload_capacity_n,
    proximal_tension_required_n,
    pulley_axle_force_n,
    sea_deflection_m,
    sea_displacement_resolution_needed_m,
    sea_resolution_n,
    sea_spring_for_resolution_n_per_m,
    summary,
    tension_from_torque_n,
    three_pulley_force_n,
    torque_from_tension_nm,
    utilisation,
)

__all__ = [
    "CantileverResult",
    "body_data_rate_bps",
    "cantilever",
    "capstan_transmission",
    "distal_tension_n",
    "fbg_resolution_n",
    "fbg_sensitivity_pm_per_n",
    "fbg_temperature_error_n_per_c",
    "fibre_axial_stiffness_n",
    "headroom_fraction",
    "hysteresis_band",
    "identify_mu_theta",
    "identify_mu_theta_uncertainty",
    "max_loop_bandwidth_hz",
    "muxed_sample_rate_hz",
    "overload_capacity_n",
    "proximal_tension_required_n",
    "pulley_axle_force_n",
    "sea_deflection_m",
    "sea_displacement_resolution_needed_m",
    "sea_resolution_n",
    "sea_spring_for_resolution_n_per_m",
    "summary",
    "tension_from_torque_n",
    "three_pulley_force_n",
    "torque_from_tension_nm",
    "utilisation",
]

__version__ = "0.1.0"
