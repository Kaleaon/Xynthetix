# Knee-extensor actuator model — the note as runnable code

**Date:** 2026-12-27 (Sunday — build & verify, artificial muscles)
**Code:** `actuators/` (`knee.py`, `__init__.py`, `__main__.py`),
tests in `tests/test_actuators.py`.
**Source note:** [knee-extensor-problem.md](knee-extensor-problem.md)
(2026-11-30), which carries every citation. This model adds no new
external sources; it makes the note's arithmetic executable and
derives four findings from the note's own inputs.

Run it: `python -m actuators` from the repo root prints the demand,
the stroke filter, the per-class verdicts with computed counts, and
the derived findings. `python -m unittest discover -s tests` runs
the suite (162 tests at filing: 139 existing + 23 new).

## What the model computes

- **Demand conversions** — tendon force from joint torque at a
  moment arm, tendon excursion over 0–120° flexion, actuator rest
  length from usable strain, ceiling unit counts.
- **Per-class worked figures** — AK10-9 electric units at peak and
  rated torque; hydraulic force `F = P·A`; DMSP McKibben counts;
  HASEL stack count and electrode area at 0.3 MPa; DEA counts at
  the 87 N record, the 66 N tensile record, and the 32.82 N
  commercial stack; TCP fibre area at 22 MPa and fibre mass from
  2.48 kJ/kg specific work; SMA wire count.
- **The §4 summary table**, with every count computed rather than
  typed, so the table cannot drift from the inputs.

## Validation — note number vs model output

| Note figure | Model output | Match |
|---|---|---|
| 116/150/200/300/350 Nm → 2,522/3,261/4,348/6,522/7,609 N @ 46 mm | same | exact to rounding |
| Same torques @ 40 mm → 2,900/3,750/5,000/7,500/8,750 N | same | exact |
| Excursion 0–120° ≈ 96 mm | 96.3 mm | note rounded |
| Rest lengths 384/457/873/960/2,400 mm | 385/459/876/963/2,409 mm | note used rounded 96 mm excursion; model uses 96.3 mm |
| 4× AK10-9 peak = 212 Nm, 3.76 kg; 12× rated = 11.3 kg | 4 units / 3.76 kg; 12 / 11.28 kg | yes |
| 25 mm bore @ 210 bar: 10,308 N → 474 Nm; @ 100 bar 226 Nm; 32 mm @ 210 bar 777 Nm | same | yes |
| 1× DMSP-40 = 276 Nm, ~136 g/400 mm; 3× DMSP-20 = 207 Nm; 7× DMSP-10 = 203 Nm | same | yes |
| 172 HASEL triple-stacks; 145 cm² at 0.3 MPa | 172; 144.9 cm² | yes |
| DEA 50 / 66 / 133 units | same | yes |
| TCP 198 mm² (~16 mm bundle), 81 g fibre | 197.6 mm² (15.9 mm), 80.6 g | yes |
| SMA 125 wires, 500 A, ~20.6 kW | same (per-wire 164.8 W derived from the note's bundle total) | yes |

No correction to the note fell out of the build: every worked
figure reproduces. The one systematic offset is the excursion
rounding above, which moves rest lengths by <0.5% and no verdict.

## Derived findings (new arithmetic, note's inputs only)

1. **The flexed moment arm eats the McKibben margin.** The note
   designs at the measured 46 mm arm, but its own MRI citation
   puts the arm at 36.2 mm at 60° flexion. At 36.2 mm the 200 Nm
   reference needs 5,525 N (+27%): DEA 50 → 64 units, HASEL
   172 → 219, SMA 125 → 158 wires, and one DMSP-40 still passes
   but its force margin falls from 38% to 9%. Any tendon-routed
   design must be sized at the flexed arm, not the headline arm —
   or the routing must hold the arm near 46 mm through flexion,
   which is then a stated design requirement, not an accident.
2. **At measured derating, the McKibben count is two, not one.**
   The note's only measured DMSP point is a DMSP-10 delivering
   235 N against 630 N theoretical (37%). Applying that fraction
   to the DMSP-40 — an extrapolation, labelled as such in the
   code — gives ~2,238 N ≈ 103 Nm, so the honest planning count
   for one knee is 2 units with ~3% margin, not 1 unit with 38%.
   This sharpens the note's own caveat ("budget the mid-stroke
   force") into a number, and it makes the mid-stroke force curve
   the single measurement that decides whether the soft knee is
   a one-muscle or two-muscle design.
3. **The lever penalty, priced.** Classes that cannot fit a thigh
   direct-drive need a lever, which multiplies force demand by
   excursion ÷ available stroke. In a 400 mm package: TCP ×1.15,
   DEA ×2.19, HASEL ×2.41, SMA ×6.02 (McKibben ×1.00 — it fits).
   Levered counts at record forces: DEA 110 units, HASEL 414,
   SMA 748 wires. TCP is the interesting edge: the note calls it
   "borderline", and exactly so — 21% of even a 450 mm package
   is 94.5 mm of stroke against 96.3 mm of excursion, a ×1.02
   penalty. TCP needs either a slightly longer package, a
   slightly larger strain, or a near-unity lever; it does not
   quite fit as filed.
4. **Body-mass ceilings at the design point.** If the reference
   peak scales at 2.0 Nm/kg (the note's per-kg band, linear
   form; see [scaling-laws-body-size.md](scaling-laws-body-size.md)
   for the full treatment), 4× AK10-9 at peak caps at a 106 kg
   body and one DMSP-40 at 138 kg — but only 109 kg at the
   flexed 36.2 mm arm. The electric baseline as filed has ~6%
   mass headroom over the 100 kg reference; a heavier body
   needs a fifth unit or the unverified 120 Nm class.

## Limitations

Inherited from the note, plus the model's own:

- Single-point demand (200 Nm peak), no torque–angle curve, no
  gait dynamics; the flexed-arm finding is a two-point check,
  not a curve.
- Unit counts are force counts. Packaging, routing, fittings,
  compressors, power packs, and drive electronics are the note's
  stated gaps and remain unmodelled.
- The derating fraction comes from one measured DMSP-10 point in
  a secondary test; applying it to the DMSP-40 is an assumption
  the bench experiment in the note (§5 item 2) exists to replace.
- Thermal duty (motor rated torque, TCP/SMA heating and cooling)
  is out of scope here; see the note and
  [tcp-deep-dive.md](tcp-deep-dive.md).

## Next steps this enables

- Re-run the verdicts the day a mid-stroke DMSP-40 curve, a
  verified AK80-64 datasheet figure, or a wearable compressor
  mass lands — each is one constant in `knee.py`.
- Extend the demand side to a torque–angle curve once a sourced
  moment-arm-vs-angle table is in the repo, replacing finding
  1's two-point check.
