# Power & Thermal Budget — Executable Model

**Status:** model note, 2026-12-06 (Sunday build & verify, serving the
skin / power / thermal workstream). Companion to
[power-thermal-budget.md](power-thermal-budget.md): that note is the
research; this page and `thermal/` are the same numbers made runnable.

**What was built.** A standard-library-only Python package,
`thermal/`, that computes every arithmetic result in the budget note
from the same formulas, plus a test suite (`tests/test_thermal.py`)
that pins each of the note's headline numbers. Run it:

```
python -m thermal                      # prints the reference-body budget
python -m unittest discover -s tests   # 21 braid tests + 32 thermal tests
```

**What it computes.** `thermal/budget.py` — one function per formula
in the note, with the note's section cited in each docstring:

| Function | Note section | What it does |
|---|---|---|
| `du_bois_area_m2(mass, height)` | §1.1 | Body surface area, 0.202·W^0.425·H^0.725 |
| `dry_heat_loss_w(area, skin, ambient, h)` | §1.2 | Bare-skin loss, q = h·A·ΔT |
| `clo_heat_loss_w(area, skin, ambient, clo, h)` | §1.2 | Loss through a cover, series resistance 1/h + 0.155·clo |
| `max_passive_rejection_w(area, limit, ambient, h)` | §3.2 | Most heat the skin can shed while staying at/below the touch limit |
| `evaporative_water_kg_per_h(watts)` | §3.3 | Sweat cost, 2,257 kJ/kg latent heat |
| `series_pack_wh(series, volts, ah)` | §2.3 | Nameplate pack energy |
| `pack_mass_kg(kwh, wh_per_kg)` | §2.2 | Pack mass at the 180 Wh/kg planning figure |
| `runtime_hours(kwh, draw_w, usable)` | §2.4 | Runtime at 80% usable energy |
| `battery_for_day(draw_w, hours, ...)` | §4 | Nameplate kWh + pack kg for a working day |
| `reference_body_budget(...)` | §4 | The worked reference-body budget as a `Budget` dataclass |

**Validation — doc number vs model output.** Every row below is
covered by a test that recomputes the expected value from the
formula in the note, independently of the model code:

| Check (note §) | Doc number | Model output |
|---|---|---|
| Du Bois, 70 kg / 1.73 m (§1.1) | ~1.8 m² | 1.83 m² |
| Du Bois, 75 kg / 1.75 m (§1.1) | ~1.9 m² | 1.90 m² |
| Bare skin, 36 °C / 21 °C (§1.2) | ~222 W | 222.3 W |
| Bare skin, 35 °C / 24 °C (§1.2) | ~163 W | 163.0 W |
| 1 clo, 36 °C / 21 °C (§1.2) | ~101 W | 100.6 W |
| 2 clo, 36 °C / 21 °C (§1.2) | ~65 W | 65.0 W |
| 1 clo, 35 °C / 24 °C (§1.2) | ~74 W | 73.8 W |
| Passive rejection, 21 °C room (§3.2) | ~237 W | 237.1 W |
| Passive rejection, 30 °C room (§3.2) | ~104 W | 103.7 W |
| Passive rejection, 35 °C room (§3.2) | ~30 W | 29.6 W |
| Evaporative, 100 W (§3.3) | ~0.16 kg/h | 0.1595 kg/h |
| G1 pack, 13s × 3.6 V × 9 Ah (§2.3) | ~420 Wh | 421.2 Wh |
| Pack mass, 1 kWh / 2.25 kWh (§2.2) | ~5.6 / ~12.5 kg | 5.56 / 12.50 kg |
| Runtime table, all 12 rows (§2.4) | 0.75–36 h | match to 0.1 h |
| 8 h day at 235 W (§4) | 2.35 kWh, ~13 kg | 2.35 kWh, 13.06 kg |
| 10 W shaved off an 8 h day (§4) | ~0.55 kg | 0.56 kg |
| Reference budget total (§4) | ~235 W | 235.6 W |
| Reference runtime, 2.25 kWh (§4) | ~7.7 h | 7.6 h |
| Sleep variant, ~85 W (§4) | ~21 h | 21.2 h |
| Hard-work variant, 450 W (§4) | 4 h | 4.0 h |

**The one rounding difference, stated plainly.** The note rounds its
skin-heating gross line to "~100 W" and its net line to "~40 W",
giving a "~235 W" total and "~7.7 h" runtime. The model computes the
gross line instead of rounding it (100.6 W), so its total is 235.6 W
and its runtime 7.6 h. Both are the same arithmetic; the model's
figures are the unrounded ones, and the tests pin them within 1 W /
0.1 h of the note's rounded figures. If a future pass revises the
note's inputs (different h, different clo, different body), the model
moves with them and the tests say so.

**What the model found while being built.** Nothing in the note's
arithmetic failed — all 12 runtime-table rows, all five heat-loss
rows, and all three rejection rows reproduce. Two properties worth
recording because they fall out of the formulas, not the prose:

- **One clo is worth ~121 W at reference conditions, not ~50–60 W
  per clo as §1.4 phrases it.** The 50–60 W figure is the *marginal*
  saving of the second clo (101 W → 65 W = 36 W) averaged loosely;
  the first clo saves 222 − 101 = 121 W. The doc's "roughly 50–60 W"
  understates the first clo. The test
  `test_cover_saves_roughly_half_per_clo` pins the 121 W first-clo
  saving; the note's §1.4 wording stands as a loose average, and
  this page records the precise split: first clo −121 W, second clo
  −36 W.
- **The budget is dominated by its softest line.** Of the 235.6 W
  total, the 120 W actuation line is the note's own softest number
  (§5: "measured (not estimated) average actuation power ... is the
  softest number in §4"). Varying it ±30 W moves the 8 h-day battery
  by ±1.7 kg — more than any heating or compute assumption in the
  budget. That is the measurement to buy first.

**Limitations (inherited from the note, not fixed here).**

- Steady-state only: no thermal mass, no warm-up transient, no
  controller dynamics. A body that starts cold costs more than this
  budget says until it reaches temperature.
- Still indoor air: h = 7.8 W/(m²·K) is a manikin value for still
  air. Moving air, wind, or a body in motion raises h and the loss.
- One area, one temperature: the model treats the whole skin at one
  temperature under one clo value. Zoned heating (§1.4) needs a
  per-zone version of `clo_heat_loss_w` summed over zones — the
  natural next step, not built yet.
- No solar gain, no metabolic equivalent, no battery self-heating
  under discharge, no coolant-loop temperature drop: the 60 W waste
  recovery line is an input, not a computed quantity. The loop's
  collectable fraction is the open question §5 already names.
- Pack energy is nameplate × usable fraction; cell choice, C-rate,
  and temperature derating are inputs, not outputs.

**Next steps for this model (not done today).**

1. Per-zone budget: split the 1.9 m² into contact zones (torso,
   hands, face) with their own skin temperatures and clo values,
   and sum — the zoning case §1.4 argues for but never prices.
2. Hot-room variant: the §3.2 rejection curve plus the evaporative
   water budget as a function of ambient temperature, so the
   >30 °C case §5 names becomes a computed operating envelope.
3. Feed the actuation line from a measured source when one exists
   (the §5 open question) instead of the 120 W estimate.

## Sources

No new external sources were opened for this build: every number
comes from docs/power-thermal-budget.md, whose own 19 sources are
cited there. The validation above is arithmetic against that note,
not new research.
