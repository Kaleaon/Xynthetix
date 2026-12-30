# Reference-body service walkthrough: paper exercise for the open-body service standard

**Date:** 2026-12-30

**Status:** paper exercise only. Every number in this document is
**invented and illustrative**. The reference body below is not a real
product, has not been built or tested, and provides no hardware,
safety, or compliance evidence. Its purpose is to exercise the
[open-body service standard](open-body-service-standard.md) draft v0.8
against one concrete set of invented numbers, walk failure cases
FC-1 through FC-8, and record where requirements collide, double-count,
or create perverse incentives.

Requirement IDs (`OBS-n`, `FC-n`) refer to the standard. Verdicts such
as “pass on paper” mean only that the invented design description is
consistent with the requirement as written. Because no hardware exists,
the witnessed/independently reproducible evidence required by §12 for
FC-1, FC-2, FC-5, and FC-6 does not exist either; a real body in this
state could not claim conformance for those cases.

## 1. Reference configuration (all numbers invented)

Reference configuration **RB-1/R1** (invented): a complete load-bearing
mobile body, class **B3** under the standard because its invented
functional mass exceeds 100 kg and a person relies on it for standing
and stepping. Tendon-driven electric actuation, separable skin/armour,
per-bundle thermal sensing, owner-replaceable battery pack, no
hydraulics.

| Item (invented) | Invented value | Standard reference |
|---|---:|---|
| Functional mass | 112.0 kg | OBS-0.8 |
| Declared stability ballast included in functional mass | 4.0 kg | OBS-0.8 |
| Packaging/shipping mass excluded from functional mass | 9.0 kg | OBS-0.8 |
| Body-only transaction price, reference configuration | $48,000 | OBS-0.8 |
| Bundled invoice total before unbundling | $61,000 | OBS-0.8 |
| Excluded bundle items: service plan / accessories / subscription | $7,500 / $2,700 / $2,800 | OBS-0.8 |
| Highest stated operating ambient | 35 °C | OBS-0.5, OBS-0.9 |
| Battery runtime at reference duty | 95 minutes | OBS-0.9 collision C5 |
| Parts/support period | 10 years from last sale | OBS-6.1 |

Unbundling check (invented numbers): $61,000 − $7,500 − $2,700 −
$2,800 = $48,000 body-only price. If the same body were discounted to
an actual body-only price of $44,000 (invented), OBS-0.8 requires the
buyer's fractions to be shown at $44,000 as the lower denominator; see
collision C2.

### Mass breakdown (all numbers invented)

| Subsystem (invented) | Invented mass |
|---|---:|
| Structure and joints | 34.00 kg |
| Actuators, muscle bundles, tendons | 28.00 kg |
| Battery pack (S3) | 11.20 kg |
| High-voltage distribution module (S3) | 5.60 kg |
| Sealed driver cartridges, 2 fitted (S3) | 6.72 kg |
| Skin and armour | 12.00 kg |
| Sensors and sensor skins | 4.48 kg |
| Compute and low-voltage electronics | 3.00 kg |
| Declared stability ballast | 4.00 kg |
| Fluids, fasteners, miscellaneous | 3.00 kg |
| **Functional mass total** | **112.00 kg** |

The 4.0 kg ballast is counted in functional mass because, in this
invented design, removing it changes collapse behaviour. Calling it
non-functional to improve S3 mass fractions would fail OBS-0.8; see
collision C3.

### Anchored ratings (all numbers invented)

| Rating (invented) | Invented value | Conditions (invented) |
|---|---:|---|
| Knee rated continuous torque | 420 N·m | 35 °C ambient at body, stated posture, skin fitted |
| Knee rated speed | 1.2 rad/s | Under 180 N·m reference load, 35 °C ambient |
| Shoulder rated continuous torque | 95 N·m | 35 °C ambient at body, stated posture |
| Shoulder rated speed | 1.8 rad/s | Under 40 N·m reference load, 35 °C ambient |
| Grip rated continuous force | 180 N | Stated grip width, 35 °C ambient |
| B3 degraded ceiling, knee | 147 N·m and 0.42 rad/s | 35% of anchored ratings, OBS-4.7 |
| Invented minimum safe-function floor, knee standing hold | 165 N·m | OBS-4.10; invented posture/load conditions |
| Invented minimum safe-function floor, knee stepping | 210 N·m | OBS-4.10; invented posture/load conditions |
| Invented minimum safe-function floor, transition to seated/braced | 120 N·m and 0.15 rad/s | OBS-4.10; invented support conditions |
| Invented minimum safe-function floor, seated/braced hold | 60 N·m | OBS-4.10; invented support conditions |
| B3 degraded window | 3 calendar days, 5 power-ups | Per fault episode, OBS-4.7 |
| Annual degraded cap | 21 days per fault-episode identity and per subsystem per rolling 12 months | OBS-4.7, OBS-4.11; maker-caused extension days excluded from wearer allowance |

Steady-state test shape (invented application of OBS-0.9 draft floor):
hold at rating at least 60 minutes after equilibrium, hottest monitored
point changing no more than 1 °C over the final 30 minutes, delivered
torque/speed within ±2% of rating, ambient measured at the body. The
invented equilibrium time is 45 minutes, so the full invented test
lasts 105 minutes — longer than the invented 95-minute battery runtime.
That collision is recorded as C5.

Safe-function arithmetic (invented numbers): the B3 degraded knee
ceiling is 147 N·m. The invented standing floor is 165 N·m and the
invented stepping floor is 210 N·m, so the ceiling is below both:
RB-1 must not stand or step in degraded mode even though retained
hardware capability after one bundle rupture is an invented 315 N·m.
The invented transition-to-seated/braced floor is 120 N·m at
0.15 rad/s, inside the 147 N·m / 0.42 rad/s ceiling, and the invented
seated/braced hold floor is 60 N·m. The invented design states no
safety-manoeuvre allowance above the ceiling, so exceeding 147 N·m in
degraded mode is prohibited. This is collision C13, resolved in shape
by OBS-4.10; exact floor values remain open parameters. Under v0.6 the
invented floor values above also fail OBS-4.13 as stated, because this
paper exercise publishes no derivation model — posture geometry, mass
distribution, carried load, surface/support assumptions, moment arms,
margins, and sensitivity — from which a reviewer could recompute them;
and the invented seated/braced state is unspecified for the OBS-4.14
no-chair, uneven-surface, and wearer-unable-to-assist cases, hold
duration, pressure/thermal limits, summon-help endurance, and
end-of-endurance behaviour. RB-1 therefore remains seated/braced only
in degraded mode, and additionally provisional on floor derivation and
safe-state environment specification. The
[knee-bundle bench protocol](knee-bundle-bench-protocol.md) defines how
the knee inputs to a real derivation are measured; its worked example
reuses invented numbers and is not evidence.

## 2. S3 units and aggregate fractions (all numbers invented)

| S3 unit (invented) | Fitted | Invented unit mass | Mass fraction | Invented unit price | Price fraction |
|---|---:|---:|---:|---:|---:|
| Battery pack | 1 | 11.20 kg | 10.0% | $4,800 | 10.0% |
| High-voltage distribution module | 1 | 5.60 kg | 5.0% | $3,360 | 7.0% |
| Sealed driver cartridge | 2 | 3.36 kg each | 3.0% each | $1,920 each | 4.0% each |
| **Aggregate fitted S3** | **4 units** | **23.52 kg** | **21.0%** | **$12,000** | **25.0%** |

Arithmetic (invented numbers): aggregate mass 11.20 + 5.60 + 2×3.36 =
23.52 kg, which is 21.0% of 112.0 kg. Aggregate price $4,800 + $3,360 +
2×$1,920 = $12,000, which is exactly 25.0% of the $48,000 body-only
price — on the draft aggregate ceiling, with no margin. At an invented
discounted actual price of $44,000 the same units are 27.3% by price
and exceed the ceiling; see collision C2.

Per-unit verdict on paper: each unit is at or under the 10% per-unit
presumptive ceiling. Aggregate verdict on paper: mass passes, price
passes only exactly at the reference price. A design this close to a
ceiling should expect provisional status from ordinary price movement.

### Service classes (invented assignment)

| Part class (invented examples) | Class | Notes (invented) |
|---|---|---|
| Skin/armour panels, fingertip surfaces, filters, seals | S1 | Hand tools, where the body stands |
| Muscle bundle cartridges, tendons, sensor pods, hand module | S1/S2 | S1 replacement, S2 bench rebuild with published fixtures |
| Battery pack, HV distribution, sealed driver cartridges | S3 | Hazard-controlled unit swap, OBS-7.4 boundary case required |
| Depot-only repair | S4 | Not used; would fail §8 for a serviceable part |

Routine-repair S3 crossings (invented): FC-1, FC-3, FC-4, FC-7, and
FC-8 repairs cross zero S3 boundaries. FC-5 driver replacement crosses
one S3 boundary. FC-6 recalibration crosses none. Battery replacement
crosses one S3 boundary by definition. A routine wear repair crossing
more than that would need a hazard proof under OBS-8.2.

## 3. Spares basket (all numbers invented)

Minimum basket under OBS-6.7 for reference configuration RB-1/R1.
Prices are invented, validity is an invented 12 months from sale, and
labour, shipping, tax, tooling, and consumables beyond the listed parts
are excluded line by line in this invented table.

| Basket line (invented) | Lines satisfied | Invented price |
|---|---|---:|
| Skin/armour panel set, highest-wear consumable | Consumable, FC-7 | $600 |
| Tendon set, highest-wear consumable | Consumable, FC-3 | $450 |
| Fingertip surface set | Consumable | $180 |
| Filters and seals set | Consumable | $120 |
| Hand module, highest-wear module | Module, FC-4 | $1,450 |
| Knee muscle bundle cartridge | Module, FC-1, FC-5 | $980 |
| Battery pack | Battery, most expensive S3 unit | $4,800 |
| Manual joint-release service kit | FC-2 | $140 |
| Joint sensor pod | FC-3, FC-8 | $320 |
| Connector and cable repair kit | FC-4 | $210 |
| Bundle thermal sensor | FC-5 | $95 |
| Calibration reference kit | FC-6, FC-3 | $260 |
| Armour panel, single | FC-7 | $380 |
| Contact-sensor skin section | FC-8 | $540 |
| **Basket total (invented)** |  | **$10,525** |

Arithmetic (invented numbers): the lines sum to $10,525, which is 21.9%
of the $48,000 body-only price.

Plain buyer sentence for this invented body, stated without
softening: **the minimum spares basket costs $10,525, which is 21.9%
of the $48,000 body-only price — more than one fifth of the price of
the body again — valid for an invented 12 months from sale and then
indexed by the stated method, excluding labour, shipping, tax,
tooling, and consumables beyond the listed parts.** Every number in
that sentence is invented and illustrative.

The battery satisfies both the battery
line and the most-expensive-S3 line and is priced once, as OBS-6.7 now
states explicitly; pricing it twice would give $15,325 and misstate
the cost of keeping the body. See collision C1.

## 4. Escrow and provisional register (all details invented)

Escrow arrangement (invented): pooled escrow through a named
independent agent, with RB-1's deposit, funding, audit, and release
rights segregated from other models. Audit at deposit, at each
hardware/firmware revision, and at least every two years; invented cure
period 30 days, after which dependent claims become provisional under
OBS-0.10. Release triggers: discontinuation, insolvency, support
expiry, failure to supply within the contract period, or abandonment of
repair software/diagnostics, operable without court action.

Example provisional register entries (invented):

| Item (invented) | Extent | Expiry (invented) | Cure |
|---|---|---|---|
| Aggregate S3 price fraction at discounted prices | 27.3% at $44,000 actual price vs 25% ceiling | Earlier of 2027-06-30 or revision R2 | Reduce driver cartridge price or re-boundary HV module |
| Steady-state battery test | 105-minute test exceeds 95-minute runtime | Earlier of 2027-03-31 or revision R2 | Publish battery and mains ratings separately |
| FC-5 sensor-harness failure rate | Unknown; no hardware | Earlier of 2027-09-30 or revision R3 | Bench fault-injection data |

Each entry expires automatically under OBS-0.10. A delayed R2 does not
extend the 2027 dates.

### Ageing, episode identity, and simultaneous faults (all numbers invented)

Reference-configuration ageing under OBS-0.11 (invented example):
conformance fractions for RB-1/R1 are assessed at sale and at each
revision against the $48,000 invented body-only price and 112.0 kg
invented functional mass. The invented spares basket is valid for
12 months, then indexed by an invented stated method of 3% per year:
after one indexed year the basket disclosure price is
$10,525 × 1.03 = $10,840.75 (invented arithmetic). If the maker
instead raises the basket to an invented $12,000, the $1,159.25 above
the indexed amount is a maker increase: it is disclosed, the basket
fraction is restated against the current disclosure denominator, and
it is assessed at the next revision. General inflation tracked by
the stated index does not retroactively fail the body as sold, and
the ageing $48,000 sale denominator must not be used to hide the
maker increase.

Fault-episode identity under OBS-4.11 (invented example): a knee
extensor bundle rupture is episode identity “knee-extensor subsystem
+ rupture mode”. Reclassifying it as a thermal derate, splitting it
into per-bundle sub-faults, or clearing and re-reporting it does not
reset its 3-day, 5-power-up, or annual allowances. A later distinct
knee thermal-sensor failure starts its own episode clock but accrues
against the same knee subsystem annual cap of 21 invented draft days
per rolling 12 months.

Simultaneous faults under OBS-4.12 (invented example): if FC-1
bundle rupture and FC-5 thermal derating overlap at the knee, the
most restrictive ceiling governs — here the invented 147 N·m B3
degraded ceiling, or lower if thermal derating requires it — calendar
degraded time accrues once for the body while both episode identities
and the knee subsystem cap accrue, power-ups count against both
episodes, and the report names both faults with the single combined
limit. Because 147 N·m is below the invented standing and stepping
floors, the combined state is seated/braced under C13, not standing.

## 5. Failure-case walkthrough FC-1 to FC-8 (all numbers invented)

### FC-1 — Muscle bundle rupture mid-gesture (invented scenario)

- **Fault (invented):** one of four knee extensor bundles ruptures at
  300 N·m demand; invented force loss 105 N·m, leaving 315 N·m
  capability against a 420 N·m rating.
- **Behaviour:** load sheds to the remaining bundles, knee motion is
  limited, and the controller caps knee torque at the B3 degraded
  ceiling of 147 N·m (invented rating arithmetic) until repair, rather
  than letting neighbours absorb full load indefinitely. Under C13 /
  OBS-4.10 that ceiling is below the invented standing floor of
  165 N·m and stepping floor of 210 N·m, so RB-1 must not stand or
  step degraded; it transitions directly to seated/braced, whose
  invented transition floor is 120 N·m inside the ceiling, and holds
  there at the invented 60 N·m floor. Retained invented capability of
  315 N·m does not authorise exceeding the ceiling, and this invented
  design states no safety-manoeuvre allowance.
- **Report:** plain-language local report naming the bundle, force lost,
  retained motion, the seated/braced transition and why standing/stepping
  is not permitted degraded, and repair, through visual, haptic, and
  text/data channels under OBS-4.2.
- **Repair:** single bundle cartridge replacement, S1, invented lead
  time 2 days, listed hand tools, no S3 crossing, performed from the
  supported safe state.
- **Calibration/self-test:** tendon tension check, low-force self-test,
  then calibration before full force returns.
- **Degraded accounting:** 2 invented days inside the B3 3-day window;
  confirmations logged at each power-up.
- **Evidence required:** witnessed for B3 under §12. None exists; paper
  only.
- **Verdict:** pass on paper only as a supported-safe-state case,
  provisional in reality; fail on paper if claimed as continued
  standing/stepping degraded, because the invented 147 N·m ceiling is
  below the invented 165 N·m standing and 210 N·m stepping floors
  (C13). Load shifting to neighbouring bundles heats them, which
  collides with FC-5; see C7.

### FC-2 — Power loss mid-stand or mid-step (invented scenario)

- **Fault (invented):** battery disconnect during a step; invented
  joint travel before brake engagement 8 degrees at the knee, invented
  descent rate limit 0.15 m/s.
- **Behaviour:** controlled joint-limited collapse to a seated safe
  state; no rigid lock, no free drop, within invented published limits.
- **Report:** on restart, power loss, braked/released joints, and safe
  manual actions are stated; no motion before explicit re-enable.
- **Repair/recovery:** manual joint releases work unpowered; battery
  reseat or S3 battery swap if the pack is faulty, one S3 crossing.
- **Calibration/self-test:** joint-state plausibility and low-force
  self-test after re-enable.
- **Degraded accounting:** none if power is restored and self-test
  passes; a faulty battery enters OBS-4.7 accounting.
- **Evidence required:** witnessed collapse evidence for B3. None
  exists; paper only.
- **Verdict:** provisional. The invented 4.0 kg stability ballast is
  part of why collapse is controlled, which is why it counts as
  functional mass; see C3.

### FC-3 — Sensor drift or tendon stretch (invented scenario)

- **Fault (invented):** knee tendon stretch of 6 mm producing a
  2.5-degree joint estimate offset; invented published threshold
  1.5 degrees.
- **Behaviour:** drift estimated against hard-stop and gravity
  references, reported in degrees and millimetres with uncertainty,
  detected within three qualifying reference contacts, speed/force
  derated along the published curve.
- **Report:** sensor/tendon named, offset and uncertainty stated,
  limit imposed and recalibration steps given.
- **Repair:** owner recalibration with the calibration reference kit,
  no proprietary jig; tendon replacement alone if reject criteria are
  met, zero S3 crossings.
- **Calibration/self-test:** recalibration restores accuracy; lifetime
  drift history remains in the owner log.
- **Degraded accounting:** derating follows the curve; full degraded
  episode accounting applies only if OBS-4.7 limits are invoked.
- **Evidence required:** independently reproducible test; paper only
  here.
- **Verdict:** pass on paper. If the contact stream is distrusted under
  FC-8, its contacts do not qualify as references; see C8.

### FC-4 — Connector, cable, or fastener failure (invented scenario)

- **Fault (invented):** hand-module connector opens one conductor;
  separately, one panel fastener strips during service.
- **Behaviour:** loss confined to the hand segment; rest of body
  remains controllable and reports the segment, not a whole-body
  failure.
- **Report:** connector location, function lost, and whether operation
  may continue.
- **Repair:** keyed labelled connector reseat or cable-kit replacement,
  S1, zero S3 crossings; stripped fastener removed by the documented
  extraction method without parent damage.
- **Calibration/self-test:** hand self-test and connector seating check.
- **Degraded accounting:** none beyond the repair interval if the hand
  is isolated safely.
- **Evidence required:** fault-injection sample per batch; paper only
  here.
- **Verdict:** pass on paper. Per-bundle thermal sensors add connectors
  that can themselves fail this way; see C6.

### FC-5 — Actuator thermal runaway or overheating (invented scenario)

- **Fault (invented):** one knee bundle reaches an invented 85 °C
  warning threshold with neighbours at 55 °C under blocked cooling;
  then its temperature sensor is disconnected.
- **Behaviour:** per-bundle sensing detects the local rise, derates and
  shifts load before the invented 95 °C damage threshold, warns the
  wearer; sensor loss produces unknown-and-derated operation at or
  below 35% of anchored rating for B3, never assumed cool.
- **Report:** hot or unsensed bundle named, temperature or unknown
  state, derating applied, cooling and inspection required.
- **Repair:** bundle, sensor, driver, or cooling path replaced alone;
  driver replacement crosses one S3 boundary, sensor replacement
  crosses none.
- **Calibration/self-test:** thermal-sensor plausibility, low-force
  test, thermal history retained.
- **Degraded accounting:** B3 ceiling and window apply; invented sensor
  lead time 1 day, inside the window. If this overlaps FC-1 at the same
  knee, OBS-4.12 most-restrictive-ceiling and dual episode/subsystem
  accounting apply and the combined state is seated/braced under C13.
- **Evidence required:** witnessed for B3. None exists; paper only.
- **Verdict:** provisional. Sensor granularity trades against connector
  count and harness cost; see C6. Load shifted from FC-1 can create
  this case; see C7.

### FC-6 — Repair completed but calibration is stale (invented scenario)

- **Fault (invented):** knee bundle replaced, old calibration retained,
  invented tension error 12%.
- **Behaviour:** full force refused; affected subsystem capped at the
  B3 degraded ceiling, 147 N·m invented arithmetic, with re-warning at
  each power-up and logged confirmations. Under C13 / OBS-4.10 that
  ceiling is below the invented standing and stepping floors, so
  degraded operation and low-force testing happen seated/braced or
  while transitioning directly there; RB-1 must not stand or step on
  stale calibration.
- **Report:** repaired part, stale calibration, limit, remaining
  degraded allowance, and exact recalibration step stated. The body is
  not reported as fully repaired.
- **Repair:** owner recalibration and low-force self-test, offline, no
  manufacturer account, zero S3 crossings.
- **Calibration/self-test:** mismatch detected at low force; correct
  calibration restores operation; log keeps the full sequence.
- **Degraded accounting:** invented complication — the calibration
  reference kit is out of stock with a 9-day lead time, beyond the B3
  3-day window. Under OBS-4.7 the cap extends day-for-day at maker
  cost, extension days logged against the maker and not charged to the
  wearer's annual allowance, safety ceiling unchanged. The extension
  does not authorise standing/stepping below the safe-function floor:
  the wearer remains seated/braced, uses a loaner, or receives funded
  independent repair at maker cost. Episode identity is “knee-extensor
  subsystem + stale-calibration mode” under OBS-4.11; reclassifying it
  does not reset allowances.
- **Evidence required:** witnessed for B3. None exists; paper only.
- **Verdict:** fail without the maker-supply extension and fail if
  standing/stepping degraded; pass on paper with the extension plus
  seated/braced safe state under C13. How long such an extension may
  run, and what loaner is equivalent for a fitted body, remain open;
  see C4 and C13.

### FC-7 — Armour or skin panel damage (invented scenario)

- **Fault (invented):** forearm armour panel cracked; tactile sensing
  under the panel reduced, muscle function intact.
- **Behaviour:** muscle and remaining sensing keep working; reduced
  protection/tactile function is stated with any operating limit.
- **Report:** panel named, retained function and replacement procedure
  given.
- **Repair:** panel independently removable, S1, zero S3 crossings;
  published drawing/material allows local remake.
- **Calibration/self-test:** tactile self-test after refit; mis-seated
  panel detected.
- **Degraded accounting:** none if protection limits are respected.
- **Evidence required:** locally made panel fit/inspection test; paper
  only here.
- **Verdict:** pass on paper.

### FC-8 — Total sensor loss or false contact (invented scenario)

- **Fault (invented):** foot contact sensor freezes reporting contact
  during swing phase; separately, joint sensor stream stops.
- **Behaviour:** affected estimates treated as unknown; stepping and
  force application depending on them are limited; the body does not
  step as though false contact were true.
- **Report:** untrusted estimate named, capability limit and inspection
  required, through OBS-4.2 channels.
- **Repair:** sensor, cable, or connector reseat/replacement alone,
  zero S3 crossings; recalibration against published references.
- **Calibration/self-test:** recovery only after plausible signal and
  recalibration/self-test pass; fault history retained.
- **Degraded accounting:** OBS-4.7 accounting if degraded operation is
  owner-confirmed; otherwise safe limited state.
- **Evidence required:** kill/freeze/saturate/spoof tests per sensor
  class; paper only here.
- **Verdict:** provisional. Distrusted contacts cannot serve as FC-3
  drift references, so drift detection may stall while FC-8 persists;
  see C8.

## 6. Requirement collisions (invented numbers, real tensions)

| ID | Collision | Severity | Proposed resolution |
|---|---|---|---|
| C1 | Battery is both the basket battery line and the most expensive S3 unit; naive basket pricing double-counts it ($15,325 invented vs $10,525) | Medium | Fixed in v0.4: OBS-6.7 lists overlapping parts once with every line satisfied named |
| C2 | Aggregate S3 price fraction sits exactly at 25.0% at the $48,000 reference price and exceeds it at a $44,000 discounted actual price; padding list price or bundling services would game the denominator | High | Fixed in v0.4: OBS-0.8 unbundling, reference configuration, lower denominator governs buyer claims; exact ceiling margin remains a design risk |
| C3 | Stability ballast improves FC-2 collapse but excluding it as non-functional would improve mass fractions and could move body class | High | Fixed in v0.4: OBS-0.8 counts ballast that affects function/stability/collapse/safety as functional and declared |
| C4 | B3 degraded window is 3 days but invented parts lead time is 9 days; strict expiry strands the wearer, indefinite extension recreates permanent degraded mode | High | Partly fixed in v0.4: OBS-4.7 maker-cost extension logged against maker; v0.5 adds that extension never authorises standing/stepping below the OBS-4.10 floor; maximum extension and loaner equivalence needs judgement (§14) |
| C5 | OBS-0.9 steady-state test lasts an invented 105 minutes, longer than the 95-minute battery runtime; mains testing may hide battery voltage sag | Medium | Fixed in v0.4: OBS-0.9 supply state must represent sold operation or rating is labelled mains-only with lower battery rating governing ceilings; exact state-of-charge range open |
| C6 | Per-bundle thermal sensing (FC-5) adds sensors, connectors, and harness that can fail under FC-4 and add cost/mass | Medium | Needs judgement: coupling arguments and sensor placement remain architecture-specific (§14); shared sensing already requires proof under OBS-4.8 |
| C7 | FC-1 load shedding heats neighbouring bundles and can trigger FC-5; single-fault acceptance tests may pass while the combined sequence fails | High | Partly fixed in v0.5: OBS-4.12 simultaneous-fault accounting and most-restrictive ceiling; combined-fault acceptance sequence and test matrix remain open (§14) |
| C8 | FC-8 distrust of contact data removes the reference contacts FC-3 needs for drift detection within three contacts | Medium | Fixed in v0.4: OBS-4.3 distrusted contacts are not qualifying references and the manual states fallbacks; detection bound while distrust persists remains open |
| C9 | Pooled escrow helps low-volume makers but concentrates agent-failure risk across models | Medium | Partly fixed in v0.4: OBS-6.8 segregation per model; pooled funding/segregation audit practice remains open |
| C10 | Spares-basket price validity is an invented 12 months against a 10-year support period; basket cost can drift after purchase | Medium | Partly fixed in v0.5: OBS-0.11 indexation, denominator ageing, and maker-increase disclosure; validity floor and index choice remain open (§14) |
| C11 | B3 witnessed FC-1/FC-2/FC-5/FC-6 evidence and per-batch fault injection are expensive and partly destructive | Medium | Needs judgement: batch/sample/witness administration in §14; evidence duty itself stands |
| C12 | Provisional expiry by named revision alone can be delayed indefinitely by delaying the revision | High | Fixed in v0.4: OBS-0.10 expiry is the earlier of date or revision, with a date backstop required |
| C13 | Degraded ceiling vs minimum safe function: invented FC-1/FC-6 knee ceiling 147 N·m is below invented standing floor 165 N·m and stepping floor 210 N·m, while retained capability is 315 N·m; obeying the ceiling while standing is unsafe, exceeding it breaks degraded limits | High | Fixed in shape in v0.5: OBS-4.10 pairs every ceiling with a safe-function floor, requires transition to a supported safe state on conflict, prohibits unstated safety-manoeuvre exceedance, and requires FC-1/FC-6 load-bearing tests at the ceiling; exact floor values remain open (§14). V0.6 closes the description-substitutes around it: OBS-4.13 requires the floor derivation model, OBS-4.14 requires no-chair/uneven-surface/wearer-unable-to-assist safe-state specification and endurance, OBS-4.15 caps safety-manoeuvre repetitions per episode/year with wearer reporting. RB-1 verdict: seated/braced only degraded, provisional on floor derivation and safe-state environment specification |

## 7. What this exercise does and does not show

It shows, on invented numbers, that the standard's denominators,
ceilings, safe-function floors, basket, escrow, and failure cases can
be computed and checked against each other, and it surfaced thirteen
collisions, most of which v0.4–v0.8 fix or partly fix in requirement
text. The plain buyer result for this invented body remains: spares
basket $10,525, 21.9% of the $48,000 body-only price, invented
validity and exclusions as stated in §3. It does not
show that any real body meets the standard, that the invented ratings
are achievable, that collapse or thermal behaviour would match the
invented values, or that the draft floors are correctly calibrated.
Those need bench hardware, hazard analysis, and witnessed tests.

Next useful step: replace invented values with measured ones subsystem
by subsystem as bench data exists, keep the collision table alive, and
promote collisions marked open or needs-judgement into §14 decisions
rather than prose. The first subsystem method is now written down: the
[knee-bundle bench protocol](knee-bundle-bench-protocol.md) covers knee
thermal behaviour, gait duty cycle, ageing/cycle state, and drift with
shakedown, sample, pre-registration, configuration-freeze, and
destructive-sequencing rules, a data sheet, calculations, and an
invented worked example. Its operational sequence — exploratory shakedown
unit, anomaly disposition, pre-registration, then the claim-bearing sample
under a frozen configuration — changes no verdict here; this paper body
has no shakedown unit either. Structural holes are addressed in requirement
text; what remains is calibration — measured numbers from
production-representative samples under pre-registered criteria, floor
derivations checked against bench inputs, and safe-state endurance under
real environment cases. This paper body, with no units, no sample, and no
ageing state, would support provisional claims only under OBS-12.7 and
OBS-12.10 even if its invented numbers were measured on one unit.
