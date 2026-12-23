"""Xynthetix braid package: .braid spec loading + reference simulator (v0).

Standard library only. See docs/braid-spec.md for the format and for the
model limitations that apply to every number this package produces.
"""

from .spec import BraidSpec, SpecError, load_spec
from .geometry import BraidResult, CoverResult, simulate, mckibben_geometry
from .schedule import (
    MachineProfile, ScheduleError, Segment, build_schedule, load_profile,
    validate_schedule, write_schedule,
)

__all__ = [
    "BraidSpec",
    "SpecError",
    "load_spec",
    "BraidResult",
    "CoverResult",
    "simulate",
    "mckibben_geometry",
    "MachineProfile",
    "ScheduleError",
    "Segment",
    "build_schedule",
    "load_profile",
    "validate_schedule",
    "write_schedule",
]

__version__ = "0.3.0"
