"""Xynthetix power & thermal budget model (v0.1.0).

Executable form of docs/power-thermal-budget.md: every number in that
note that is arithmetic (rather than a sourced measurement) is computed
here from the same formulas, so the note's worked budget can be
re-run, varied, and regression-tested instead of re-typed.

Standard library only. All functions take plain SI-ish units
(W, m^2, deg C, kWh, kg) and return floats unless noted.

What this model is NOT:
- not a transient thermal simulation (no thermal mass, no time
  constants, no controller dynamics);
- not a CFD / convection model: the combined coefficient h is an
  input taken from manikin measurements, valid for still indoor air;
- not a battery electrochemistry model: pack energy is nameplate
  times a usable fraction, cell choice is an input, not an output.

See docs/power-thermal-budget-model.md for the validation table
(doc number vs model output, row by row) and the open questions
the model inherits from the note.
"""

from dataclasses import dataclass

# --- Constants carried over from the budget note (docs/power-thermal-budget.md) ---

#: Combined convective + radiative coefficient, still indoor air,
#: from de Dear manikin work (note section 1.2). W/(m^2 K).
H_STILL_AIR_W_PER_M2_K = 7.8

#: Thermal resistance of one clo, m^2 K/W (note section 1.2).
CLO_M2_K_PER_W = 0.155

#: Latent heat of vaporisation of water, J/kg (note section 3.3).
WATER_LATENT_HEAT_J_PER_KG = 2_257_000.0

#: Pack-level specific energy planning figure, Wh/kg (note section 2.2).
PACK_SPECIFIC_ENERGY_WH_PER_KG = 180.0

#: Usable fraction of nameplate pack energy (note section 2.4).
USABLE_FRACTION = 0.8

#: Reference body: 75 kg, 1.75 m, room 21 deg C, skin 36 deg C (note section 0).
REFERENCE_AREA_M2 = 1.9
REFERENCE_MASS_KG = 75.0
REFERENCE_HEIGHT_M = 1.75
REFERENCE_ROOM_C = 21.0
REFERENCE_SKIN_C = 36.0


def du_bois_area_m2(mass_kg: float, height_m: float) -> float:
    """Body surface area (m^2) by the Du Bois formula.

    A = 0.202 * W^0.425 * H^0.725, W in kg, H in m.
    Note section 1.1: 70 kg / 1.73 m -> ~1.8 m^2; 75 kg / 1.75 m -> ~1.9 m^2.
    """
    if mass_kg <= 0 or height_m <= 0:
        raise ValueError("mass and height must be positive")
    return 0.202 * mass_kg ** 0.425 * height_m ** 0.725


def dry_heat_loss_w(area_m2: float, skin_c: float, ambient_c: float,
                    h_w_per_m2_k: float = H_STILL_AIR_W_PER_M2_K) -> float:
    """Dry (convective + radiative) heat loss from bare skin, W.

    q = h * A * dT. Note section 1.2: 1.9 m^2, 36 deg C skin, 21 deg C
    room -> ~222 W; 35 deg C skin, 24 deg C room -> ~163 W.
    """
    if area_m2 <= 0 or h_w_per_m2_k <= 0:
        raise ValueError("area and h must be positive")
    return h_w_per_m2_k * area_m2 * (skin_c - ambient_c)


def clo_heat_loss_w(area_m2: float, skin_c: float, ambient_c: float, clo: float,
                    h_w_per_m2_k: float = H_STILL_AIR_W_PER_M2_K) -> float:
    """Dry heat loss through a cover of ``clo`` clo over the skin, W.

    Series resistance: R = 1/h + clo * 0.155 m^2 K/W, q = A * dT / R.
    Note section 1.2: 1 clo at 36/21 deg C -> ~101 W; 2 clo -> ~65 W;
    1 clo at 35/24 deg C -> ~74 W. clo = 0 reproduces dry_heat_loss_w.
    """
    if area_m2 <= 0 or h_w_per_m2_k <= 0:
        raise ValueError("area and h must be positive")
    if clo < 0:
        raise ValueError("clo must be >= 0")
    resistance = 1.0 / h_w_per_m2_k + clo * CLO_M2_K_PER_W
    return area_m2 * (skin_c - ambient_c) / resistance


def max_passive_rejection_w(area_m2: float, skin_limit_c: float, ambient_c: float,
                            h_w_per_m2_k: float = H_STILL_AIR_W_PER_M2_K) -> float:
    """Most heat the skin can reject passively while staying at/below
    ``skin_limit_c``, W. Same q = h * A * dT, read the other way round.

    Note section 3.2: 37 deg C limit, 1.9 m^2 -> ~237 W at 21 deg C room,
    ~104 W at 30 deg C, ~30 W at 35 deg C. A negative result (room hotter
    than the skin limit) means passive rejection is impossible: the body
    gains heat from the room and must sweat or actively cool.
    """
    if area_m2 <= 0 or h_w_per_m2_k <= 0:
        raise ValueError("area and h must be positive")
    return h_w_per_m2_k * area_m2 * (skin_limit_c - ambient_c)


def evaporative_water_kg_per_h(heat_w: float) -> float:
    """Water evaporated per hour to reject ``heat_w`` by sweating, kg/h.

    m_dot = Q * 3600 / 2.257e6. Note section 3.3: 100 W -> ~0.16 kg/h.
    """
    if heat_w < 0:
        raise ValueError("heat to reject must be >= 0")
    return heat_w * 3600.0 / WATER_LATENT_HEAT_J_PER_KG


def series_pack_wh(series_cells: int, cell_nominal_v: float, cell_ah: float) -> float:
    """Nameplate energy of a series pack, Wh: series * V * Ah.

    Note section 2.3: Unitree G1, 13-series, 3.6 V, 9 Ah -> ~420 Wh.
    """
    if series_cells <= 0 or cell_nominal_v <= 0 or cell_ah <= 0:
        raise ValueError("series count, voltage and capacity must be positive")
    return series_cells * cell_nominal_v * cell_ah


def pack_mass_kg(pack_kwh: float,
                 wh_per_kg: float = PACK_SPECIFIC_ENERGY_WH_PER_KG) -> float:
    """Pack mass from nameplate energy at the planning specific energy.

    Note section 2.2: 1 kWh -> ~5.6 kg; 2.25 kWh -> ~12.5 kg.
    """
    if pack_kwh < 0 or wh_per_kg <= 0:
        raise ValueError("pack energy must be >= 0 and Wh/kg positive")
    return pack_kwh * 1000.0 / wh_per_kg


def runtime_hours(pack_kwh: float, avg_draw_w: float,
                  usable_fraction: float = USABLE_FRACTION) -> float:
    """Runtime in hours: usable energy / average draw.

    Note section 2.4: 2.25 kWh at 250 W -> 7.2 h; at 450 W -> 4 h.
    """
    if pack_kwh < 0 or avg_draw_w <= 0:
        raise ValueError("pack energy must be >= 0 and draw positive")
    if not 0 < usable_fraction <= 1:
        raise ValueError("usable fraction must be in (0, 1]")
    return pack_kwh * 1000.0 * usable_fraction / avg_draw_w


def battery_for_day(avg_draw_w: float, hours: float,
                    usable_fraction: float = USABLE_FRACTION,
                    wh_per_kg: float = PACK_SPECIFIC_ENERGY_WH_PER_KG
                    ) -> tuple[float, float]:
    """(nameplate_kwh, pack_mass_kg) needed for ``hours`` at ``avg_draw_w``.

    Note section 4: an 8 h day at 235 W needs 1.88 kWh usable ->
    2.35 kWh nameplate -> ~13 kg of battery. Every 10 W shaved off the
    average draw is worth ~0.55 kg on an 8 h day.
    """
    if avg_draw_w < 0 or hours < 0:
        raise ValueError("draw and hours must be >= 0")
    if not 0 < usable_fraction <= 1:
        raise ValueError("usable fraction must be in (0, 1]")
    usable_kwh = avg_draw_w * hours / 1000.0
    nameplate_kwh = usable_kwh / usable_fraction
    return nameplate_kwh, pack_mass_kg(nameplate_kwh, wh_per_kg)


@dataclass(frozen=True)
class Budget:
    """The note's worked reference-body budget (section 4), as numbers.

    Fixed lines are the note's stated values (estimates, labelled as
    such in the note); the skin-heating gross line is computed from
    clo_heat_loss_w so the budget moves if the cover or temperatures
    change. ``total_w`` and the runtimes are arithmetic on the lines.
    """

    compute_w: float = 30.0
    sensors_misc_w: float = 15.0
    actuation_avg_w: float = 120.0
    skin_heating_gross_w: float = 0.0  # filled by reference_body_budget()
    waste_heat_recovered_w: float = 60.0
    pumps_fans_w: float = 10.0
    conversion_losses_w: float = 20.0
    pack_kwh: float = 2.25

    @property
    def skin_heating_net_w(self) -> float:
        return self.skin_heating_gross_w - self.waste_heat_recovered_w

    @property
    def total_w(self) -> float:
        return (self.compute_w + self.sensors_misc_w + self.actuation_avg_w
                + self.skin_heating_net_w + self.pumps_fans_w
                + self.conversion_losses_w)

    def runtime_h(self, pack_kwh: float | None = None) -> float:
        return runtime_hours(self.pack_kwh if pack_kwh is None else pack_kwh,
                             self.total_w)

    def summary(self) -> str:
        lines = [
            "Reference-body budget (docs/power-thermal-budget.md section 4):",
            f"  compute            {self.compute_w:6.1f} W",
            f"  sensors + misc     {self.sensors_misc_w:6.1f} W",
            f"  actuation (avg)    {self.actuation_avg_w:6.1f} W",
            f"  skin heat, gross   {self.skin_heating_gross_w:6.1f} W",
            f"  - waste recovered  {self.waste_heat_recovered_w:6.1f} W",
            f"  skin heat, net     {self.skin_heating_net_w:6.1f} W",
            f"  pumps + fans       {self.pumps_fans_w:6.1f} W",
            f"  conversion losses  {self.conversion_losses_w:6.1f} W",
            f"  TOTAL              {self.total_w:6.1f} W",
            f"  runtime on {self.pack_kwh} kWh pack: {self.runtime_h():.1f} h",
        ]
        return "\n".join(lines)


def reference_body_budget(area_m2: float = REFERENCE_AREA_M2,
                          skin_c: float = REFERENCE_SKIN_C,
                          ambient_c: float = REFERENCE_ROOM_C,
                          clo: float = 1.0,
                          pack_kwh: float = 2.25) -> Budget:
    """The note's section 4 budget, with the skin-heating gross line
    computed from the cover/temperature inputs instead of typed in.

    Defaults reproduce the note: ~101 W gross heating, ~41 W net,
    ~236 W total (the note rounds its ~100 W gross / ~40 W net lines
    to ~235 W total), ~7.6 h on the 2.25 kWh pack.
    """
    gross = clo_heat_loss_w(area_m2, skin_c, ambient_c, clo)
    return Budget(skin_heating_gross_w=gross, pack_kwh=pack_kwh)
