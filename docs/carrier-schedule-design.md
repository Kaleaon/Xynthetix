# Carrier Schedule Design — Can the Simulator Emit a Machine-Ready Schedule?

**Status:** Design note — 2026-12-02 (Wednesday rotation: braiding & woven tissue)
**Scope:** the open backlog item "Carrier schedule output: can the simulator
emit a machine-ready carrier / take-up schedule? Design note first, code
second." This note answers the design question only. No simulator code was
changed in this run; the implementation plan is §7.
**Companion docs:** [`braid-spec.md`](braid-spec.md) (spec v0),
[`braid-geometry-validation.md`](braid-geometry-validation.md) (the
relations this note builds on),
[`maypole-braider-prior-art.md`](maypole-braider-prior-art.md) (the
machines this schedule would drive),
[`braidpy-evaluation.md`](braidpy-evaluation.md) (the adjacent tooling).

## 0. Verdict up front

Yes — for a constant-diameter, single-layer, biaxial maypole braid, the
simulator already computes everything a schedule needs except the
machine's own transmission numbers. The one-line version: a schedule is
a list of segments, each naming a braid angle and a length; the emitter
turns each angle into a (carrier speed, take-up speed) pair through the
relation the simulator already implements, checks each segment against
the jamming, occupancy, and limit rules, and writes the result as
versioned JSON. What the simulator cannot do today, and must not
pretend to do, is speak for a specific machine: horn-gear rpm is not
carrier-orbit rpm, take-up speed on a screen is not product advance on
the floor, and the angle that leaves the fell point is not the angle the
ideal helix predicts. Those three gaps are machine knowledge, not
geometry, and the schedule format is designed to carry them as explicit
machine-profile fields rather than bury them as hidden constants.

A second finding from the research: there is no published standard or
open format for a machine-readable braiding schedule. Weaving has one —
WIF, the Weaving Information File, in continuous use since the 1990s,
which computerized looms read directly — and braiding has nothing
comparable. The nearest things are proprietary: Herzog's CAB design
software (whose legacy designs are individual JSON files), the
Braidsim/TexMind toolchain (whose machine-control output format is not
published), and vendor PLC setpoints entered by hand on a touch panel.
So this design is not adopting a standard; it is proposing the first
open one, deliberately small, with the parts it cannot yet specify
marked as machine-profile gaps instead of invented.

## 1. What the simulator already knows

Grounding first — everything in this section is read off the code and
docs in this repo, not assumed.

**Spec v0 (`braid/spec.py`, `docs/braid-spec.md`).** A `.braid` file
carries `carriers` (even, ≥ 4), `yarn` (material, width, optional
thickness / tex / modulus), `core.diameter_mm`, `target` (angle,
length), and an optional `machine` section with exactly two fields:
`carrier_rpm` and `takeup_mm_per_min`. The spec defines `carrier_rpm`
as the carrier rotation rate about the main axis — the carrier-orbit
rate, not the horn-gear rate. That distinction matters in §3 and §4
and is the single easiest place for a schedule to go wrong by a
factor of four.

**Geometry (`braid/geometry.py`, simulator 0.2.0).** Given a spec the
simulator computes, all at the yarn-centreline diameter `D_c = D + t`:

- as-built angle from machine speeds, `tan θ = (carrier rpm × π × D_c)
/ take-up`, or the target angle when no machine speeds are given;
- cover factor `K = 1 − (1 − f)²` with per-direction `f = N·w /
  (2π·D_c·cos θ)`, the uncapped `f` reported alongside, and a JAMMED
  flag with `D_min = N·w / (2π·cos θ)` when `f > 1`;
- yarn consumption `1 / cos θ` per carrier per metre of braid, totalled
  over all carriers, and mass from tex;
- picks per mm, `(N/2)·tan θ / (π·D_c)`, defined as same-direction
  carrier crossings per mm (the A-A-59569 definition);
- centreline and outer (`D + 2t`) diameters;
- a comparison-only axial stiffness index, `cos⁴ θ`.

**Validation (`docs/braid-geometry-validation.md`).** Every one of
those relations was checked term-for-term against the published
literature and matches: the machine-angle relation is Rawal, Potluri
& Steele's `θ = tan⁻¹(ωr/v)`; the cover relation is the Potluri form
restated in the composites literature; picks follow the cable-shield
standards (ANSI/SCTE 51, A-A-59569). The same document records the
physical bias the schedule must carry forward honestly: against real
braids this model family over-predicts angle (up to ~+15% at high
take-up) and under-predicts cover (up to ~−25%), because real yarns
flatten and slip at the fell point. A schedule emitted from ideal
geometry is therefore a first-order command, not a guarantee — §5
says so in the file itself.

**Examples (`examples/`).** Four `.braid.json` files exist. Two carry
machine speeds: `tube-sleeve` (16 carriers, 10 mm core, 1.0 mm yarn,
12 rpm / 377 mm·min⁻¹ → 45.0°) and `round-yarn-tube-sleeve` (same job
with `thickness_mm: 1.0` → centreline 11 mm, 47.7°, K = 0.570, picks
0.255/mm). The other two (`finger-tendon`, `mckibben-sleeve`) carry
target angles only and no machine section. The worked schedule in §4
is built on `round-yarn-tube-sleeve`, because it is the only example
with both a machine point and a known yarn thickness — the two facts a
schedule needs.

## 2. How real maypole braiders are driven

### 2.1 The mechanism: horn gears hand carriers around a ring

A maypole braider is a closed train of meshing horn gears under a
track plate. Carriers sit in slots cut into the horn gears and are
handed from one gear to the next as the teeth mesh; that handover is
the whole mechanism — no cam, chain, or separate drive per position
is needed for the carriers to circle the deck indefinitely. Because
adjacent gears counter-rotate, adjacent carriers travel in opposite
directions, and the two families cross at the braiding point above the
centre of the deck. Four slots per horn gear is the industrial norm:
a 2026 rotary-tunnel-braider study uses 96 horn gears × 4 slots (192
carriers maximum), a radial braider in the dynamics literature runs 88
× 4 (176 carriers), and the Centexbel industrial installation runs
256 horn gears in four rings, each with 4 carrier slots plus one extra
slot for an axial inlay yarn. Occupancy patterns are named and
standard — 1F1E (one slot full, one empty, alternating) is the usual
half-loading, alongside 2F2E and 1F3E — and a six-pocket driver
produces a 3-over/3-under braid instead of the conventional
2-over/2-under from four-pocket drivers, so slot count is a braid
architecture choice, not just a capacity choice. The track itself
follows approximately the pitch lines of the horn gears and crosses
exactly where the gears mesh.

Two consequences for a schedule follow immediately. First, the
carrier-orbit rate the geometry needs is not the horn-gear rate the
vendor quotes: a carrier spends roughly half a horn-gear turn on each
gear (it enters at one mesh point and leaves at the other, about 180°
around the gear), so for a ring of `G` horn gears, carrier-orbit rpm
≈ horn-gear rpm × 2 / G. That is a derived relation, not a vendor
statement — §3.3 checks it against a vendor's own numbers before
relying on it. Second, the interlacement pattern is fixed by the deck
setup (gear count, slot count, occupancy), not by anything a schedule
can command per revolution: a schedule sets speeds and lengths, and
the deck decides the pattern. A schedule that claims to set the
interlacement on a fixed-track machine is over-claiming.

### 2.2 The two speeds that set the angle — and which one the machine shows

The braid angle is set by exactly two speeds: how fast the carriers
orbit, and how fast the product is drawn away. Long's textbook states
it plainly: the angle is calculated from machine speed and mandrel
diameter, and by varying the take-up speed, variable angles can be
induced; the practical range is about 20–70° (the book's own text
gives the interlacing angle as double that, a convention trap §5
guards against). Industrial machines expose this in one of two ways.
Herzog's rope braiders list "Electronic lay length control PLC" with
a graphic touch panel and product data management, and "infinitely
variable speed control"; the take-off is a driven disc (Ø 500 mm on
the SE 1/12-266) with an auxiliary take-off and clutch. DRATEX's 2450
cable braider quotes its take-up as "pull-off per bobbin revolution
(pitch) 6–120 mm, infinitely variable", with a digital preset and
readout and a 915 mm capstan — pitch, not speed, is the setpoint
there. Steeger's K80-16 vertical braider advertises IMC controls with
an HMI for "programming and monitoring of braiding parameters" and
KL80D carriers for tension consistency. Wardwell's B10-24H cable
braider, as specified in a US Air Force statement of need, is simpler
still: a direct-drive variable-speed motor with a foot pedal and a
start / jog / stop / E-stop station — speed is set by the operator's
foot, and there is no stored program at all.

The DIY record is thinner. Fraens' 12-carrier machine drives its
take-off with a worm gear mechanically coupled to the main drive, and
the braid angle is set by swapping the gear ratio — slower take-off
gives a closed braid, faster an open one — fixed once the gears are
chosen, open-loop. kmatch98's guide leaves take-up out of scope
entirely, noting only that a take-up roller must be mechanically
linked to the spur gears or electronically controlled, that take-up
speed versus gear speed sets the braid angle, and that the product
should wrap multiple turns around two friction wheels to avoid slip.
The only published Arduino-driven braider found is a small
figure-of-eight wool braider (Arduino Nano, two NEMA 17 steppers, A4988
drivers): its entire "schedule" is two RPM constants hard-coded in
firmware — 90 rpm for the braiding motor, 30 rpm for the winding
motor — run in lockstep. No DIY build surveyed publishes any
firmware, any carrier schedule output, or any emergency stop. That is
the gap this format is aimed at: the DIY world has no schedule file
at all, and the industrial world keeps its setpoints inside a
vendor PLC.

### 2.3 Lay length: the quantity machines actually set

Herzog's CAB glossary defines lay length as the axial advance for one
full revolution of a strand around the product. It is the same
quantity as the pitch in the validation doc's take-up sweep
(take-up ÷ carrier rpm) and the same quantity DRATEX sells as
"pull-off per bobbin revolution". CAB's calculation module converts
between lay length, picks / 10 mm, picks / inch, and picks / French
inch (27 mm), and its design module offers a "variable braiding
angle" option — the product Herzog sells for designing a braid is, in
effect, a schedule calculator with a printout ("printout as machine
sheet") and a carrier chart. A schedule format that cannot express
lay length is missing the unit the operator actually types in. The
format in §4 therefore carries lay length (pitch) on every segment
as a derived, checkable field alongside the two speeds, so a human
reading the file can verify it against the machine's own display.

### 2.4 The closest thing to a machine program: switch sequences

On a fixed-track maypole machine there is no per-carrier program to
write — the track is the program. The exception is the variable-track
machine. Herzog's Variation Braider VF has 16 horn gears on a 4 × 4
grid with switchable cams between them; different tracks are defined
by the positions of the cams, and the published paper walks through
"the sequences of their programming" for flat-braid examples, checked
against the TexMind Braiding Machine Configurator. A 2011 Herzog
patent covers the same idea: curved track sections joined by switches
into mutually crossing orbits. And the newest open-access work in the
area models maypole machines as directed graphs with controllable
switches and computes "collision-free braiding programmes" — a
sequence of switch states over discrete steps, verified so carriers
never collide and every carrier returns home. Herzog's own CAB
simulator has the same concept as a "program" that switches all heads
together, with a Check step that runs the whole program to the repeat
point and proves it collision-free before it goes to the machine.

That is the right model for what a schedule is on a variable-track
machine, and it is explicitly out of scope for v1 here (§6): our
schedule drives speeds on a fixed track, and a switch program is a
second, harder file. But the design borrows two ideas from it — the
schedule is a sequence over discrete steps, and the emitter must prove
the sequence repeatable and collision-free (in our case: jam-free and
within limits) before it is written.

### 2.5 Take-up speed generation: the solved half of the problem

The academic literature has already solved the inverse problem this
schedule needs, for the case that matters most. Van Ravenhorst &
Akkerman (2014) generate a take-up speed profile from a required braid
angle on an arbitrary mandrel by inverse kinematics, given constant
carrier speed; their ICCM-19 case studies apply the procedure to
complex mandrel shapes and reduce the virtual braid-angle error to a
few degrees. The follow-up (2016) shows why the naive version is not
enough: machine instructions generated from a model that neglects
yarn interaction in the convergence zone produced deviations up to
10° from the required angle at mandrel cross-sectional changes,
because the convergence-zone length was wrong; including yarn
interaction (Coulomb friction, coefficient ≈ 0.3) cut the predicted
convergence-zone length by 25% on a 144-carrier machine with carbon
yarns, matching experiment. Later work closes the loop further: an
iterative inverse solution with angle feedback brings the error to
1.0° on average (0.7° without outliers) on non-axisymmetric, curved,
variable-cross-section mandrels, and a robot-held-mandrel controller
holds the error within 2°. The commercial embodiment is Braidsim,
which takes machine control data as input and generates the layup, or
runs the inverse direction and generates the control data.

For this design the lesson is scoped, not copied: on a constant
circular core, the inverse problem collapses to one division per
segment (§3.1) and needs no inverse-kinematics machinery. The
literature is cited here to justify the boundary — the moment the
core stops being a constant circle, take-up generation becomes a
Braidsim-class problem and belongs in v2, not v1 — and to justify the
transition allowance in the format: at any angle change the
convergence zone re-settles, and the published error figures (up to
10° without yarn interaction, a few degrees with it) are the reason a
schedule must mark transition material as suspect rather than
pretend the new angle starts at the segment boundary.

### 2.6 Closed-loop control exists — and stays out of v1

Two published closed loops are worth knowing about, because they set
the ceiling the schedule format must not claim to reach. Ma's 2010
Auburn dissertation built a machine-vision sensor for the braiding
point on a 32-carrier machine and drove the take-up motor with a
piecewise PI controller from the sensed braiding-point position,
specifically to cut the long settling time after startup — the
braiding point takes a long time to find steady state at constant
speeds, and its position is what controls the angle. And the newest
industrial work, a 2026 3D rotary tunnel braider, reports an actively
controlled electronic carrier with a programmable ~250–520 cN tension
range, against the delayed response and nonlinear tension of
conventional passive spring/roller carriers. Both are real, both are
closed loops with sensors the DIY machine does not have, and neither
belongs in a v1 schedule file — but the format reserves a place for
tension targets (§4) so that when a machine can report or command
tension, the schedule has somewhere to put the number.

## 3. The governing relations, worked with numbers

### 3.1 The three relations

All three are already in the repo; they are restated here because the
schedule is built out of them, with the angle convention attached.

**(R1) Angle from speeds.** `tan θ = (carrier-orbit rpm × π × D_c) /
take-up`, θ measured from the braid axis, `D_c` the yarn-centreline
diameter. Inverted for scheduling: `take-up = carrier rpm × π × D_c
/ tan θ`. Sources: Rawal, Potluri & Steele (2005); US Patent
8,960,065; the Textile School calculator. The validation doc verified
this term-for-term against the simulator.

**(R2) Lay length (pitch).** `L = take-up / carrier rpm`, the axial
advance per carrier orbit — Herzog's lay length, DRATEX's pull-off
per bobbin revolution. Substituting R1: `L = π × D_c / tan θ`. Note
what this says: at fixed carrier speed, lay length depends only on
diameter and angle, not on how fast the machine runs. Speed sets
throughput; the ratio sets geometry.

**(R3) Picks per minute.** Picks per mm is `(N/2)·tan θ / (π·D_c)`
(A-A-59569's definition, verified in the validation doc). Multiply by
take-up speed and substitute R1, and the angle cancels:
`picks/min = (N/2) × carrier-orbit rpm`. The pick rate depends only
on carrier count and orbit speed — not on angle, diameter, or
take-up. That is a useful cross-check for the emitter (any segment
whose picks/min differs from `(N/2)·rpm` has an arithmetic error)
and for the operator (pick rate is the machine's audible heartbeat).

### 3.2 Worked example: `round-yarn-tube-sleeve`, one angle

Source file: `examples/round-yarn-tube-sleeve.braid.json` — 16
carriers, 10 mm core, 1.0 mm round PET monofilament (`thickness_mm:
1.0`, so `D_c = 11.00 mm`), target 45°, length 1,000 mm. All numbers
below were recomputed by running the simulator and by independent
arithmetic; they agree.

The file as written carries a machine point: 12 rpm / 377 mm·min⁻¹.
The simulator reports 47.7° (not the 45° target — the filed speeds
do not produce the filed angle), cover K = 0.570, picks 0.255/mm,
23.8 m of yarn total, 2.6 g. That mismatch is itself a finding the
schedule format is built to prevent: a `.braid` file can currently
carry a target angle and machine speeds that disagree, and nothing
flags it. The emitter's first validation (§5, rule V8) is exactly
this check.

The schedule for the *target* angle, at the same 12 rpm carrier
orbit:

```
take-up  = 12 × π × 11.00 / tan 45° = 12 × 34.558 / 1.000 = 414.7 mm/min
lay length = 414.7 / 12 = 34.6 mm per carrier orbit
picks/mm = (16/2) × tan 45° / (π × 11.00) = 8 / 34.558 = 0.2315 /mm
picks/min = 0.2315 × 414.7 = 96.0 /min   (check: (16/2) × 12 = 96 ✓)
duration = 1,000 / 414.7 = 2.41 min
yarn per carrier = 1,000 / cos 45° = 1,414 mm; total = 16 × 1.414 = 22.6 m
cover: f = 16 × 1.0 / (2π × 11.00 × cos 45°) = 0.327, K = 1 − (1 − 0.327)² = 0.548
```

At the filed speeds (12 rpm / 377 mm·min⁻¹) the same arithmetic gives
47.7°, K = 0.570, picks 0.255/mm — matching the simulator to the
digit. The schedule therefore offers the operator a visible choice:
run the filed speeds and accept 47.7°, or run 414.7 mm·min⁻¹ and get
the 45° the file targets. A schedule file must never silently pick
one; it records which it did and why.

### 3.3 The same angle at three speeds, and the horn-gear conversion

Holding the 45° target on the same sleeve and varying carrier-orbit
speed shows the split between geometry and throughput:

| Carrier-orbit rpm | Take-up (mm/min) | Lay length (mm) | Picks/min | Duration for 1,000 mm |
|---|---|---|---|---|
| 6 | 207.3 | 34.6 | 48.0 | 4.82 min |
| 12 | 414.7 | 34.6 | 96.0 | 2.41 min |
| 24 | 829.4 | 34.6 | 192.0 | 1.21 min |

Lay length is identical in all three rows — geometry is a ratio,
throughput is a speed. That is why the schedule commands both speeds
and not just a ratio: the ratio alone does not say how long the job
takes or how much yarn the bobbins must hold.

The remaining conversion is from carrier-orbit rpm, which the
geometry needs, to horn-gear rpm, which the machine displays. For a
ring of `G` four-slot horn gears with a carrier spending half a
horn-gear turn on each gear, carrier-orbit rpm = horn-gear rpm × 2 /
G. This is a derived relation, and it can be checked against a
vendor's own numbers: MMBT's 16-carrier medical braider is quoted at
300 horn-gear rpm and 600 peaks/min. Picks/min = (N/2) × orbit rpm
gives an orbit rate of 600 / 8 = 75 rpm, and 300 / 75 = 4 — exactly
the factor 2/G predicts for an 8-gear ring (32 slots, 1F1E
half-loading, 16 carriers). The check closes, which is why the
format carries the ratio as a machine-profile field with its gear
count attached, rather than hard-coding 4. Applied to the worked
example on that same 8-gear layout, the 12 rpm orbit rate is 48
horn-gear rpm — and the schedule says so, with the gear count, so a
reader on a 12-gear ring can see the number does not apply to them.
Herzog's own datasheets quote horn-gear rpm the same way (110 rpm on
the SE 1/12-266 at 266 mm pitch, 235 rpm on the NG 1/16-140, 330 rpm
at 120 mm pitch), and none of them states the orbit rate — the
conversion is the operator's or the schedule's job, and the schedule
should do it in the open.

A caution from the process-control literature belongs here too: a
take-up setting on a control screen is not the product advance, and
horn-gear revolutions need not equal complete carrier circuits. Slip
at the take-up, a misread transmission ratio, or a shifting
convergence zone can all make the commanded ratio differ from the
deposited geometry. The schedule is a command, and the first physical
run is the calibration that tells the operator how far the command
was from the truth. Nothing in v1 measures that gap.

## 4. Proposed schedule format

### 4.1 Design decisions

- **JSON, versioned, next to the `.braid` file.** The `.braid` spec
  chose JSON so the reference implementation runs on the standard
  library alone; the schedule follows for the same reason. Extension
  `.schedule.json`. `schedule_version: 1`. Unknown fields are
  rejected, as in the spec loader — strictness now prevents silent
  divergence later.
- **The schedule is derived, not authored.** It names the `.braid`
  file it was generated from (plus that file's content hash, so a
  stale schedule is detectable) and the machine profile it was
  generated for. A hand-edited schedule that disagrees with its
  source spec is an error the emitter must catch on re-validation,
  not a second source of truth.
- **Two speed pairs per segment, one authoritative.** Each segment
  carries the commanded carrier-orbit rpm and take-up speed, and the
  derived lay length and expected angle. The take-up speed is
  authoritative; the lay length is a check field. If a machine sets
  pitch instead of speed (DRATEX-style), the profile declares that
  and the emitter inverts the relation — the file still carries both,
  so either machine can read it.
- **Segments are the unit of angle change.** A schedule is a list of
  segments; each segment is one angle over one length. Start-up ramp,
  dwell, stop, and reverse are events, not segments (§4.3).
- **Angles are labelled from the axis, on every export.** Part of the
  literature measures from the circumferential direction, and
  Herzog's CAB measures from the cross direction by default (its
  settings offer the axis as the alternative; the two add to 90°).
  The schedule states its convention in the header and on every
  segment, because a silent convention flip reads as a ~40° error at
  45°. This is the validation doc's recommendation R6, applied to
  the new file.
- **Validation results travel with the file.** The emitter writes
  its per-segment checks into the file (§5), so a schedule can be
  audited without re-running the simulator — the same instinct as
  Herzog CAB's Check step, which proves a program collision-free
  before it goes to the machine.

### 4.2 Schema (v1 draft)

```json
{
  "schedule_version": 1,
  "angle_convention": "from_braid_axis_deg",
  "generated_from": {
    "spec_file": "examples/round-yarn-tube-sleeve.braid.json",
    "spec_sha256": "<sha256 of the spec file>",
    "generated_by": "braid.schedule v0.3.0 (proposed)",
    "generated_utc": "2026-12-02T12:00:00Z"
  },
  "machine": {
    "profile": "machines/diy-8gear-ring.json",
    "horn_gears": 8,
    "slots_per_horn_gear": 4,
    "occupancy": "1F1E",
    "carrier_orbit_rpm_per_horn_gear_rpm": 0.25,
    "takeup_drive": "speed_mm_per_min",
    "max_carrier_orbit_rpm": 60,
    "max_horn_gear_rpm": 240,
    "max_takeup_mm_per_min": 2000,
    "min_takeup_mm_per_min": 50,
    "reverse_capable": false,
    "tension_target_cN": null,
    "notes": "DIY 8-gear ring; limits are placeholders until the machine is characterised."
  },
  "job": {
    "name": "Round-yarn tube sleeve, 10 mm core, 1.0 mm PET monofilament",
    "carriers": 16,
    "core_diameter_mm": 10.0,
    "yarn_centreline_diameter_mm": 11.0,
    "total_length_mm": 1000.0,
    "total_duration_min": 2.47,
    "total_yarn_m": 23.1,
    "total_picks": 237
  },
  "segments": [
    {
      "id": "S1",
      "purpose": "lead-in, open braid",
      "length_mm": 200.0,
      "target_angle_deg": 35.0,
      "carrier_orbit_rpm": 12.0,
      "horn_gear_rpm": 48.0,
      "takeup_mm_per_min": 592.2,
      "lay_length_mm": 49.4,
      "duration_min": 0.34,
      "expected_cover_K": 0.485,
      "expected_picks_per_mm": 0.1621,
      "transition_allowance_mm": 25.0,
      "validation": {"jammed": false, "angle_in_range": true, "within_limits": true}
    }
  ],
  "events": [
    {"at": "start", "action": "ramp", "carrier_orbit_rpm_from": 0, "carrier_orbit_rpm_to": 12.0, "over_seconds": 10},
    {"at": "end", "action": "stop", "note": "cut and tie off; see operator checklist (not in this file)"}
  ],
  "validation": {
    "passed": true,
    "checks": ["V1 angle range", "V2 jamming", "V3 occupancy", "V4 limits",
               "V5 bobbin yarn", "V6 transition length", "V7 convention labelled",
               "V8 speed/angle consistency", "V9 length totals", "V10 reverse capability"],
    "warnings": ["transition_allowance_mm is uncalibrated (see open question Q3)"]
  }
}
```

Field notes:

- `machine.carrier_orbit_rpm_per_horn_gear_rpm` is the transmission
  ratio of §3.3 (0.25 for the 8-gear ring), stored with the gear count
  that justifies it. A profile that does not state its gear count
  cannot state its ratio.
- `machine.takeup_drive` is either `"speed_mm_per_min"` or
  `"pitch_mm_per_rev"`, declaring what the machine's own control
  expects. The segment still carries both numbers either way.
- `machine.tension_target_cN` is null in v1 — a declared gap, not a
  forgotten field. When a machine can command or report tension
  (DRATEX quotes 6–30 N per carrier on its standard carriers; the
  2026 active carrier reaches ~250–520 cN), the profile carries the
  target and the segment carries the per-segment value. Until then
  the field says null and the operator sets tension by hand, as every
  DIY build surveyed does.
- `segments[].transition_allowance_mm` is the length at the start of
  a segment whose angle is not trusted, because the convergence zone
  is still re-settling after the previous segment's speed change.
  The value is a machine-calibrated parameter; 25 mm in the example
  is a placeholder, flagged as a warning until measured (§8, Q3).
- `job.total_picks` counts same-direction crossings over the whole
  job (237 in the worked example: 96 picks/min × 2.47 min = 237.4,
  rounded to the nearest whole pick, which is the honest statement
  for a count).
- `events` covers only what the schedule commands: ramp, dwell,
  stop, reverse. Safety interlocks, E-stops, and break detection
  are machine-side and are not commanded by this file — but the
  file must not claim otherwise, and a profile for a machine without
  break detection says so.

### 4.3 Worked example schedule

The full worked schedule for `round-yarn-tube-sleeve`, three
segments at a constant 12 rpm carrier orbit, on the 8-gear DIY ring
(horn-gear rpm 48 throughout). Every number below was computed by
the simulator or by the arithmetic of §3; the segment table is the
emitter's expected output for the code stage to match.

| Seg | Purpose | Length | Angle | Take-up | Lay length | Duration | Cover K | Picks/mm |
|---|---|---|---|---|---|---|---|---|
| S1 | lead-in, open | 200 mm | 35° | 592.2 mm/min | 49.4 mm | 0.34 min | 0.485 | 0.1621 |
| S2 | main body | 600 mm | 45° | 414.7 mm/min | 34.6 mm | 1.45 min | 0.548 | 0.2315 |
| S3 | close, dense end | 200 mm | 55° | 290.4 mm/min | 24.2 mm | 0.69 min | 0.644 | 0.3306 |

Totals: 1,000 mm in 2.47 min; picks/min 96.0 in every segment (R3);
yarn per carrier 244 + 849 + 349 = 1,442 mm, total 23.1 m; no segment
jammed (worst per-direction f = 0.404 at 55°, against a jamming limit
of 1.0; `D_min` at 55° is 4.4 mm, far below the 10 mm core). The
single-segment form of the same job — 1,000 mm at 45°, 414.7
mm·min⁻¹, 2.41 min, 22.6 m of yarn — is the minimal v1 output: one
segment, no events beyond start/stop, and the form every schedule
should be able to reduce to.

Two things in this table deserve emphasis. First, the angle changes
are made entirely by changing take-up speed while the carrier orbit
holds at 12 rpm — that is the machine's actual control input, and it
is why the schedule commands take-up per segment rather than angle
per segment and hopes the machine works it out. Second, the picks/min
column is constant by construction (R3), which is the cheapest
self-check in the file: if an emitter ever writes a varying picks/min
at constant carrier rpm, it has a bug, and a reader can spot it
without any tooling.

## 5. Validation rules the emitter must enforce

Before writing a schedule, the emitter runs these checks and refuses
(or warns, as marked) on failure. The list is the machine-readable
form of the checks a competent operator already does by hand; the
point of the emitter is that it does them every time, including the
ones a tired operator skips.

- **V1 — Angle range.** Every segment angle inside the loader's
  (5, 85) range; warn outside the practical 20–70° band (Long's
  practical range). Fail outside (5, 85).
- **V2 — Jamming.** Per-direction cover `f ≤ 1` at every segment
  (equivalently, core diameter ≥ `D_min` at that angle). Fail on
  jammed — a jammed schedule is not a schedule, it is a request for
  a second layer the machine cannot braid.
- **V3 — Carrier occupancy.** Carriers must fit the declared deck:
  for 4-slot gears at 1F1E, `carriers = 2 × horn_gears`; the general
  rule is `carriers ≤ slots × occupancy fraction`, with the pattern
  (1F1E / 2F2E / 1F3E) stated in the profile. Fail on mismatch. (A
  future step can cross-check the occupancy against braidpy's track
  computation, which searches loadings for a collision-free
  placement — but braidpy is a track checker, not a schedule
  emitter, and the two must not be confused.)
- **V4 — Machine limits.** Carrier-orbit rpm, horn-gear rpm, and
  take-up speed inside the profile's stated maxima and minima.
  Fail outside. The profile's limits are placeholders until the
  machine is characterised, and the file says so.
- **V5 — Bobbin yarn.** Total yarn per carrier for the job must not
  exceed the bobbin capacity in the profile. Warn (not fail) in v1,
  because no DIY profile yet states a bobbin capacity — Fraens'
  bobbins and Herzog's bobbin volumes (e.g. 5,074 cm³ on the SE
  1/12-266) show the data exists for real machines, but the DIY
  ring has not published one.
- **V6 — Transition length.** Every segment after the first must be
  at least twice its `transition_allowance_mm` long, so most of the
  segment is deposited at steady state. Warn in v1 — the allowance
  itself is uncalibrated (§8, Q3).
- **V7 — Convention labelled.** `angle_convention` present and equal
  to `"from_braid_axis_deg"`, and every exported angle carries the
  same label. Fail if absent: an unlabelled angle has already caused
  one 40° class of error in this programme's history (validation
  doc R6), and the schedule format must not reintroduce it.
- **V8 — Speed/angle consistency.** Recompute the angle from the
  emitted (carrier rpm, take-up) pair through R1 and compare with
  the segment's target angle; fail on a difference over 0.1°. This
  is the check that would have caught the filed 12 rpm / 377
  mm·min⁻¹ point producing 47.7° against a 45° target (§3.2).
- **V9 — Length totals.** Segment lengths sum to the spec's target
  length; total duration and yarn are the sums of the segments.
  Fail on mismatch.
- **V10 — Reverse capability.** A reverse event or a reverse
  segment is allowed only if the profile declares
  `reverse_capable: true`. Herzog lists electronic reverse motion;
  the DIY ring has not demonstrated it, so its profile says false.

The emitter writes the outcome of every check into the file's
`validation` block (§4.2), including warnings. A schedule that
passes with warnings is usable and says so; a schedule that fails
is not written at all — the operator gets the failure list, not a
file that looks valid.

## 6. What stays out of scope for v1 — and why

- **Closed-loop tension control.** Tension is the known #1 quality
  variable in DIY braiding, and the newest industrial work shows
  active carriers with programmable 250–520 cN ranges. But no DIY
  build surveyed publishes a single measured per-carrier tension
  figure, and the `.braid` spec itself lists tension as a planned
  v1 field with no data behind it. A schedule cannot command what
  no machine in scope can sense or set. The format reserves the
  field; v1 leaves it null.
- **Per-carrier individual control.** On a maypole machine the
  carriers are not individually driven — one gear train moves them
  all, and their speeds are locked together by the meshing gears.
  Individual carrier control would mean a different machine
  architecture, not a richer schedule. The schedule commands the
  ring, not the carriers.
- **Switch programs for variable-track machines.** The VF machine's
  cam sequences and the graph-model "braiding programmes" are a
  second file format for a second machine class. The fixed-track
  schedule is the prerequisite: until speeds are right, switch
  timing is decoration.
- **Non-circular and variable-section cores.** Take-up generation
  for complex mandrels is the Braidsim problem: inverse kinematics
  plus yarn-interaction modelling, with published errors up to 10°
  when the interaction is neglected. The v1 emitter assumes a
  constant circular core, states the assumption in the file, and
  refuses anything else. A tapered core is not a constant circle
  with a different diameter — it is a different problem.
- **Multi-axis / 3D braiding.** 3D rotary and tunnel braiders
  (96-horn-gear rings, multiple rings, axial inlay) need
  carrier-path planning the fixed-track schedule does not contain.
  Triaxial inlay is a spec v1+ item already; the schedule follows
  the spec, it does not lead it.
- **Braid-point feedback and capstan-slip compensation.** Ma's
  machine-vision PI loop and the robot-held-mandrel controllers
  show this is solvable, but it needs sensors and a control loop
  the DIY machine does not have. The schedule is open-loop by
  design in v1, and the file says so — an operator who mistakes an
  open-loop schedule for a closed-loop guarantee will chase an
  angle error that is really a slip or a convergence-zone error.
- **Safety logic.** Start / jog / stop / E-stop, break detection,
  and guard interlocks are machine-side (Wardwell's SoN lists them
  as required station features; Herzog monitors the braiding point
  against slumping and the take-off disc electromechanically). The
  schedule file commands motion, never safety, and a profile must
  declare what safety functions the machine actually has rather
  than imply them by silence.

## 7. Implementation plan (code stage)

In order; each step lands with tests before the next starts. No step
changes `braid/geometry.py`'s formulas — the schedule is a new
module that calls them.

1. **`braid/schedule.py` — pure helpers.** `takeup_for_angle
   (carrier_rpm, D_c, angle_deg)`, `lay_length(takeup, rpm)`,
   `picks_per_min(carriers, rpm)`, `horn_gear_rpm(orbit_rpm,
   horn_gears)` and its inverse. Tests: the §3.2 numbers pinned
   (414.7 mm·min⁻¹ at 45°, 592.2 at 35°, 290.4 at 55°; picks/min
   96.0 at all three angles), the MMBT cross-check (300 horn-gear
   rpm → 75 orbit rpm → 600 peaks/min at 16 carriers), and the R3
   identity (picks/min independent of angle).
2. **Machine profiles — `machines/*.json`.** A small profile format
   (the `machine` block of §4.2), a loader with the same strictness
   as the spec loader, and one shipped profile: the DIY 8-gear ring
   with placeholder limits clearly marked as uncharacterised.
   Tests: loader rejects unknown fields and a missing gear count;
   the shipped profile validates.
3. **`braid/schedule.py` — emitter and validator.**
   `build_schedule(spec, profile, segments)` returns the §4.2
   document; `validate_schedule(doc)` runs V1–V10 and returns a
   findings list; `write_schedule(doc, path)` writes JSON only if
   validation passed. Tests: the §4.3 three-segment schedule
   reproduced exactly; a jammed spec refused (the validation doc's
   N = 48 row: f = 1.080, `D_min` = 10.8 mm on a 10 mm core);
   a mismatched speed/angle pair refused (V8 catches the filed
   377 mm·min⁻¹ vs 45° target); a segment shorter than twice the
   transition allowance warns; an unlabelled angle fails.
4. **Worked example artifact.**
   `examples/round-yarn-tube-sleeve.schedule.json` — the §4.3
   schedule, committed as the golden file the tests compare against.
   A CLI entry point, `python -m braid.schedule <spec> <profile>
   <segments...>`, or a `braid schedule` subcommand, so the
   schedule is one command from the spec rather than a hand edit.
5. **Docs.** A short section in `docs/braid-spec.md` pointing at
   this note and the schedule format; the research queue entry
   checked off; README linked. No change to spec v0 — the schedule
   is a derived artifact, not a spec revision.
6. **Stretch, not required:** cross-check occupancy (V3) against
   braidpy's `load_carriers` for the declared deck, and emit a
   GRBL-style step/direction translation for a stepper-driven DIY
   take-up (the Arduino braider shows the transport exists; no
   published braider schedule format exists to translate *to*, so
   this step defines the translator rather than adopting one).

## 8. Open questions and gaps

- **Q1 — Horn-gear ratio on a real ring.** The 2/G relation is
  derived and checked against one vendor's numbers (MMBT). It needs
  confirming on a second machine, ideally by counting carrier
  orbits against horn-gear turns on a built DIY ring. Until then
  every profile carries its ratio as a stated assumption, not a
  fact.
- **Q2 — Take-up slip.** How far does commanded take-up speed
  differ from measured product advance on a friction-wheel or
  capstan take-up? kmatch98 warns the product must wrap multiple
  turns around two friction wheels to avoid slip; MMBT uses a
  silicon-rubber-coated capstan "for slip free braid take-up with
  multiple wraps". No DIY number exists. The first physical run
  should measure advance over a timed interval against the
  commanded speed and record the factor in the profile.
- **Q3 — Transition allowance.** How many millimetres after a
  speed change before the deposited angle settles? The literature
  gives error magnitudes (up to 10° without yarn interaction, a few
  degrees with it, 2° with robot control) but no settled length.
  The 25 mm placeholder in §4.2 is a guess and is flagged as one.
  Measure it: braid a two-angle sample, photograph the transition,
  record the length.
- **Q4 — Pitch or speed as the primary command?** Herzog sets lay
  length; DRATEX sets pitch; the Arduino build sets two RPMs. The
  draft carries both and declares which the machine expects, but
  the choice of which one the emitter treats as authoritative
  (speed, in the draft) should be revisited once a real machine
  profile exists.
- **Q5 — Bobbin capacity.** No DIY profile states one, so V5 can
  only warn. Fraens' and Herzog's bobbin volumes are published;
  the DIY ring needs its bobbin volume measured and recorded.
- **Q6 — What does the operator do with a failed schedule?**
  Today the answer is "fix the spec and re-emit". A future step
  could add a repair suggestion (e.g. "raise take-up to 414.7
  mm·min⁻¹ for 45°"), but auto-repair must not silently change a
  job the operator filed.
- **Q7 — Dwell and stop behaviour.** No published source found for
  dwell practice on a maypole braider (how long to hold at a
  segment boundary, whether to stop the ring or only the take-up).
  The `events` list carries dwell as an action, but its semantics
  are operator practice, not a cited fact — mark as unverified
  until a machine run defines it.
- **Q8 — Angle measurement on the finished braid.** The schedule's
  promise is only as good as the measurement that checks it. The
  process-control literature recommends measuring both yarn
  families on a stable section and comparing against actual product
  advance, not the drive record. No measurement procedure is
  specified in v1; the Phase 0 physical validation (three
  hand-braided samples) is the place to define one.

## Addendum — 2026-12-23: code stage landed

Steps 1–5 of §7 are implemented; step 6 (braidpy occupancy cross-check,
GRBL translation) remains stretch. `braid/schedule.py` carries the pure
helpers, the strict machine-profile loader, the emitter, the V1–V10
validator, and the `python -m braid.schedule` CLI;
`machines/diy-8gear-ring.json` is the shipped placeholder profile;
`examples/round-yarn-tube-sleeve.schedule.json` is the §4.3 golden
file, and `tests/test_schedule.py` pins the §3.2/§4.3 numbers, the
MMBT cross-check, and each validation rule (24 new tests, 139 total,
all passing). The §4.3 table reproduces exactly at its stated
precision; two rounding notes surfaced in the build: yarn per carrier
is 1,441.4 mm unrounded (the table's 244 + 849 + 349 = 1,442 mm sums
segment-rounded figures), and the §7 jammed test case (N = 48,
f = 1.080) predates the centreline convention — with 1.0 mm yarn
thickness the path diameter moves to 11 mm and f falls to 0.982, so
the test pins the jam on the no-thickness form the validation doc
measured. Emitted documents additionally carry `assumptions`,
`validation.failures`, per-segment `picks_per_min` and `yarn_m`, and
job-level `spec_target_length_mm` / `yarn_per_carrier_m`, so
`validate_schedule` can re-audit a hand-edited file from the document
alone. Open questions Q1–Q8 are unchanged: nothing in the code stage
measures a real machine, and the placeholder warnings in every emitted
file say so.

## 9. Sources

44 sources opened and read for this note (search-result text read
where a full page was paywalled or a PDF was the source; repo files
cited separately in §1). Where a detail could not be verified from
its source it is marked as derived, placeholder, or unverified in
the text rather than stated as fact.

**Geometry relations (the schedule's arithmetic)**

1. Rawal, Potluri & Steele, *Geometrical Modeling of the Yarn
   Paths in Three-Dimensional Braided Structures*, J. Industrial
   Textiles 35(2), 2005 — machine angle `θ = tan⁻¹(ωr/v)` and cover
   factor. https://sagecnp.cnpereading.com/paragraph/download/?doi=10.1177/1528083705057574
2. US Patent 8,960,065 — machine angle as
   `tan(θ) = π·Dm·ωc/Vm`. https://patents.justia.com/patent/8960065
3. Textile School, *Braiding Carrier Speed & Braid Angle
   Calculator*. https://www.textileschool.com/calculators/braiding-angle/
4. US Patent 9,217,538 — cover-fraction formula.
   https://patents.justia.com/patent/9217538
5. ANSI/SCTE 51 2018 (R2024), *Method for Determining Drop Cable
   Braid Coverage* — picks definition and worked example.
   https://wagtail-prod-storage.s3.amazonaws.com/documents/ANSI_SCTE_51_2018_R2024.pdf
6. A-A-59569D, *Braid, Wire … Tubular or Flat* (US DoD CID) —
   picks per unit length.
   https://weaponssupportapps.dla.mil/Downloads/MilSpec/Docs/A-A-59569/aa59569.pdf
7. Long, A. C., *Design and Manufacture of Textile Composites*
   (Woodhead, 2005), ch. 1 — angle from machine speed and mandrel
   diameter, variable angles by varying take-up, practical range
   20–70°, rotation and take-up speeds to 70 rpm and 100 m/min.
   https://anyflip.com/zqkl/mvxl/basic/51-100

**Take-up generation and control (the inverse problem)**

8. Van Ravenhorst, Rietman & Akkerman, *Braiding Take-Up Speed
   Optimization — Case Studies*, ICCM-19 (2013) — inverse
   take-up generation, error reduced to a few degrees; "an automated
   method [for the inverse solution] is not publicly available".
   https://zenodo.org/records/15439304/files/VAN81624.pdf
9. Van Ravenhorst & Akkerman, *Circular braiding take-up speed
   generation using inverse kinematics*, Composites Part A 64
   (2014), 147–158. https://doi.org/10.1016/j.compositesa.2014.04.020
10. Van Ravenhorst, *Design tools for circular overbraiding of
    complex mandrels* (PhD thesis, Univ. of Twente, 2018) —
    Braidsim takes machine control data as input and generates the
    layup, or vice versa.
    https://research.utwente.nl/en/publications/design-tools-for-circular-overbraiding-of-complex-mandrels/
11. Van Ravenhorst & Akkerman, *A yarn interaction model for
    circular braiding*, Composites Part A 81 (2016), 254–263 —
    deviations up to 10° without yarn interaction; convergence-zone
    length −25% with interaction; 144-carrier machine, carbon
    yarns, friction ≈ 0.3.
    https://ris.utwente.nl/ws/files/7004553/Ravenhorst%20-%20A%20yarn%20interaction%20model%20for%20circular%20braiding%20-%202015.pdf
12. Van Ravenhorst & Akkerman, *Simulation of the overbraiding
    process using complex shaped mandrels*, Flecht-Kolloquium 2014
    — "How to automatically generate the takeup speed profile for
    an arbitrary mandrel?" given constant carrier speed.
    http://www.texmind.com/downloads/2014flecht/04_van Ravenhorst.pdf
13. Ma, Guangli, *Modeling, Machine Vision Sensing and Material
    Flow System Definition of Braiding Point Motion* (PhD diss.,
    Auburn Univ., 2010) — carrier tension model, machine-vision
    braiding-point sensor, piecewise PI control of a separate
    take-up motor; 32-carrier machine; braiding point slow to settle.
    https://etd.auburn.edu/bitstream/handle/10415/2478/Dissertation.pdf?sequence=2&isAllowed=y
14. Chi, Li, Yan & Yize, *Robot trajectory optimization control of
    braiding for three-dimensional complex preforms*, J. Engineered
    Fibers and Fabrics 16 (2021) — take-up speed calculated from
    mandrel discretisation; angle error within 2°.
    https://sagecnp.cnpereading.com/paragraph/download/?doi=10.1177/15589250211043226
15. *Automated braiding of non-axisymmetric structures using an
    iterative inverse solution with angle control*, Composites Part
    A 143 (2021), 106288 — iterative inverse with angle feedback,
    1.0° average error, 0.7° without outliers.
    https://agris.fao.org/search/en/providers/122535/records/65df6a62b766d82b180198ed
16. Topade Textile, *Take-Up Speed and Consistent Braid Angles*
    (2026) — horn-gear revolutions need not equal carrier circuits;
    measure actual advance; treat transition material separately.
    https://topadetextile.com/fabric-knowledge/take-up-speed-and-braid-angle-consistency/

**Industrial machines and their controls**

17. Herzog, *SE 1/12-266 rope braiding machine datasheet* — 12
    carriers, 266 mm horn-gear diameter, 110 horn-gear rpm,
    electronic lay length control PLC, take-off disc Ø 500 mm,
    braiding point monitoring.
    https://herzog-online.com/cms/wp-content/uploads/2023/05/Datasheet-SE-1-12-266.pdf
18. Herzog, *NG 1/16-140 round braiding machine datasheet* — 16
    carriers, 140 mm horn-gear diameter, 235 horn-gear rpm,
    take-off disc Ø 160 mm.
    https://herzog-online.com/cms/wp-content/uploads/2023/05/Datasheet-NG-1-16-140.pdf
19. Herzog, *HERZOG CAB — Calculation & design software
    datasheet* — design module (variable braiding angle, carrier
    chart, printout as machine sheet), calculation module (lay
    length, picks / 10 mm / inch / French inch, machine running
    time, rope length per bobbin set).
    https://herzog-online.com/cms/wp-content/uploads/2026/03/Datasheet-CAB.pdf
20. Herzog CAB manual, *Multiple braiding heads* — heads share one
    take-up gearbox; a program switches all heads together.
    https://cab.herzog-online.com/handbuch/en/braiding-simulator/multiple-heads/
21. Herzog CAB manual, *Check* — the Check step calculates the
    whole run to the repeat point and proves a program
    collision-free before it goes to the machine.
    https://cab.herzog-online.com/handbuch/en/braiding-simulator/check/
22. Herzog CAB manual, *Glossary* — lay length ("axial advance for
    one full revolution of a strand around the product"); braiding
    angle measured to the cross direction by default at Herzog, to
    the braid axis in the technical literature; setups 1-1, 2-2,
    1-3. https://cab.herzog-online.com/handbuch/en/appendix/glossary/
23. Herzog CAB manual, *Legacy design import* — old CAB designs
    saved as individual JSON files.
    https://cab.herzog-online.com/handbuch/en/admin/settings/legacy-import/
24. *Pattern Design with the Variation Braider VF of Company Herzog
    GmbH* (Springer) — programming sequences for the VF machine,
    checked with the TexMind Braiding Machine Configurator.
    https://www.springerprofessional.de/en/pattern-design-with-the-variation-braider-vf-of-company-herzog-g/15294442
25. *Braiding Technology for Textiles*, ch. 12.7 (via O'Reilly) —
    the VF machine: 16 horn gears on a 4 × 4 grid, switchable cams
    between all pairs, tracks defined by cam positions.
    https://www.oreilly.com/library/view/braiding-technology-for/9780857091352/chapter-117.html
26. DE102011012166A1 (Herzog) — curved track sections joined by
    switches into crossing orbits.
    https://patents.google.com/patent/DE102011012166A1/en
27. *3D rotary tunnel braiding system with active control*,
    Int. J. Adv. Manuf. Technol. (2026) — 96 horn gears × 4 slots,
    1F1E / 2F2E / 1F3E occupancy, actively controlled electronic
    carrier at ~250–520 cN.
    https://link.springer.com/article/10.1007/s00170-026-17696-4
28. *Investigation of Nonlinear Characteristics of a Gear
    Transmission System in a Braiding Machine* (2020) — 88 horn
    gears × 4 slots, 176 carriers.
    https://www.hindawi.com/journals/sv/2020/2747204/fig40/
29. Centexbel, *Circular Braiding: The Industrial Experience* —
    256 horn gears in four rings, 4 carrier slots plus one axial
    inlay slot each.
    https://thread-etn.eu/circular-braiding-the-industrial-experience-with-centexbel/
30. US5257571A — six-pocket drivers, 3-over/3-under braid.
    https://patents.google.com/patent/US5257571A/en
31. US2788700A — carrier tracks follow approximately the pitch
    lines of the horn gears, crossing where the gears mesh.
    https://patents.google.com/patent/US2788700A/en
32. EP2769012 — maypole vs Wardwell rotary braiders; half the
    carriers travel one serpentine path, half the other, in opposite
    directions.
    https://data.epo.org/publication-server/rest/v1.2/patents/EP2769012NWB1/document.html
33. EP0256646A1 (Babcock) — drive forks propel carriers along the
    guide track at substantially constant linear velocity.
    https://data.epo.org/publication-server/rest/v1.2/publication-dates/19880224/patents/EP0256646NWA1/document.pdf
34. MMBT, *MMBT16CVFWB 16-Carrier Vertical Fine Wire Medical
    Catheter Braider* — 4 horns per gear at 300 horn-gear rpm,
    600 picks/min, picks per inch 1–200+, servo-driven silicon
    rubber capstan take-up, start/stop/jog and take-up control.
    https://mmbt.us/products/mmbt16cvfwb-16-carrier-vertical-fine-wire-medical-catheter-braider?variant=43191766941789
35. DRATEX 2450 cable braider datasheet — 24 bobbins, bobbin
    rotation 50–70 rpm, pull-off per bobbin revolution (pitch)
    6–120 mm infinitely variable with digital preset, carrier
    tension 6–30 N (20–60 N on the heavy carrier), 915 mm capstan.
    https://drive.google.com/file/d/10j5D31Q99myYwZv2ExS33tw6yQEd1jeI/view
36. Steeger USA, *K80-16 Vertical Braider* — 16 carriers, IMC
    controls with HMI for programming braiding parameters, KL80D
    carriers for tension consistency.
    https://steegerusa.com/product/k80-16-vertical-braider/
37. US Air Force, *22 MXS Cable Braider — Statement of Need*
    (FA462125Q0045) — Wardwell B10-24H, 24 carriers, direct-drive
    variable-speed motor with foot pedal, start / jog / stop /
    E-stop station.
    https://govtribe.com/file/government-file/son-cable-braider-updated-dot-pdf
38. Jinyuan Equipment, *Ceramic Fiber Braid Structure: 2×2 vs 3×3
    Explained* — carriers handed between gears at the mesh; carrier
    motion typically 300–800 rpm, above 1,200 rpm on high-speed
    machines.
    https://www.jinyuan-equipment.com/blog/ceramic-fiber-braid-structure

**DIY / open-source record**

39. Fraens, *3D printed Braiding machine* (Hackaday.io) — worm-gear
    take-off mechanically coupled to the drive; braid angle set by
    swapping the gear ratio.
    https://hackaday.io/project/191583-3d-printed-braiding-machine/details
40. kmatch98, *Braiding Machine — Maypole Braider and bobbins*
    (Hackaday.io) — take-up explicitly out of scope; take-up speed
    vs gear speed sets the braid angle; product should wrap multiple
    turns around two friction wheels to avoid slip.
    https://hackaday.io/project/181960-braiding-machine-maypole-braider-and-bobbins
41. Interesting Engineering, *How to Build Your Very Own
    Arduino-Based DIY Braiding Machine* (2020) — Arduino Nano, two
    NEMA 17 steppers, A4988 drivers; the whole control program is
    two RPM constants (90 braiding, 30 winding) run in lockstep.
    https://interestingengineering.com/videos/how-to-build-your-very-own-arduino-based-how-to-braiding-machine
42. braidpy 0.4.0 (PyPI / Read the Docs) — horn-gear machine
    modelling with tracks, collisions, threading and animation;
    MPL-2.0. No carrier schedule export: the repo's own
    `braidpy-evaluation.md` records "Not machine control. No carrier
    schedule export for a physical [machine]".
    https://pypi.org/project/braidpy/ · https://braidpy.readthedocs.io/en/latest/
43. *Discrete simulation of maypole braiding machines to create
    collision-free braiding programmes* (2025, open access) —
    machines as directed graphs with controllable switches;
    programmes verified collision-free with carriers returning home.
    https://www.sciencedirect.com/science/article/pii/S2405844025012988

**The format gap (why this is a proposal, not an adoption)**

44. WIF 1.1 File Format Specification — weaving's open interchange
    format: plain text, versioned, in continuous use since the
    1990s, and "computerized loom manufacturers also support WIF as
    the standard format for driving their looms directly from
    weaving software." No braiding equivalent was found.
    https://wif-format.org/ · https://asunder.co/app/bower/articles/wif-file-specification
