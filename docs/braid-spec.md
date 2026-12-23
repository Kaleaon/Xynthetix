# The `.braid` Specification — v0

**Status:** Draft v0 — 2026-10-30
**Implementation:** `braid/` (Python reference simulator)
**Examples:** `examples/`

A `.braid` file describes one braiding job completely enough that (a) the
simulator can predict the resulting braid's geometry and first-order
mechanics, and (b) a braiding machine can be scheduled from it: carrier
count, track, materials, core, and the take-up profile. It is the file
format at the centre of the design-to-braid pipeline — the open counterpart
to the proprietary "slicer" step in closed tissue-braiding platforms.

## Format

JSON (`.braid.json`). JSON was chosen for v0 over YAML for one reason: the
reference implementation must run on the Python standard library alone.
The schema is field-for-field identical if a YAML serialisation is added
later.

## Fields

| Field | Type | Required | Meaning |
|---|---|---|---|
| `spec_version` | int | yes | Format version. Currently `0`. |
| `name` | string | yes | Human-readable job name. |
| `carriers` | int | yes | Total carrier count. Must be even; half run clockwise, half counter-clockwise in a standard biaxial maypole braid. |
| `yarn` | object | yes | See below. |
| `yarn.material` | string | yes | Free text, e.g. `"PET"`, `"UHMWPE"`, `"silicone-coated fibreglass"`. |
| `yarn.width_mm` | number | yes | Effective yarn width (flat width for tapes/ribbons, diameter for round yarns) in millimetres. Drives cover factor. |
| `yarn.thickness_mm` | number | no | Yarn thickness (radial build) in millimetres. For round yarns this equals `width_mm`; for flat tapes it is much smaller. Drives the centreline-diameter convention (see Derived quantities) and the finished outer diameter. When absent, geometry is evaluated at the bare core diameter, exactly as in the original v0. |
| `yarn.linear_density_tex` | number | no | Yarn size in tex (g/km). Used for mass estimates. |
| `yarn.modulus_gpa` | number | no | Young's modulus of the yarn material. Used only for the first-order stiffness estimate. |
| `core` | object | yes | The mandrel / skeletal core the braid is laid over. |
| `core.diameter_mm` | number | yes | Core outside diameter in millimetres. v0 assumes a circular cross-section (see Limitations). |
| `target` | object | yes | What the job is trying to produce. |
| `target.braid_angle_deg` | number | yes | Desired braid angle in degrees, measured between the yarn and the braid (core) axis. Valid range (0, 90); practical maypole range ~20–70. |
| `target.length_mm` | number | yes | Finished braid length in millimetres. |
| `machine` | object | no | Machine-side parameters, when known. |
| `machine.carrier_rpm` | number | no | Carrier rotation rate about the main axis, rev/min. Together with take-up speed this *determines* the as-built braid angle. |
| `machine.takeup_mm_per_min` | number | no | Take-up (axial draw-off) speed. Together with carrier rpm this determines the as-built braid angle. |

## Derived quantities (simulator outputs)

Given the spec, the reference simulator computes:

- **Yarn-centreline diameter** — `D_c = D + t` (core diameter plus
  yarn thickness), the diameter the yarn path actually runs on. When
  `thickness_mm` is absent, `D_c = D`. The cable-shield standards bound
  is `D + 2t`; a real braid lies between `D + t` and `D + 2t`
  depending on nesting and flattening. All geometry below is evaluated
  at `D_c`.
- **Finished outer diameter** — `D + 2t`, reported when thickness is
  known; the answer to "how thick is the finished braid?".
- **As-built braid angle** — if machine parameters are present,
  `tan θ = (carrier surface speed at the yarn centreline) / (take-up
  speed)`, where carrier surface speed = carrier rpm × π × `D_c`. If
  machine parameters are absent, the target angle is used. θ is always
  measured from the braid axis — keep that convention attached to any
  angle exported to a machine schedule or another tool, because part of
  the wider literature measures from the circumferential direction.
- **Cover factor** — fraction of the core surface covered by yarn,
  from the standard two-system overlap model:
  per-direction coverage `f = (N/2 · w) / (π · D_c · cos θ)` (capped at 1),
  total `K = 1 − (1 − f)²`. The **uncapped** `f` is always reported
  alongside: `f > 1` is the jamming condition — the yarns cannot all lie
  in one layer at that angle on that core — and is flagged as JAMMED
  with the minimum single-layer core diameter
  `D_min = N·w / (2π cos θ)`. The literal published `K` formula is
  non-monotonic past `f = 1`, so the cap is kept for `K` and the
  infeasibility is reported, not hidden. See Limitations.
- **Yarn consumption** — metres of yarn per metre of finished braid
  = `1 / cos θ` per yarn, × carrier count for the whole braid.
- **Picks per unit length** — same-direction carrier crossings per
  millimetre along the axis, `P = (N/2) · tan θ / (π · D_c)`, per the
  A-A-59569 definition. This counts one yarn system's crossings, not
  every crossover point on the braid.
- **Braid mass** — when `linear_density_tex` is present:
  yarn length × tex for all carriers.
- **First-order axial stiffness index** — a normalised estimate scaling
  with `cos⁴ θ` (the classical angle-ply transform). A *comparison*
  index between specs, not an engineering modulus. See Limitations.
- **McKibben geometry helpers** — for actuator work: given inextensible
  yarn length and turn count, length and diameter of a braided sleeve as
  functions of its current braid angle (`L = b·cos θ`,
  `D = b·sin θ / (n·π)`), from which contraction follows.

## Validation rules (enforced by the reference loader)

- `spec_version` must be `0`.
- `carriers` must be a positive even integer ≥ 4.
- All dimensions must be positive; `braid_angle_deg` must be in (5, 85)
  for v0 — outside that range the geometry model is not meaningful.
- Unknown top-level fields are rejected in v0. Strictness now prevents
  silent divergence between implementations later.

## Limitations — read before trusting a number

v0 is a geometry model, not a physics engine. Known gaps, in the order we
intend to close them:

1. **Circular cores only.** Real skeletal cores are not round. An
   arbitrary-cross-section model (perimeter-based, then full surface
   mapping) is the Phase 0 follow-on.
2. **Cover factor is the ideal-helix model.** It ignores yarn flattening,
   nesting between layers, and friction-driven angle drift at the fell
   point. Treat it as ±10–15% until the Phase 0 physical validation
   (three hand-braided samples) says otherwise — and note the *direction*
   of the bias, from Rawal et al.'s own measured check of these same
   formulas: against physical braids this model family **over-predicts
   braid angle (up to ~+15% at high take-up speeds) and under-predicts
   cover factor (up to ~−25%, because real low-twist yarns flatten and
   cover more)**. Yarn consumption is a lower bound: crimp adds a
   sub-percent to few-percent length term the model omits by design.
3. **Stiffness is an index, not a prediction.** Real braided-sleeve
   stiffness depends on inter-yarn friction and jamming at high cover
   factors, which v0 does not model. The Phase 2 angle-sweep dataset
   exists precisely to replace this index with measured curves.
4. **No tension model.** Carrier tension consistency is the known #1
   quality variable in DIY braiding; v0 assumes it away. A tension field
   (and per-carrier settings in the spec) is planned for v1.
5. **Single layer, biaxial only.** Triaxial (axial inlay) yarns and
   multi-layer braids are v1+. A spec whose per-direction coverage
   exceeds 1 is reported JAMMED rather than simulated as a second
   layer — flattening, nesting, or a second layer is real physics the
   model does not contain.

## Changes — 2026-11-29 (simulator 0.2.0, spec still v0)

Implements validation recommendations R1–R5 from
[docs/braid-geometry-validation.md](braid-geometry-validation.md)
(see its §7 addendum for the verified numbers). New optional field
`yarn.thickness_mm`; geometry now evaluated at the yarn-centreline
diameter `D + t`; jamming reported with uncapped coverage and
`D_min`; picks defined as same-direction carrier crossings; finished
outer diameter reported; physical-bias direction stated in
Limitations §2 above. `spec_version` stays `0`: the new field is
optional, and files without it reproduce their original numbers
exactly. `cover_factor()` now returns a `CoverResult` (total,
per-direction, uncapped, jammed flag, `D_min`) instead of a tuple,
and `BraidResult` gains centreline/outer diameter, uncapped cover,
jam flag, and `D_min` fields.

## Carrier schedules (derived artifact, schedule v1)

A `.braid` file describes the job; a `.schedule.json` file commands a
machine to run it. The schedule is *derived, never authored*: it is
generated from a spec plus a machine profile (`machines/*.json`) plus a
list of angle segments, names the spec file and its SHA-256 so a stale
schedule is detectable, and carries its validation results with it.
Design and rationale: [carrier-schedule-design.md](carrier-schedule-design.md);
implementation: `braid/schedule.py` (2026-12-23).

```
python -m braid.schedule examples/round-yarn-tube-sleeve.braid.json \
    machines/diy-8gear-ring.json \
    --segment '200:35:lead-in, open braid' \
    --segment '600:45:main body' \
    --segment '200:55:close, dense end' \
    --out examples/round-yarn-tube-sleeve.schedule.json
```

Each segment is one target angle over one length at a commanded carrier
orbit speed; the emitter derives the take-up speed
(`π·D_c·rpm / tan θ`), lay length, duration, expected cover, picks, and
yarn use. Angles are labelled `from_braid_axis_deg` in the header and on
every segment — part of the literature (and at least one vendor's
software by default) measures from the circumferential direction, and a
silent convention flip reads as a ~40° error at 45°.

Before writing, the emitter runs validation rules V1–V10 (design note
§5): angle range, jamming, carrier occupancy against the declared deck,
machine limits, bobbin yarn, transition length, convention labelling,
speed/angle consistency (recompute the deposited angle from the emitted
speed pair; fail over 0.1° off target), length totals, and reverse
capability. Failures are not written at all — the operator gets the
failure list, not a file that looks valid. Warnings travel in the file:
placeholder machine limits, an unstated bobbin capacity, and the
uncalibrated 25 mm transition allowance all say so in
`validation.warnings` rather than being silently assumed.

Scope limits, stated in every emitted file's `assumptions` block:
constant circular core, single-layer biaxial braid, open-loop speeds
(no braid-point feedback, no take-up slip compensation), and the
horn-gear ratio `orbit = horn-gear × 2/G` as a stated assumption not yet
confirmed on a second machine. `tension_target_cN` is present and null
until a machine in scope can command or report tension. The schedule
commands motion, never safety; a profile declares the safety functions
the machine actually has (the shipped DIY profile declares none,
because none have been demonstrated).

This is not a spec revision: `spec_version` stays `0`, and no `.braid`
field changed. The golden example is
`examples/round-yarn-tube-sleeve.schedule.json`, pinned byte-for-byte
(as parsed JSON) by `tests/test_schedule.py` against the design note's
§4.3 worked table.

## Versioning

Breaking field changes bump `spec_version`. The loader must refuse a
version it does not implement rather than guess.
