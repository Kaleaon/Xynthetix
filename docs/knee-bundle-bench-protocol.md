# Knee-bundle bench protocol: thermal behaviour and drift for one subsystem

**Date:** 2026-12-30

**Status:** draft bench protocol for design and review. This document
defines how thermal and drift numbers for one knee actuator /
muscle-bundle subsystem are to be measured, recorded, and calculated
against the [open-body service standard](open-body-service-standard.md)
draft v0.6. It contains **no measured bench data**. The worked example
in §9 uses invented numbers only, labelled invented wherever they
appear, to show the arithmetic end to end. Invented example numbers are
not measurements, not hardware validation, and not compliance evidence.

Structural serviceability requirements are stated in the standard.
Their numeric values — thermal limits, derating points, drift
thresholds, uncertainty budgets, safe-function floors — are calibration
questions. This protocol is the method by which real numbers replace
invented ones, subsystem by subsystem, without changing the method when
the numbers arrive. Until measured numbers exist for a parameter,
conformance for that parameter is provisional under OBS-0.10 of the
standard.

This is not a safety or compliance certification, legal advice, or a
substitute for applicable product-safety standards, a hazard analysis,
or competent engineering review.

## 1. Scope and requirement traceability

**Test article scope.** One knee actuator / muscle-bundle subsystem:
the bundle group that produces knee extension/flexion torque, its
tendons and routing to the joint, its drivers, its temperature
sensing, its joint-angle / tendon-length / force sensing used for
drift estimation, and the controller limits that derate it. Skin and
armour state during test is stated; where skin/armour changes cooling,
tests run in the sold state or the difference is measured and stated.

**In scope:**

- Thermal behaviour: rated continuous torque/speed hold to steady
  state, derating curve, per-bundle/group sensing, shared-sensor
  coupling, dead/implausible sensor behaviour, neighbour heating after
  load shedding, cooldown, repeatability.
- Drift: sensor bias and tendon stretch/creep against physical
  references, detection bound, uncertainty reporting, derating with
  uncertainty, owner recalibration without a proprietary jig,
  distrusted-contact handling, lifetime-history logging.

**Out of scope:** whole-body collapse, gait, skin/armour durability,
battery ageing, and clinical pressure limits. Those need their own
protocols; this one feeds them knee numbers.

| Standard requirement | What this protocol measures |
|---|---|
| OBS-0.5, OBS-0.6 anchored ratings | Knee rated continuous torque and rated speed at stated ambient, posture, load, supply, cooling |
| OBS-0.7 percentage denominators | Every derating percentage recomputed against the anchored ratings measured here |
| OBS-0.9 steady-state floor shape | Hold duration, temperature/performance trend, ambient at the bundle, supply state |
| OBS-4.3 drift logging | Drift in physical units, reference contacts, uncertainty, lifetime history fields |
| OBS-4.4 derating curve | Measured derating versus temperature and versus drift uncertainty |
| OBS-4.7 degraded ceiling | Ceiling torque/speed as a percentage of anchored rating, stale-calibration behaviour |
| OBS-4.8 thermal sensing | Per-bundle/group detection, shared-sensor coupling, dead-sensor unknown-and-derated |
| OBS-4.9, FC-8 sensor distrust | Frozen/saturated/implausible streams excluded from drift references |
| OBS-4.10, OBS-4.13 safe-function floors | Knee floor derivation inputs measured or bounded on the bench: moment arm, torque capability at ceiling, transition torque/speed |
| FC-1 bundle rupture | Load shedding to neighbours, neighbour heating sequence, retained capability |
| FC-3 drift/stretch | Known offsets and length changes introduced and detected |
| FC-5 thermal runaway | Local heating detection, derating before damage threshold, sensor loss |
| FC-6 stale calibration | Refusal of full force, degraded ceiling, recalibration and low-force self-test |
| §12 conformance evidence | Raw data, criteria fixed before testing, worst-unit reporting, retention |

Related project notes, referenced rather than duplicated:
[tendon drive](tendon-drive.md),
[joint design survey](joint-design-survey.md),
[power and thermal budget](power-thermal-budget.md),
[battery safety](battery-safety-soft-body.md),
[contact-force model](contact-force-limits-model.md), and the paper
[reference-body service walkthrough](reference-body-service-walkthrough.md),
whose invented knee numbers this protocol is designed to replace with
measured ones.

## 2. Test article definition

Record before any test run, in the data sheet (§7):

- Subsystem identifier, hardware revision, bundle count and arrangement,
  tendon material/routing, driver revision, firmware/controller version
  and limit-table version.
- Which bundles are in which thermal group, which temperature sensor
  serves which bundle/group, and sensor placement (photograph or drawing
  reference).
- Joint-angle, tendon-length, and force sensing chain: sensor types,
  ranges, and which estimates the controller derives from each.
- Declared ratings under test, fixed before testing under OBS-0.3:
  rated continuous torque, rated speed and its reference load, highest
  stated operating ambient, degraded ceiling percentage, thermal
  derating curve points, damage/inspection temperature thresholds,
  drift threshold and detection bound, safe-function floor values and
  their OBS-4.13 derivation reference.
- Skin/armour state, cooling state (fans, vents, fluid loops), supply
  type and state-of-charge range if battery-powered.
- Sample basis: how many units, how selected, and which unit is
  expected hottest / most loaded / hardest to cool. Averages do not
  hide the worst unit (OBS-0.4); the worst unit is reported by name.

Changing a declared rating, limit, or pass criterion after a failed run
creates a new revision and requires retest; the failed run remains in
the record.

## 3. Instrumentation, fixture, and safety controls

Draft protocol requirements; tighten where the hazard analysis requires,
never loosen silently. Record actual instrument identities and
calibration dates in the data sheet.

| Quantity | Instrument requirement (draft) | Notes |
|---|---|---|
| Joint torque | Calibrated torque transducer or load cell + moment arm, accuracy ≤0.5% of reading, resolution ≤0.1% of rated torque | Independent of the subsystem's own force estimate |
| Joint angle | Independent encoder or inclinometer, accuracy ≤0.1° | Reference for drift checks |
| Tendon length / displacement | Linear encoder, draw-wire, or measured marks, resolution ≤0.1 mm | For stretch/creep |
| Bundle temperature | Calibrated thermocouple/RTD per bundle under test, accuracy ≤±0.5 °C, plus the subsystem's own sensors logged raw | Bench sensors judge the product sensors |
| Ambient temperature | Calibrated sensor at the bundle, accuracy ≤±0.5 °C, shielded from radiant heating | Ambient at the body, not room thermostat (OBS-0.9) |
| Supply voltage/current | Accuracy ≤0.5% of reading, logged | Battery state of charge recorded where applicable |
| Time | Common timestamp base across all channels, skew stated | Drift and trend calculations depend on it |
| Contact / hard-stop events | Independent switch, load threshold, or observer log with timestamps | Qualifying reference contacts must be auditable |

**Fixture and load path.** The knee joint is mounted so torque is
applied through the real tendon routing and moment arm at stated joint
angles, including the load-bearing posture used for FC-1/FC-6
safe-function tests. The fixture must not add cooling the sold body
does not have: mounting plates, airflow, and nearby masses are stated,
and any fixture heat-sinking is measured or bounded. Neighbour bundles
are present and instrumented even when only one bundle is driven, so
load shedding and neighbour heating are observable.

**Ambient measurement.** Ambient is measured at the bundle, at the
highest stated operating ambient within a stated tolerance, with
airflow stated. A test at a cooler ambient does not establish the
rating; it establishes a cooler-ambient data point and is labelled as
such.

**Safety controls.** Stored energy (springs, pressurised lines, raised
loads, battery), heat, and pinch/crush paths are identified before the
run with lockout/tagout, thermal cutoffs independent of the controller
under test, load restraints for bundle-release tests, and a stated
maximum bench temperature for sleeves, insulation, and fixture.
Bundle cutting/release for FC-1 uses a restrained rig; no person is in
the load path.

**Abort criteria.** Abort and record, do not push through, on: smoke,
odour, visible damage, temperature beyond the stated bench maximum,
uncontrolled joint motion, fixture slip, supply fault, or any reading
the operator cannot explain. An aborted run is data; it stays in the
record with its reason.

## 4. Thermal sequence

Run in order; each step records raw time series, not only summaries.
Criteria are fixed before the sequence starts.

1. **Baseline.** Cold soak to ambient within a stated tolerance.
   Record sensor readings against bench references; any offset is
   calibration data, not noise to discard.
2. **Rated continuous torque hold.** Apply rated continuous torque at
   the stated posture, ambient, supply, cooling, and skin/armour state.
   Hold until thermal and performance steady state under OBS-0.9 draft
   floor shape — at least 60 minutes at rating after equilibrium,
   hottest monitored point changing ≤1 °C over the final 30 minutes
   with no continuing upward trend beyond measurement uncertainty,
   delivered torque within ±2% of rating, no derating — or record the
   failure to reach it. Log every bundle temperature, product sensor
   values, torque, angle, supply, and any controller derating.
3. **Rated speed hold.** Repeat at rated speed under the stated
   reference load and inertia. No-load speed is recorded separately if
   desired and never reported as rated speed.
4. **Derating curve.** Raise bundle temperature in controlled steps —
   by load, ambient, or restricted cooling, method stated — and record
   the controller ceiling at each step. The measured curve is compared
   point by point with the published OBS-4.4 curve; warning must
   precede the protected limit.
5. **Per-bundle detection.** Heat one bundle while neighbours stay
   cool. Pass shape: the product sensing detects the local rise and
   derates/shifts load before the damage/inspection threshold, and the
   report names the hot bundle.
6. **Shared-sensor coupling (only where sharing is claimed).** Heat
   each bundle in the shared group in turn, including the bundle
   farthest from the sensor, under worst stated load and cooling. The
   coupling argument passes only if the shared sensor detects the
   hottest bundle's rise before its threshold in every case; otherwise
   per-bundle sensing is required.
7. **Dead/implausible sensor injection.** Disconnect, freeze, short,
   and offset each temperature sensor class in turn. Required
   behaviour: thermal state unknown, affected bundle/group derated to
   the OBS-4.8 ceiling, fault reported in plain language, no inference
   of "cool" from absent signal.
8. **Neighbour heating after load shedding (FC-1 → FC-5).** Release or
   disable one bundle under representative load so neighbours absorb
   the shed load, then hold the degraded ceiling. Record neighbour
   temperature rise rate, time to derating, combined ceiling under
   OBS-4.12, and whether the supported-safe-state transition remains
   available throughout. This is the combined sequence single-fault
   tests miss.
9. **Cooldown and repeatability.** Remove load, record cooldown curve
   and any permanent offset in torque, length, or sensor reading.
   Repeat the rated hold on the worst unit; report run-to-run spread,
   not only the best run.

## 5. Drift sequence

1. **Reference definition.** State the qualifying physical references
   for this subsystem — hard stop, gravity posture, contact event,
   index mark, or other — with the conditions under which each
   qualifies, and which sensor streams can disqualify a contact under
   OBS-4.9. A contact from a distrusted stream is not a qualifying
   reference.
2. **Known-offset introduction.** Introduce known sensor offsets and
   known tendon length changes, in physical units, across the published
   drift threshold. Record estimate, uncertainty, detection contact
   count, and report content. Detection and uncertainty report are due
   within three qualifying reference contacts after threshold crossing,
   unless a stricter published bound applies.
3. **Drift under load, temperature, and time.** Hold stated loads at
   stated temperatures for stated durations; record tendon creep,
   sensor bias movement, controller compensation, and the uncertainty
   the controller reports while it compensates. Compensation without
   logged uncertainty fails OBS-4.3.
4. **Derating with uncertainty.** Sweep introduced uncertainty and
   record speed/force derating against the published curve. Derating
   follows the curve within stated tolerance, not a cliff at the hard
   limit.
5. **Owner recalibration.** Recalibrate using only published
   references, owner-available tools, and offline software — no
   proprietary jig, account, or network. Record procedure time, tools,
   residual error against bench references, and whether lifetime drift
   history remains readable afterwards.
6. **Stale-calibration behaviour (FC-6).** Fit or simulate a replaced
   bundle/tendon with deliberately stale calibration. Required: full
   force refused, degraded ceiling enforced as a percentage of the
   anchored rating measured in §4, plain-language report, low-force
   self-test identifying the mismatch, restoration only after
   recalibration passes.
7. **Distrusted-contact handling.** Freeze, saturate, and spoof each
   safety-relevant stream, including false contact during no-contact
   motion. Required: estimate treated as unknown, dependent limits
   applied, distrusted contacts excluded from drift detection, and the
   detection bound behaviour while no qualifying reference exists
   stated and observed.
8. **Lifetime-history fields.** Confirm the owner log retains, per
   drift event: timestamp, sensor/tendon identity, drift value and
   unit, uncertainty, reference checks used, compensation applied,
   derating imposed, recalibration result, and prior history after
   recalibration or part replacement.

## 6. Safe-function floor bench inputs

This protocol does not set whole-body safe-function floors; it measures
the knee inputs their OBS-4.13 derivation needs:

- Moment arm versus joint angle across the load-bearing range,
  measured, not only modelled.
- Torque capability at the degraded ceiling across that range, at
  stated temperature and supply state, including after neighbour
  heating in step 4.8.
- Transition torque/speed actually available toward a seated/braced
  posture at the ceiling, and hold torque in that posture.
- Sensitivity inputs: how capability moves with ambient, supply state,
  bundle loss, and drift uncertainty.

The derivation model, posture geometry, mass distribution, carried
load, surface/support assumptions, margins, and sensitivity statement
remain whole-body documents under OBS-4.13; bench values that contradict
derivation inputs force a revision, not a footnote.

## 7. Data sheet template

One data sheet per run. Raw time series are retained with the sheet;
summaries do not replace them. Retention follows OBS-12.6: at least
the parts/support period from last sale for conformance evidence.

```text
Protocol / revision:
Standard revision and requirement IDs:
Date, operator, witness (if any) and independence disclosure:
Test article ID, hardware revision, firmware/limit-table version:
Bundle/group map and sensor placement reference:
Declared ratings and criteria fixed before testing:
  rated continuous torque / speed + reference load:
  highest stated operating ambient:
  degraded ceiling %:
  thermal derating curve points and thresholds:
  drift threshold and detection bound:
  safe-function floor values + derivation reference:
Sample basis and worst-unit identification:
Fixture, load path, joint angles, skin/armour and cooling state:
Ambient measurement point and airflow:
Supply type, voltage/current, battery state-of-charge range:
Instrumentation: identity, accuracy, resolution, calibration date,
  per channel (torque, angle, length, temperature, ambient, supply):
Sequence steps run (thermal 4.1-4.9 / drift 5.1-5.8):
Fault injections: type, target, timestamp, expected behaviour:
Raw data files: names, channels, units, sample rates, timestamp base:
Results per step: measured values, units, uncertainties,
  pass / provisional / fail against criteria fixed before testing:
Aborts, anomalies, unexplained readings:
Calculations: steady-state trend, derating %, drift, uncertainty,
  worst-unit values (show arithmetic or code version):
Conclusion per requirement ID, with provisional items and expiry:
```

## 8. Calculations and pass rules

- **Steady-state trend.** For the final trend window, report hottest
  point change, fitted slope with uncertainty, delivered torque/speed
  mean and extremes as a percentage of rating, and any derating event.
  A continuing upward trend beyond measurement uncertainty fails the
  OBS-0.9 shape even if the window change is small.
- **Derating percentages.** Every percentage uses the anchored rating
  measured in §4 steps 2–3 as denominator (OBS-0.7). Report ceiling
  torque/speed in physical units and as a percentage; a percentage of
  peak, stall, no-load, or favourable-ambient performance is not a
  conformance number.
- **Drift.** Report drift in physical units — degrees, millimetres,
  newtons, percent of full scale — with the reference contacts used,
  detection count, and residual after recalibration. Unitless health
  scores may accompany, never replace, physical units.
- **Uncertainty propagation.** Combine sensor, reference, repeatability,
  and fixture terms by a stated method (root-sum-square for independent
  terms, or a justified alternative), and state coverage. Uncertainty
  that is not propagated is not reported; it is guessed.
- **Worst-unit reporting.** Where a rating or floor applies per bundle
  or unit, report every unit and name the worst. A production rating is
  a lower bound across units under OBS-0.4, not the best unit tested.
- **Pass / provisional / fail.** Pass requires criteria fixed before
  testing, met on the worst unit, with raw data retained. Provisional
  is available only through the OBS-0.10 register with expiry, for
  parameters whose values remain open; it is not a softer pass.
  Anything else is fail, and failed runs remain in the record.
- **No circular limits.** A limit published by the manufacturer after
  seeing bench results, or looser than a standard floor, does not
  convert a fail into a pass (OBS-0.2, OBS-0.3).

## 9. Worked example — invented numbers only

Every number in this section is **invented**. It shows the arithmetic
and record shape only. It is not measured data, not hardware
validation, and not compliance evidence. A real run replaces each
invented value with a measured one and keeps the same calculations.

**Invented test article.** Invented knee bundle group KB-1, invented
rated continuous torque 420 N·m, invented rated speed 1.2 rad/s under
an invented 180 N·m reference load, invented highest stated operating
ambient 35 °C, invented B3 degraded ceiling 35% of anchored ratings.

**Invented steady-state hold.** Invented ambient at the bundle
35.0 °C. Invented equilibrium reached after 45 minutes; invented hold
at rating 60 minutes after equilibrium. Invented hottest monitored
point 78.4 °C at the start of the final invented 30-minute window and
79.1 °C at the end: invented change 0.7 °C, inside the draft
≤1 °C window; invented trend slope 0.7 / 30 ≈ 0.023 °C/min, to be
compared with measurement uncertainty in a real run. Invented
delivered torque mean 417 N·m, invented minimum 414 N·m, invented
maximum 423 N·m. Draft ±2% band around the invented 420 N·m rating is
411.6–428.4 N·m, so the invented extremes sit inside the band and no
invented derating occurred. Verdict on invented numbers: pass shape;
real verdict requires measured data.

**Invented worst-unit check.** Invented steady-state torque capability
for three invented units: 428 N·m, 424 N·m, and 421 N·m. The worst
invented unit is 421 N·m, an invented margin of (421 − 420) / 420 ≈
0.24% above the invented rating. Had any invented unit fallen below
420 N·m, the rating would fail as a production lower bound regardless
of the invented average.

**Invented derating points.** Invented published curve: ceiling
315 N·m at an invented sensor temperature of 85 °C, which is
315 / 420 = 75% of the invented anchored rating; 210 N·m at an
invented 95 °C, which is 50%; dead-sensor B3 ceiling 147 N·m, which
is 35%. Invented measured ceiling at the first point 310 N·m:
310 / 315 ≈ 98.4% of the invented published value, an invented
deviation of about −1.6%, to be judged against the tolerance fixed
before a real test.

**Invented neighbour heating.** After invented release of one bundle
under load, invented neighbour temperature rises 12 °C in an invented
10 minutes and the invented combined ceiling settles at the 147 N·m
degraded value. A real run records the full invented-shape curve —
rise rate, time to derating, combined limit, safe-state availability —
with measured values.

**Invented drift detection.** Invented introduced sensor offset
2.0°, invented estimate 1.8° with invented uncertainty ±0.3°, detected
after an invented 2 qualifying reference contacts, inside the
three-contact bound. Invented tendon stretch 3.2 mm over an invented
800 mm tendon length is 3.2 / 800 = 0.4% length change, reported in
millimetres and percent, not as a health score.

**Invented uncertainty propagation.** Invented independent terms:
sensor 0.20°, reference 0.10°, repeatability 0.15°. Root-sum-square:
√(0.20² + 0.10² + 0.15²) = √0.0725 ≈ 0.27°. A real run states its
terms, independence justification, and coverage the same way.

**Invented safe-function bench inputs.** Invented degraded ceiling
147 N·m and 0.42 rad/s (35% of the invented ratings). Against invented
floor values carried from the paper walkthrough — standing hold
165 N·m, stepping 210 N·m, transition to seated/braced 120 N·m at
0.15 rad/s, seated/braced hold 60 N·m — the invented ceiling is below
the standing and stepping floors and above the transition and hold
floors: seated/braced only in degraded mode. Real floors require the
OBS-4.13 derivation and measured bench inputs from §6; invented floors
prove nothing about a real body.

## 10. Open calibration questions, prioritised

Real bench numbers must answer these, in roughly this order:

1. **Thermal steady state and derating.** What hold duration, trend
   window/tolerance, and ambient tolerance make knee ratings comparable
   across architectures, and where do derating points sit relative to
   damage/inspection thresholds for sleeves, insulation, and skin?
2. **Neighbour heating.** After FC-1 load shedding, how fast do
   neighbours heat, what combined ceiling results, and does the
   supported-safe-state transition survive the combined sequence?
3. **Sensor coupling.** How many bundles can share one temperature
   sensor before the farthest bundle escapes detection, and what
   placement makes per-bundle sensing affordable in connectors and
   harness failure modes?
4. **Drift magnitude and detection.** How much tendon creep and sensor
   bias accumulate under load, temperature, and time; what thresholds
   and reference-contact definitions detect them within three contacts
   without false alarms; what uncertainty can owner recalibration
   actually achieve?
5. **Derating-curve shape.** What curve shapes protect hardware without
   cliff-edge loss of function, for both temperature and drift
   uncertainty, by body class?
6. **Safe-function floor inputs.** Measured moment arms, ceiling
   capability across posture/temperature/supply, and transition
   torque/speed, feeding OBS-4.13 derivations; then floor values by
   class and posture.
7. **Supported-safe-state endurance.** Hold durations, contact-pressure
   and thermal limits during hold, summon-help energy budgets, and
   end-of-endurance behaviour under OBS-4.14 environment cases.
8. **Safety-manoeuvre bounds.** Whether any allowance above a degraded
   ceiling is justified, and its force/speed/duration/repetition caps
   under OBS-4.15.
9. **Sample and batch practice.** Unit-to-unit spread, batch definition,
   fault-injection sample sizes, and witness administration for §12
   evidence at production scale.

Until measured answers exist, the honest status of each affected
parameter is provisional with an OBS-0.10 expiry — not conformance by
prose.
