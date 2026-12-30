# Open-body service standard: owner-repairable synthetic bodies

**Date:** 2026-12-30

**Status:** draft standard, v0.8, for design and review. Requirements are
numbered (`OBS-n`) and each carries a verification method, so a builder can
design against it and a buyer, wearer, or reviewer can test a delivered body
against it. Parameters this project has not settled are marked **open** in
place and collected in §14. Draft floors in §0 are operative for review:
a design may be stricter, but it may not pass by publishing a laxer private
limit and then meeting only itself. Denominators are defined in OBS-0.8 so
fractions cannot be improved by padding price or mass, steady-state criteria
have a floor shape in OBS-0.9, and provisional status expires under
OBS-0.10. Degraded ceilings are paired with minimum safe-function floors
under OBS-4.10, fault episodes cannot be split
to reset allowances under OBS-4.11, simultaneous faults are accounted under
OBS-4.12, and reference-configuration ageing is governed by OBS-0.11.
Safe-function floors carry a published derivation model under OBS-4.13,
supported safe states are specified and tested without assuming a helpful
environment under OBS-4.14, and any safety-manoeuvre allowance is capped
per episode and per year and reported to the wearer under OBS-4.15.
Bench evidence carries a sample floor and selection rule, timestamped
pre-registration, a mandatory trend-fit method judged against instrument
uncertainty, and an ageing-state scope under OBS-12.7–OBS-12.10; a single
tested unit supports provisional claims only. Claim-bearing bench work is
operationally locked under OBS-12.11–OBS-12.13: an exploratory shakedown
unit proves the bench before the claim sample is touched, firmware and
limit tables are frozen across that sample, and destructive or
life-consuming steps run last or on designated sacrificial units.
A paper [reference-body service walkthrough](reference-body-service-walkthrough.md)
exercises this draft against one invented body to expose requirement
collisions; it is not hardware evidence. A
[knee-bundle bench protocol](knee-bundle-bench-protocol.md) defines how
thermal and drift numbers for one subsystem are to be measured, recorded,
and calculated; its worked example uses invented numbers only and is not
measured bench data.

This is not a safety or compliance certification, legal advice, or a
substitute for applicable product-safety standards, a hazard analysis, or
competent engineering review. It states serviceability requirements only.

**Relation to the rest of the repo.** The
[safety standards landscape](safety-standards-personal-robots.md),
[contact-force model](contact-force-limits-model.md),
[battery safety note](battery-safety-soft-body.md),
[cybersecurity note](cybersecurity-protection-against-corruption.md), and
[power distribution note](power-distribution-charging.md) cover avoiding
harm. The [skin systems survey](skin-systems-survey.md),
[tendon-drive note](tendon-drive.md),
[joint design survey](joint-design-survey.md), and
[head and face note](head-and-face.md) cover major subsystems. This standard
covers the other half of living in a body: being able to open it, understand
what failed, mend it, and keep it running without the manufacturer's
permission.

## Principles

1. **Mendable first.** The normal remedy for a failed serviceable part is
   repair or replacement in place, not shipment of the whole body.
2. **Fail soft, never fail rigid by surprise.** A fault should shed load,
   limit motion, preserve mobility and communication where possible, and move
   toward a controlled safe state.
3. **Faults are legible where they happen.** Every fault is reported to the
   wearer/owner in plain language at the time it happens: what failed, what
   capability is reduced, whether continued operation is safe, and what repair
   is needed. A body that knows it is hurt but tells only a distant service
   centre is not mendable in any useful sense; it is leased.
4. **Drift is evidence.** Sensor bias, tendon stretch, calibration offsets,
   thermal derating, and controller compensation are logged with uncertainty,
   not silently absorbed until failure.
5. **Layers stay separable.** Skin and armour are serviceable outer layers;
   muscle/actuation, sensing, structure, power, and compute underneath remain
   independently inspectable and replaceable.
6. **No permission locks.** Parts pairing, activation locks, account checks,
   expiring repair software, and undocumented handshakes must not disable a
   body after a legitimate repair.
7. **No circular pass.** Where this standard sets a floor or ceiling, the
   design must meet that bound. Where a bound is still open, the design must
   publish its number in this standard's units and test conditions, with
   evidence; silence, vagueness, or a private limit chosen after the fact is
   failure, not conformance. Rated values used as denominators are anchored
   by OBS-0.5–OBS-0.7, not defined down by the manufacturer.
8. **Degraded mode is a bridge, not a residence.** A fault may reduce force,
   speed, or function for a bounded time while repair is arranged. It must
   not become permanent full operation carrying only a warning, and paperwork
   alone does not renew it.
9. **Boundaries are judged in aggregate.** A service boundary that looks small
   unit by unit can still recreate depot dependence in total. S3 mass, price,
   and routine-repair crossings are therefore published for the whole body,
   not only per unit.
10. **Denominators are not padding.** Price fractions use the unbundled
    body-only transaction price and mass fractions use functional mass, both
    for a named reference configuration (OBS-0.8). A fraction improved by
    bundling services into the price or ballast into the mass is gaming, not
    serviceability.
11. **Provisional means dated.** A provisional excess, deviation, or temporary
    non-conformance carries an expiry date or named revision, whichever comes
    first. After expiry the claim is non-conforming until cured and retested
    (OBS-0.10).
12. **A ceiling never orders an unsafe state.** A degraded force/speed ceiling
    is paired with a minimum safe-function floor: the capability needed to
    reach and hold a supported safe state. If the two conflict, the body
    transitions to that supported state — seated, braced, lowered, externally
    supported, or summoning help — rather than standing or stepping below the
    floor or exceeding the ceiling for ordinary operation (OBS-4.10).
13. **Allowances cannot be renamed away.** Fault-episode identity follows the
    part/subsystem and failure mode, not the label in a log. Splitting,
    reclassifying, or sequencing faults does not reset degraded allowances,
    and simultaneous faults take the most restrictive applicable ceiling
    (OBS-4.11, OBS-4.12).
14. **Denominators age in the open.** Fractions are assessed at sale and at
    revision, the spares basket is indexed by a stated method, and neither
    general inflation nor maker price increases are hidden inside an ageing
    reference configuration (OBS-0.11).
15. **A floor without its derivation is another denominator.** A published
    safe-function floor value is conformance evidence only with the model
    that produced it — posture, mass, load, surface, geometry, margins, and
    sensitivity — in enough detail for an independent reviewer to recompute
    it and challenge the assumptions (OBS-4.13).
16. **The safe state must work where the fault happens.** A supported safe
    state that assumes a chair, a level floor, or a wearer able to assist is
    a description, not a safe state. No-chair, uneven-surface, and
    wearer-unable-to-assist cases, hold endurance, and what happens when
    endurance runs out are specified and tested (OBS-4.14).
17. **Emergency allowances are counted and told.** A safety manoeuvre above
    a degraded ceiling is bounded in repetitions per episode and per year,
    escalates with use, and is reported to the wearer in plain language —
    not only written to a log the wearer may never see (OBS-4.15).

## Why this standard exists

Home humanoids stopped being hypothetical at the end of 2026: 1X began NEO
deliveries to friends and family in the San Francisco Bay Area, with developer
deliveries planned from 2027 and general availability still undated, and it
removed remote human teleoperation from the core product in favour of onboard
operation. Contemporary pricing coverage listed $20,000 to own or $499/month.
Those facts make the service question concrete. They do not by themselves
establish any particular manufacturer's repair terms, and this standard makes
no claim about them.

The question is simple: when a hand, tendon, sensor, battery, or skin section
fails at 2 a.m., does the person living in or relying on the body get screws, a
spare, diagnostics, and a manual — or a shipping label and weeks without the
body? A synthetic body is closer to a house, a wheelchair, and a prosthesis
than to a phone: long-lived, load-bearing, personal, and needed every day.
This standard states what “serviceable” means concretely enough to fail a
product that only claims it.

**Scope.** Any complete or partial synthetic body — humanoid, animal-form, or
otherwise — sold, leased, or given to a person to live in or operate as their
own. “Owner” below means that person and any repairer they designate. Where
the person in the body and the legal owner differ, the person in the body
holds the diagnostic, safety, and repair-information rights in this standard.

## 0. Anti-circularity floors and body classes

A manufacturer-written limit is evidence only when it is stated before the
test, in comparable units, under stated conditions, and against a floor the
manufacturer did not choose for itself. This section supplies draft floors for
the parameters most easily gamed. The values are reviewable; while they stand,
they bind.

Body classes for this section are:

- **B1 — partial body:** a limb, hand, head, tail, or other subsystem sold for
  attachment to a person or a larger body.
- **B2 — human-scale mobile body:** a complete mobile body up to 100 kg.
- **B3 — large or load-bearing body:** a complete body over 100 kg, or any
  body whose failure can drop, crush, or strand a person relying on it.

Class boundaries are **open** (§14), especially for assistive and animal-form
bodies. Until they settle, a design states its class and the mass, load, and
reliance assumptions behind that choice; choosing a lighter class to escape a
floor is non-conformance.

Plainly stated, body class currently changes only a few numbers. B3 is stricter
where failure energy and reliance scale: degraded-mode force/speed and duration
in the table below, dead-thermal-sensor derating, collapse evidence in FC-2,
witnessed-evidence duties in §12, and the safe-function floor duties in
OBS-4.10. Minimum safe-function floor values are per class and posture; exact
values remain draft/open in §14. B1, B2, and B3 do **not** yet have
different draft values for panel cycles, drift-detection contacts, parts/support
period, consumable-life basis, per-unit or aggregate S3 ceilings, spares-basket
composition, escrow audit, or raw-data retention. Those equal values are a
known gap, not evidence that risk is equal across classes; §14 keeps the
missing class-specific floors open rather than inventing precision.

| Parameter | Draft floor / ceiling | Units and test conditions |
|---|---|---|
| Rated continuous force (OBS-0.5) | Anchored rating: force sustainable indefinitely without derating at the highest stated operating ambient | Newtons or newton-metres at the stated joint/end effector, load direction, posture, supply, cooling, and skin/armour state; thermal steady state demonstrated by test |
| Rated speed (OBS-0.6) | Anchored rating: speed sustainable indefinitely without derating under the reference load at the highest stated operating ambient | Radians/second, degrees/second, or metres/second as applicable, under stated load/inertia, direction, range, supply, and cooling; no-load peak speed is not rated speed |
| Degraded-mode force and speed (OBS-4.7) | B1/B2: ≤50% of anchored rated continuous force and ≤50% of anchored rated speed. B3 draft: ≤35% of each. Lower where the hazard analysis requires | Percent of anchored ratings under OBS-0.5–OBS-0.7, measured at the joint or end effector under the manual's reference load |
| Degraded-mode duration (OBS-4.7) | B1/B2: ≤7 calendar days and ≤10 power-ups per fault episode. B3 draft: ≤3 calendar days and ≤5 power-ups. Draft annual cap: ≤21 total degraded days per fault episode identity and per subsystem per rolling 12 months | Calendar time and power-up count from first fault report; episode identity under OBS-4.11; renewal requires changed physical state, repair attempt, or recalibration with evidence — not a new assessment alone |
| Minimum safe-function floor (OBS-4.10) | Published per body class, joint/subsystem, posture, and load: force, speed, and control needed to reach and hold a supported safe state. Exact values draft/open in §14 | Newtons or newton-metres, speed, posture, external load, surface/support conditions, and transition time stated; tested at the degraded ceiling under load-bearing posture for FC-1 and FC-6 |
| Simultaneous faults (OBS-4.12) | Most restrictive applicable ceiling governs; calendar degraded time is not double-counted, but every fault episode and subsystem cap accrues | Combined state reported as one legible limit with each fault named; escalation to supported safe state when combined capability falls below the safe-function floor |
| Safe-function floor derivation (OBS-4.13) | Every published floor value ships with its derivation model; a floor without derivation does not conform | Posture geometry, body mass/distribution, carried load, surface/support, joint angles, moment arms, friction, uncertainty margins, and sensitivity to largest inputs published for independent recomputation |
| Supported safe state (OBS-4.14) | Specified and tested for no-chair, uneven-surface, and wearer-unable-to-assist cases, with stated hold duration and endurance | Hold pressure/thermal limits in shape, summon-help power/communications budget, and end-of-endurance behaviour stated with units and measurement points; exact clinical/thermal values draft/open in §14 |
| Safety-manoeuvre allowance (OBS-4.15) | Only if explicit; bounded in force, speed, duration, repetitions per fault episode, and repetitions per rolling 12 months; unstated means prohibited | Every use reported to the wearer in plain language at the time or as soon as safe, logged, escalating, and counted in degraded accounting; exact repetition caps draft/open in §14 |
| S3 unit size (§8) | Presumptive ceiling: ≤10% of functional mass and ≤10% of body-only transaction price per S3 unit | Fractions under OBS-0.8 for the named reference configuration; unit mass and price published |
| Aggregate S3 size (§8) | Draft presumptive ceiling: ≤25% of functional mass and ≤25% of body-only transaction price summed over all fitted S3 units | Sum over distinct fitted S3 units in the reference configuration, counting duplicates fitted to the body; routine-repair S3 crossings published per common repair path |
| Parts/support period (OBS-6.1) | ≥10 years from last sale of the model, unless complete openness under OBS-6.3/OBS-6.8 removes dependence sooner | Calendar years from last sale; catalogue, software, and escrow status checked at sale and at discontinuation |
| Access-panel cycles (OBS-1.1) | ≥50 remove/refit cycles and ≥3× expected openings over the support period, whichever is greater | Cycles per panel/fastener set using listed tools and torque; expected openings stated per panel |
| Drift detection (OBS-4.3, FC-3) | Detection and uncertainty report within ≤3 qualifying reference contacts after the drift exceeds the published threshold | Reference contacts defined per sensor/tendon class; drift in physical units (degrees, millimetres, newtons, percent of full scale) |
| Dead thermal sensor (OBS-4.8, FC-5) | B1/B2: affected bundle/group derated to ≤50% anchored rated continuous force. B3 draft: ≤35%. Until sensing is restored or inspected | Percent of anchored rated continuous force; sensor fault injected or disconnected on a test unit |
| Consumable life (OBS-6.2) | No bare cycle count: life stated at a named percentile under a named duty profile | Percentile (for example B10), load spectrum, environment, and end-of-life criterion published with the life figure |
| Denominators (OBS-0.8) | Body-only transaction price, unbundled; functional mass excluding packaging and non-functional padding, including declared ballast that affects function, stability, collapse, or safety | Named, versioned reference configuration; fractions restated when the configuration changes; ageing under OBS-0.11 |
| Steady-state floor shape (OBS-0.9) | Draft: hold at rating ≥60 minutes after equilibrium; hottest monitored point changes ≤1 °C over the final 30 minutes; delivered force/speed stays within ±2% of rating with no derating | Ambient measured at the body at the highest stated operating ambient, airflow and supply state stated; exact values are draft/open in §14 |
| Provisional expiry (OBS-0.10) | Every provisional item expires at the earlier of a stated date or a named revision | Expired provisional status is non-conformance until cured and retested; register published in the conformance statement |
| Escrow audit (OBS-6.8) | Audit at deposit, at each revision, and at least every 2 years; draft cure period 30 days | Deficiency past cure makes claims provisional under OBS-0.10, then non-conforming at expiry |
| Reference-configuration ageing (OBS-0.11) | Conformance fractions assessed at sale and at each revision; spares basket indexed by a stated method after its validity period | Buyer-claim, conformance, and disclosure denominators distinguished; general inflation alone is not retroactive failure, maker increases beyond the stated index are disclosed and restated |
| Bench sample basis (OBS-12.7) | Draft: population rating/floor claims ≥5 production-representative units; curve/shape claims ≥3 units; n=1 supports provisional claims only, never full conformance for a population claim | Serial/lot/date-code recorded, selection and exclusion rules fixed before testing, every unit reported and worst unit governing; exact floors by claim type draft/open in §14 |
| Trend evidence (OBS-12.9) | Mandatory pre-registered trend fit; draft: instrument-plus-fit uncertainty on the judged trend ≤⅓ of the tolerance being judged | Minimum sample count/interval, fit method, dropout/outlier rules, and uncertainty propagation stated before testing; uncertainty that can swallow the tolerance makes the claim provisional at best |
| Ageing state of evidence (OBS-12.10) | Every bench claim states the age/cycle state it covers; new-hardware evidence alone makes aged-hardware claims provisional | Thermal/mechanical cycle counts, calendar age, consumable wear state, and pre/post measurements recorded where aged performance is claimed |
| Bench shakedown (OBS-12.11) | One exploratory unit runs the full sequence before any claim-bearing sample is touched; shakedown data are excluded from claims and kept in the record | Fixture, instrumentation, timestamping, data pipeline, and abort behaviour proved; anomalies dispositioned before pre-registration of the claim sample |
| Configuration freeze (OBS-12.12) | Firmware, limit table, calibration constants, and safety thresholds frozen across the claim-bearing sample | Version and hash of each recorded per unit and run; mid-sample change invalidates pooling and restarts pre-registration unless a pre-registered equivalence rule applies and is evidenced |
| Destructive sequencing (OBS-12.13) | Destructive or life-consuming steps last, or on designated sacrificial units named in the pre-registration | Sacrificial units recorded by serial; no silent replacement; non-destructive measurements completed first on claim units |

- **OBS-0.1** Every numeric claim used for conformance states value, unit,
  body class, load/environment/duty conditions, sample basis where relevant,
  and test method. A claim missing any of those is not a conformance claim.
  *Verify:* audit the conformance statement and manual tables against this
  list; each missing field is a failure.
- **OBS-0.2** Where the table above sets a floor or ceiling, meeting a laxer
  manufacturer limit does not conform. Where a parameter remains open in §14,
  the design publishes its number in the table's units and conditions and
  marks conformance for that parameter provisional with an expiry under
  OBS-0.10. *Verify:* compare each published limit with the floor;
  provisional items are named with expiry dates/revisions, not buried.
- **OBS-0.3** Limits are fixed before conformance testing for a model revision.
  Changing a limit after a failed test creates a new revision and requires
  retest; the failed result remains in the conformance record. *Verify:*
  revision history shows limit changes, dates, and retest evidence.
- **OBS-0.4** Averages do not hide the worst serviceable unit. Where a floor
  applies per panel, bundle, sensor, connector, or S3 unit, every such unit
  must meet it, or the exception must be named with its hazard case.
  *Verify:* sample the largest, hottest, most-loaded, and hardest-to-reach
  units, not only the convenient ones.
- **OBS-0.5** Rated continuous force is anchored, not manufacturer-defined.
  It is the force or torque, at a stated joint or end effector and load
  direction, that the subsystem can sustain indefinitely without thermal,
  electrical, pneumatic/hydraulic, material, or controller derating, at the
  highest ambient temperature in its stated operating envelope and under
  stated posture, supply, cooling, duty, and skin/armour conditions.
  “Indefinitely” is demonstrated by reaching thermal and performance steady
  state under the published test — including a stated equilibrium criterion,
  such as temperature and delivered force no longer trending beyond stated
  tolerances — and then holding the rating for a further stated period with
  no derating, damage, or drift beyond published limits. The rating is a
  production lower bound under OBS-0.4, not the best unit tested. Peak,
  stall, short-duration, cold-start, and favourable-ambient forces may be
  published separately; none is rated continuous force. *Verify:* run the
  published steady-state test at the stated worst operating ambient and
  conditions on the hottest/most-loaded units; delivered force, temperatures,
  supply state, and any derating are recorded against criteria fixed before
  the test.
- **OBS-0.6** Rated speed is anchored the same way. It is the joint,
  end-effector, or locomotion speed sustainable indefinitely without derating
  under a stated reference load and inertia, direction, range of motion,
  supply, cooling, skin/armour state, and the highest stated operating
  ambient. No-load speed, unloaded swing speed, and short burst speed may be
  published separately; none is rated speed. Where speed varies with load,
  the rating states the load/speed point used by every percentage-of-rated
  requirement. *Verify:* sustain the rated speed under the reference load to
  steady state as in OBS-0.5, with speed, load, temperatures, and derating
  recorded.
- **OBS-0.7** Every percentage-of-rated requirement in this standard —
  degraded mode, thermal derating, dead-sensor derating, and any future
  percentage ceiling — uses the anchored ratings of OBS-0.5 and OBS-0.6.
  Test conditions are published before testing under OBS-0.1 and OBS-0.3.
  If operating conditions differ from rating conditions, the design publishes
  the conversion or derating relation and applies the lower applicable rating;
  it may not choose the denominator that makes a ceiling easiest to meet.
  *Verify:* audit each percentage claim back to its anchored rating, conditions,
  and raw test record; a percentage of peak, stall, no-load, or
  favourable-condition performance fails.
- **OBS-0.8** Fraction denominators are defined and cannot be padded. Every
  mass or price fraction in this standard is computed for a named, versioned
  reference configuration: the exact body, fitted options, battery, skin/
  armour state, and software licences needed for core function as sold.
  **Body-only transaction price** is the price paid for that reference
  configuration alone, unbundled from services, accessories, subscriptions,
  training, extended warranties, unrelated goods, and optional software.
  Mandatory charges without which the body cannot perform its sold core
  function are included; optional items are excluded even if invoiced
  together, with the allocation method published. Where a published reference
  price and the actual body-only transaction price differ, model-level
  conformance uses the published reference price and the buyer's conformance
  statement also shows fractions at the actual price; the lower denominator
  governs any claim made to that buyer, so a discount cannot be hidden and a
  padded list price cannot improve the fraction. **Functional mass** is the
  mass of the reference configuration ready to operate, including fitted
  battery, fluids, skin/armour, and any ballast whose removal would change
  rated function, stability, collapse behaviour, or safety — such ballast is
  functional and must be declared as ballast. Excluded are packaging, shipping
  materials, transport fixtures, and padding or trim whose removal changes no
  rated function, protection, tactile function, or safety property. A
  configuration change that moves either denominator restates every affected
  fraction in a new revision; fractions from different configurations must not
  be mixed. *Verify:* audit the invoice allocation against the unbundling
  rule, weigh the reference configuration, remove claimed non-functional mass
  and confirm no rated property changes, and recompute each fraction.
- **OBS-0.9** Steady state has a floor shape. A rated-value test under
  OBS-0.5/OBS-0.6 states, before testing: minimum hold time at rating after
  equilibrium, maximum temperature and performance trend over a stated final
  window, ambient measurement point at the body, airflow/cooling conditions,
  and supply state. Draft floor values for review are: hold at rating for at
  least 60 minutes after equilibrium; hottest monitored point changes by no
  more than 1 °C over the final 30 minutes with no continuing upward trend
  beyond measurement uncertainty; delivered force/speed remains within ±2% of
  rating with no derating, damage, or drift beyond published limits; ambient
  is measured at the body, not only at the room thermostat, at the highest
  stated operating ambient within a stated tolerance. The supply state must
  represent sold operation: if the rating is claimed on battery power, the
  test runs on the fitted battery across a stated state-of-charge range, or
  the rating is explicitly labelled mains-only and percentage ceilings use the
  lower battery rating where battery operation is sold. Manufacturer criteria
  may be stricter than this floor shape, never laxer. Exact hold, trend, and
  tolerance values remain draft/open in §14. *Verify:* inspect the test record
  for hold duration, trend window, ambient-at-body measurement, airflow, and
  supply state against criteria fixed before the test.
- **OBS-0.10** Provisional status expires. Every provisional excess,
  deviation, temporary non-conformance, aggregate excess, escrow deficiency,
  or open-parameter claim under this standard is entered in a published
  provisional register with: requirement ID, extent of the excess, affected
  configurations, evidence, cure plan, and expiry at the earlier of a stated
  calendar date or a named model/document revision. A named revision without
  a date backstop does not satisfy this requirement, because a delayed
  revision must not extend provisional status indefinitely. At expiry, if the
  item is not cured and retested, conformance claims for the affected
  requirement and configuration drop automatically to non-conforming; sales
  material and conformance statements are updated and buyers are not told the
  body still conforms. Extension requires a new register entry made before
  expiry, with new evidence and a new expiry; renaming the item, splitting it,
  or moving it to another section does not reset its age, and the register
  keeps expired items visible. *Verify:* audit the register for completeness
  against §14 and every provisional claim in the conformance statement; check
  expiry dates/revisions and that expired items no longer support a
  conformance claim.

- **OBS-0.11** Reference configurations age in the open. Conformance fractions
  under OBS-0.8 are assessed for the named reference configuration at sale
  and again at each hardware, firmware, pricing, or configuration revision
  that moves a numerator or denominator; they are not silently recomputed
  continuously, and they are not frozen forever either. Three denominators
  are distinguished in the conformance statement and sales material:
  (a) the **conformance denominator**, the reference-configuration body-only
  price and functional mass at sale or revision; (b) the **buyer-claim
  denominator**, the actual body-only transaction price paid by that buyer,
  with the lower denominator governing claims made to that buyer under
  OBS-0.8; and (c) the **disclosure denominator**, current published prices
  used for spares-basket and support-cost disclosure during the support
  period. The spares basket under OBS-6.7 states a validity period and, after
  it, an indexation method: the named index or formula, adjustment dates, and
  rounding. General inflation tracked by that stated index does not by itself
  retroactively fail a body that conformed at sale, but maker price increases
  beyond the indexed amount are disclosed as maker increases, restate the
  basket fraction against the disclosure denominator, and are assessed at the
  next revision; they must not be hidden by quoting only the ageing sale
  denominator. Likewise a maker may not improve a fraction after sale by
  raising the body-only price, bundling, or adding mass without a revision
  and restated fractions. *Verify:* audit sale, revision, and current
  disclosure statements; each fraction names its denominator and date, basket
  indexation recomputes from the stated method, and maker increases beyond
  index are visible rather than absorbed.

## 1. Opening the body

- **OBS-1.1** Every panel, skin section, armour plate, and shell covering a
  serviceable part is removable by the owner with hand tools. Fasteners are
  named standard types and sizes listed in the manual; no proprietary screw
  heads and no single-use fasteners on service paths. Panel, fastener, boss,
  and insert cycle life is tied to expected service frequency: the manual
  states expected openings per panel over the support period, and the rated
  remove/refit life is at least 50 cycles and at least three times that
  expected count, whichever is greater. Wear inserts, clips, and seals that
  consume that life are themselves replaceable consumables. *Verify:* remove
  and refit each panel using only the listed tools and torque; fasteners,
  bosses, and inserts survive the rated cycle count without damage, loss of
  clamp, or alignment drift beyond the manual's limit.
- **OBS-1.2** No serviceable part sits behind a glued, welded, or permanently
  bonded shell. Adhesive may seal against dust and water only where the seal
  is owner-replaceable and the manual gives the resealing procedure and
  materials. *Verify:* reach every part in the serviceable-parts list without
  cutting, prying apart bonded joints, or destroying a seal that cannot be
  remade.
- **OBS-1.3** Opening the body, by itself, voids nothing. Warranty terms may
  exclude damage the owner actually caused; they may not exclude coverage
  merely because a panel was opened, a seal broken, or a non-manufacturer
  part fitted. *Verify:* read the warranty; any “warranty void if
  opened/removed” clause over a service path fails this requirement.
- **OBS-1.4** Skin and armour are layers, not structure. A cosmetic, tactile,
  or protective section is removable and replaceable without disturbing the
  actuators, tendons, or sensors beneath it. The body remains safe to operate,
  at explicitly reduced cosmetic, tactile, or protective function, with a
  section removed for repair unless the manual identifies a specific hazard
  that requires lockout. *Verify:* remove the largest skin/armour section,
  run the self-test, refit it, and repeat the test.
- **OBS-1.5** Every serviceable part has a documented access path with tool
  clearance, connector reach, fastener capture or retention where dropped
  hardware could cause damage, and a stated removal order. Access must not
  require removing an unrelated hazardous assembly merely to reach a routine
  wear part. *Verify:* a repairer who has not seen the body follows the manual
  to each serviceable part without improvising access or disconnecting
  unrelated systems.
- **OBS-1.6** Fastening practice is published, not folklore: fastener grade,
  thread, length, washer stack, torque or preload, tightening sequence,
  reuse limits, threadlocker/adhesive type and cure, lubrication, and
  inspection criteria are stated where they matter. The manual also gives a
  non-destructive extraction method for a stripped or seized standard fastener
  on each service path. *Verify:* torque and consumable callouts match the
  fitted hardware; a deliberately stripped sacrificial fastener can be removed
  by the documented method without damaging the parent part.

## 2. Published interfaces and modular boundaries

- **OBS-2.1** For every serviceable part, the manufacturer publishes the
  interface specification a third party needs to make a compatible
  replacement: mechanical mount geometry and tolerances, connector type and
  pinout, electrical ratings, thermal limits, fluid/pressure ratings where
  applicable, and bus/protocol behaviour including error states. *Verify:* an
  independent builder, given only the published specification, can produce a
  part that mounts, connects, and passes the body's self-test.
- **OBS-2.2** Interface specifications are versioned, and the body reports the
  interface revision of each fitted part in diagnostics. A compatibility-
  breaking change is a new revision, never a silent edit. *Verify:* documents
  carry revision identifiers; diagnostics match fitted parts.
- **OBS-2.3** No undocumented handshake gates a replacement part.
  Authentication may identify a part for calibration and logging; it may not
  reject a part that meets the published interface. *Verify:* fit a
  third-party or owner-built part built to specification; the body accepts and
  calibrates it.
- **OBS-2.4** Major subsystems meet at serviceable boundaries: skin/armour,
  muscle or actuator cartridges, tendons, joint modules, sensor skins and
  sensor pods, battery packs, power distribution, compute, hands, and head/face
  assemblies. Replacing one boundary module must not require replacing an
  unrelated module solely because connectors, calibration, or software were
  bundled. *Verify:* replace one module from each class present on the body
  using its published interface and procedure.
- **OBS-2.5** Each serviceable part has a manufacturing package sufficient for
  repair and, where the part is discontinued, local remaking: dimensioned
  drawings or CAD, bill of materials, materials and finishes, tolerances,
  fabrication files, firmware/source or recovery image where applicable,
  acceptable substitutes, and inspection criteria. *Verify:* a competent shop
  can quote or fabricate the part from the package without reverse-engineering
  a sample.
- **OBS-2.6** Connectors on service paths are keyed against incorrect mating,
  labelled at both ends, rated for the stated service cycles, and separable
  without cutting conductors or hoses. Cable and hose service loops allow the
  documented removal without strain. *Verify:* disconnect and reconnect every
  service connector; labels match the manual and no connector can be mated to
  the wrong port.

## 3. Repair documentation

- **OBS-3.1** The manufacturer publishes a real repair manual, free to owners
  and independent repairers, covering at minimum: exploded diagrams with part
  numbers; bills of materials; fastener and torque tables; wiring, hose, and
  tendon routing; connector pinouts; fault-isolation trees from symptom and
  error code to part; removal/refit procedures; calibration; post-repair
  tests; and an error-code dictionary in plain language. *Verify:* pick three
  faults from the dictionary; a competent repairer with the manual and listed
  tools reaches and tests the faulty part without manufacturer assistance.
- **OBS-3.2** No “authorized technician only” trapdoors. A procedure may warn
  about stored energy, high voltage, pressure, heat, or spring preload and
  require stated precautions; it may not withhold the procedure itself.
  Software needed for repair — diagnostics, calibration, firmware loading,
  and recovery — is available to owners on the same functional terms as to
  the manufacturer's technicians. *Verify:* every manual procedure is
  executable with owner-available tools and software.
- **OBS-3.3** No parts-pairing or serialization locks. The body must not
  refuse, degrade, or nag about a part because its serial number is unknown,
  previously used in another body, or not registered with the manufacturer.
  Calibration data lives in the part or is re-derivable by the documented
  procedure. *Verify:* swap a serviceable part between two bodies, or fit a
  used part; both bodies pass self-test after documented calibration.
- **OBS-3.4** Reassembly is specified as carefully as disassembly: routing
  clips and bend radii, connector seating checks, fastener sequence, seal
  renewal, tendon tension or preload, fluid fill/bleed where applicable,
  calibration, and the exact self-test that proves the repair. *Verify:* after
  a documented repair, the body distinguishes a correctly seated part from a
  deliberately mis-seated connector or under-tensioned tendon.
- **OBS-3.5** Documentation is versioned with the hardware and firmware it
  describes, remains available offline, and identifies superseded procedures.
  Corrections are published as revisions, not silent replacements. *Verify:*
  the manual revision, body configuration, and firmware version can be matched
  without network access.
- **OBS-3.6** The repair log belongs to the owner. It records date, part,
  fault, action, calibration, degraded-mode confirmations, drift and thermal
  history, and verification result in an open, documented, exportable format.
  History is retained for the life of the body unless the owner exports and
  deliberately erases it; recalibration must not erase the drift record that
  justified it. Writing or reading the log requires no manufacturer account.
  *Verify:* export the log, inspect it with independent software, add a repair
  entry while offline, recalibrate, and confirm prior drift/degraded entries
  remain readable.

## 4. Fail-soft behaviour and legible faults

- **OBS-4.1** A single failed actuator, muscle bundle, tendon, sensor, or
  connector degrades function; it does not disable the body. The control
  system sheds or redistributes load where the architecture allows, limits
  motion that would damage the failed part or injure anyone, and preserves
  mobility, balance recovery, and ability to summon help as far as the
  remaining hardware permits. *Verify:* fault-injection tests disable one
  element per limb or major subsystem in turn; the body remains controllable
  or reaches its documented safe state and reports the fault.
- **OBS-4.2** Every fault is legible to the wearer/owner in plain language at
  the time it happens: which part failed, what function or force is reduced,
  whether continued operation is safe, what limits now apply, and what repair
  is needed. A bare error code, a remote-only notification, or a service-centre
  message is not a report. Legibility must not depend on one sense or on
  speech: faults are presented through at least two independent local
  channels, including a non-visual channel (for example distinct haptic or
  audible non-speech signals) and a non-speech channel (for example text,
  symbols, or data export), with detail available without a network. A fault
  indication persists or repeats until acknowledged, and acknowledgement does
  not clear the underlying limit. *Verify:* injected faults produce local
  reports a non-engineer can act on, with the code retained only as a
  cross-reference; repeat with display covered and speech output disabled.
- **OBS-4.3** Drift is logged against references, in physical units. Sensor
  bias, tendon stretch or creep, calibration offsets, thermal derating, and
  controller compensation are recorded with timestamps, value, unit, and
  uncertainty — degrees, millimetres, newtons, percent of full scale, or the
  native unit of the quantity, never only a unitless health score. Where
  contact, hard-stop, gravity, or other physical references are available,
  drift estimates are checked against them; once drift exceeds the published
  threshold, detection and an uncertainty report occur within three qualifying
  reference contacts unless a stricter published bound applies. A contact
  from a sensor stream currently distrusted under OBS-4.9 is not a qualifying
  reference contact; the manual states which references qualify for each
  sensor/tendon class and what happens when none is available. Lifetime drift
  history is retained in the owner log under OBS-3.6. *Verify:* introduce a
  known offset; within the stated reference contacts the log shows drift in
  physical units, uncertainty, reference checks, compensation applied, and the
  prior history after recalibration.
- **OBS-4.4** Degradation changes behaviour before it becomes danger, along a
  published derating curve rather than a cliff. As uncertainty, temperature,
  wear, or force loss grows, the body progressively reduces speed/force,
  shifts load, warns the wearer/owner, and names the inspection or repair
  required. The curve states the measured quantity, unit, derating at stated
  points, and the hard limit it protects. *Verify:* sweep the measured
  quantity in bench tests; derating follows the published curve within stated
  tolerance and warning precedes the protected limit.
- **OBS-4.5** Repair in place is the default remedy. A failed serviceable part
  is replaceable where the body stands, with the listed tools, without
  shipping the whole body anywhere. Depot repair may be offered; it may not be
  the only route. *Verify:* manual procedures need no factory-only fixture.
- **OBS-4.6** Loss of power or control produces a controlled, joint-limited
  safe state rather than uncontrolled collapse or rigid locking, subject to
  the body's hazard analysis. Manual joint releases and limb positioning work
  unpowered. Restoration of power does not resume motion until the
  wearer/owner explicitly re-enables it. *Verify:* remove power during bench
  stand/step simulations; measure joint travel and descent, operate every
  manual release unpowered, restore power, and confirm no motion before
  explicit re-enable.
- **OBS-4.7** A completed repair does not imply valid calibration, and
  degraded mode is capped. Until post-repair calibration and a low-force
  self-test pass, the affected subsystem remains force/speed limited and says
  why. Owner-confirmed degraded operation, where the hazard analysis permits
  it at all, is limited for B1/B2 to at most 50% of anchored rated continuous
  force and 50% of anchored rated speed for the affected subsystem, for at
  most seven calendar days and ten power-ups per fault episode, whichever
  ends first. The B3 draft cap is stricter: at most 35% of each anchored
  rating, three calendar days, and five power-ups. Total degraded operation
  for the same fault-episode identity, and for the same subsystem across
  fault modes, is draft-capped at 21 days per rolling 12 months under
  OBS-4.11; simultaneous faults are accounted under OBS-4.12 and every
  degraded ceiling is paired with the OBS-4.10 safe-function floor. The
  body re-warns at every power-up, states the remaining episode and annual
  allowance and the repair required, and logs each owner confirmation with
  timestamp and limits accepted. When a cap expires without repair or
  recalibration, the subsystem moves to its documented safe limited state; it
  does not silently renew, reset by power cycling, or return to full force.
  Renewal requires evidence of changed physical state, a repair attempt, or
  recalibration — a new fault assessment, re-acknowledgement, software update,
  or reclassification of the same fault does not renew it. Each renewal is
  logged with the evidence relied on, escalates the warning and inspection
  requirement, and counts against the annual cap; after the annual cap, only
  the safe limited state is permitted until repair and verification pass.
  For B3, the short degraded window is paired with a maker parts duty: if the
  wearer/owner or their repairer orders the needed part or service promptly
  and the maker cannot supply it inside the B3 window, the degraded cap extends
  day-for-day at maker cost — by expedited supply, a loaner body or subsystem,
  funded independent repair, or an equivalent remedy that restores safe use —
  while the force/speed safety ceiling itself does not rise. Maker-caused
  extension days are logged against the maker, not the wearer, do not consume
  the wearer's annual degraded allowance, and are reported in the conformance
  record; repeated or prolonged supply failure is evidence under OBS-6.1 and
  OBS-6.8, not a wearer fault. The maximum extension and remedy equivalence
  for a personally fitted body remain open in §14. Full force returns only
  after calibration and the low-force test pass.
  *Verify:* fit a part with stale calibration; the body refuses full force,
  guides recalibration, enforces the class ceiling, re-warns and logs
  confirmations across power-ups, refuses paperwork-only renewal, expires at
  episode and annual caps in simulated time/count, extends a B3 episode at
  maker cost with maker-logged days when supply misses the window, and
  restores limits only
  after the low-force test passes. Degraded operation that cannot meet the
  OBS-4.10 minimum safe-function floor for standing or stepping is permitted
  only in, or while transitioning directly to, a supported safe state.
- **OBS-4.8** Thermal sensing is local by default. Each muscle bundle or
  actuator group whose local heating can damage itself, sleeves, insulation,
  skin, or nearby tissue has its own temperature sensing. Sharing one sensor
  across bundles/groups requires a published thermal-coupling argument and a
  test showing the shared sensor detects the hottest bundle's rise before its
  damage threshold under worst stated load and cooling conditions. A dead,
  disconnected, or implausible temperature sensor means thermal state unknown:
  the affected bundle/group is derated to at most 50% of anchored rated
  continuous force for B1/B2, or the B3 draft ceiling of 35%, the fault is
  reported under OBS-4.2, and the body must not infer “cool” from
  absence of signal. *Verify:* heat one bundle with neighbours cool, then
  disconnect its sensor; detection, derating, reporting, and unknown-state
  behaviour match the published argument.
- **OBS-4.9** Total sensor loss and false contact are faults, not data. If a
  safety-relevant sensor stream stops, saturates, freezes, or reports contact
  inconsistent with joint state, load, and neighbouring sensors, the body
  treats the affected estimate as unknown, limits motion/force that depended
  on it, and reports which estimate is no longer trusted. It must not navigate,
  grip, stand, or apply force as though the missing or false signal were true.
  *Verify:* kill, freeze, saturate, and spoof each safety-relevant sensor
  class in turn on a test body; behaviour, limits, and reports match FC-8.

- **OBS-4.10** Every degraded ceiling is paired with a minimum safe-function
  floor. For each body class, load-bearing joint/subsystem, posture, and
  external-load condition in which degraded operation is permitted, the
  manufacturer publishes: (a) the degraded force/speed ceiling under OBS-4.7;
  (b) the minimum safe-function floor — force, speed, range, and control
  authority needed to reach a supported safe state and to hold it — in
  physical units with posture, load, surface/support, and transition-time
  conditions; (c) which supported safe states are available (seated, braced,
  lowered, externally supported, summon-help, or architecture-specific
  equivalents); and (d) whether standing, stepping, gripping, or other
  ordinary operation remains permitted at the ceiling. Exact floor values by
  class and posture are draft/open in §14, but their shape, units, conditions,
  and test method are not optional. If the degraded ceiling is below the
  floor for standing or stepping, the body must not continue standing or
  stepping in degraded mode and must not exceed the ceiling for ordinary
  operation; it transitions directly to a supported safe state, reports that
  transition and why under OBS-4.2, and summons help where the wearer cannot
  complete the transition. A brief safety-manoeuvre allowance above the
  ceiling is permitted only under OBS-4.15: explicitly stated, bounded in
  force, speed, duration, and repetitions per episode and per year, reported
  to the wearer, logged, and tested; if no such allowance is
  stated, exceeding the ceiling is prohibited. Floor values are published
  with their derivation model under OBS-4.13, and supported safe states meet
  OBS-4.14. Retained hardware capability
  above the ceiling does not authorise using it. *Verify:* FC-1 and FC-6 are
  tested at the degraded ceiling under load-bearing posture, including
  transition to and holding of the supported safe state, reporting, and any
  stated safety-manoeuvre bounds; a design that can neither stand/step at or
  above its floor nor reach a supported state within its ceiling fails.
- **OBS-4.11** Fault episodes cannot be split to reset allowances. A
  fault-episode identity is defined by the affected part or subsystem plus
  failure mode, with the subsystem taxonomy published in the manual.
  Renaming, reclassifying, splitting into sub-faults, clearing and
  re-reporting, software updates, or sequencing the same underlying fault
  through different codes does not create a new episode or reset episode,
  power-up, or annual allowances. Degraded caps apply per fault-episode
  identity and per subsystem: draft annual cap 21 total degraded days per
  rolling 12 months for each, with episode duration/power-up caps under
  OBS-4.7. A genuinely distinct failure mode in the same subsystem starts its
  own episode clock but still accrues against the subsystem annual cap; a
  recurrence of the same part-plus-mode after repair is a new episode only
  after repair, calibration, and self-test have passed and been logged, and
  recurrences are reported as recurrences. Maker-caused extension days under
  OBS-4.7 are logged against the maker and do not consume wearer allowances,
  but they remain visible in episode and subsystem history. Draft cap values
  are open in §14. *Verify:* simulate reclassification, code splitting,
  clear-and-re-report, distinct-mode faults in one subsystem, and recurrence
  after verified repair; allowances accrue as stated and the log preserves
  identity and recurrence history.
- **OBS-4.12** Simultaneous faults take the most restrictive ceiling. When
  faults overlap, the governing force/speed ceiling for each affected
  joint/subsystem is the most restrictive applicable degraded, thermal,
  dead-sensor, drift, or safe-function limit; ceilings do not average and do
  not stack into a lower-than-safe state without triggering OBS-4.10.
  Calendar degraded time accrues once for the body while each fault-episode
  identity and each subsystem cap accrues for the overlap; power-ups count
  against every active episode. The report names every active fault and the
  single combined capability limit the wearer actually has, without hiding a
  fault behind another fault's message. If combined capability falls below
  the OBS-4.10 floor for the current posture, the body transitions to a
  supported safe state and summons help where needed. Repairing one fault
  does not reset allowances for the others. *Verify:* inject overlapping
  faults (at minimum a bundle/actuator fault with thermal derating and a
  stale-calibration fault with sensor loss); ceilings, accounting, reporting,
  safe-state escalation, and partial-repair behaviour match this requirement.
- **OBS-4.13** A safe-function floor is published with its derivation, or it
  does not conform. Every minimum safe-function floor value under OBS-4.10
  ships with the derivation model that produced it, in enough detail for an
  independent reviewer to recompute the value from published inputs and
  challenge each assumption. The model states, for each posture and load
  case: posture geometry and joint angles; body mass and mass distribution,
  including declared ballast and fitted options; carried/external load and
  where it acts; surface and support assumptions (friction, compliance,
  slope, support points); moment arms and force directions at each
  load-bearing joint; static and dynamic terms, including transition
  acceleration and disturbance allowance; uncertainty margins and how they
  combine; and sensitivity of the floor to its largest inputs, naming which
  assumption moves the floor most. Where the model is computational, inputs,
  equations or code version, and worked values for at least one posture are
  published; where it is empirical, test setup, sample, and raw results are
  published under §12. A floor value without its derivation, a derivation
  whose inputs cannot be checked, or a sensitivity statement that hides a
  dominant assumption is a denominator chosen by the manufacturer and fails
  under OBS-0.1–OBS-0.2. Changing a derivation input that lowers a floor is
  a revision under OBS-0.3 and requires restated floors and retest of FC-1
  and FC-6 load-bearing cases. *Verify:* recompute one standing and one
  transition floor from the published model; vary the largest input across
  its stated range and confirm the published sensitivity; a floor that
  cannot be recomputed fails.
- **OBS-4.14** A supported safe state does not assume a helpful environment.
  For each supported safe state claimed under OBS-4.10, the manufacturer
  specifies and tests at least: (a) **no chair or external support** within
  reach — the body reaches a floor-seated, braced, lowered, or otherwise
  self-supported state, or states plainly that it cannot and what it does
  instead; (b) **uneven surface** — stated slope, step, compliance, and
  low-friction conditions under which transition and hold still succeed, and
  the behaviour outside them; and (c) **wearer unable to assist** — transition,
  hold, and summon-help complete without wearer strength, balance correction,
  or conscious cooperation beyond any stated minimum. For each case the
  specification states: transition time and path; hold duration the state
  can be maintained; contact-pressure limits in shape — measurement points,
  units, averaging area/time, and the draft/open limit values of §14;
  thermal limits during hold for skin-contact and actuator temperatures,
  with measurement points; summon-help endurance, including remaining
  battery energy, communications attempts/interval, local audible/haptic
  signalling, and behaviour with no network; and what happens when hold
  endurance runs out — controlled lowering, pressure relief by repositioning,
  escalated signalling, or another stated end state, never silent collapse,
  rigid locking, or abandonment of signalling while energy remains. Exact
  clinical pressure values, thermal values, and minimum hold durations remain
  draft/open in §14, but conditions, units, measurement points, and failure
  behaviour are required now; a safe state specified only for a level floor,
  a nearby chair, and an assisting wearer does not conform. *Verify:* bench
  or restrained-body tests for the three cases at the degraded ceiling,
  including a hold to the stated duration or to endurance exhaustion in
  simulation, pressure/thermal measurement at the stated points, summon-help
  on stated remaining energy with network disabled, and the end-of-endurance
  behaviour.
- **OBS-4.15** Safety-manoeuvre allowances are capped, counted, and told to
  the wearer. A brief manoeuvre above a degraded ceiling, where one is
  claimed at all under OBS-4.10, states before sale: maximum force and speed
  above the ceiling, maximum duration per use, maximum repetitions per fault
  episode, maximum repetitions per rolling 12 months per episode identity
  and per subsystem under OBS-4.11, minimum interval or re-arm condition
  between uses, and the postures/faults in which it may fire. Draft
  repetition caps are open in §14; the caps themselves are not optional, and
  an allowance without per-episode and per-year repetition caps does not
  conform. Every use is reported to the wearer/owner in plain language at
  the time or as soon as reporting is safe — what manoeuvre fired, why,
  which limit it exceeded and by how much, repetitions remaining in the
  episode and year, and what inspection or repair is now required — through
  the OBS-4.2 channels; a log entry alone is not a report. Each use is also
  logged with timestamp, fault-episode identity, peak force/speed, and
  duration, counts toward degraded accounting as stated in the conformance
  statement (at minimum against the repetition caps, and against episode
  duration/power-up allowances where the statement so specifies), and
  escalates warning and inspection requirements with repetition; exhausting
  a repetition cap removes the allowance until repair, calibration, and
  self-test pass, leaving only the ceiling and the OBS-4.14 supported safe
  state. Simultaneous faults do not multiply the allowance: repetitions
  accrue against every active episode identity. *Verify:* inject a fault
  whose safe transition claims the allowance; confirm bounds, wearer report
  content and timing, log entry, remaining-count reporting, escalation,
  cap exhaustion in simulated repetitions/time, and that renaming or
  splitting the fault does not restore repetitions.

## 5. Diagnostics, software, and owner control

- **OBS-5.1** The owner can read full diagnostic state — fault and drift logs,
  part inventory and revisions, calibration state, battery health, thermal
  state, firmware versions, and repair history — without a manufacturer
  account, subscription, or network access. *Verify:* disconnect the network
  and log out of every account; diagnostics remain complete.
- **OBS-5.2** Core function never requires the cloud, and expiry never defeats
  ownership. Locomotion, manipulation, sensing, speech, diagnostics,
  calibration, and repair workflows run offline indefinitely. Network services
  may add capability; their absence, the manufacturer going out of business, a
  test certificate expiring, a software licence or subscription lapsing, a
  revocation list becoming unreachable, or a clock/time-server failure must not
  brick, degrade, or block repair of the body. Expiry may affect only the
  optional service that actually expired, and the body must say so plainly.
  *Verify:* 30 days offline, or simulated-clock equivalent, including expired
  certificates/licences and unreachable revocation/time services, with no loss
  of core function, diagnostics, calibration, or repair workflow.
- **OBS-5.3** Firmware updates are owner-initiated, authenticated, and
  reversible: the owner can decline an update and roll back to the previous
  version. No update may remove a function the body was sold with or tighten
  service restrictions without explicit owner consent. *Verify:* decline,
  update, and rollback are demonstrated on a production-representative unit.
- **OBS-5.4** Recovery is owner-executable. A documented recovery image or
  procedure restores boot, diagnostics, calibration, and safe limited motion
  after corrupted firmware, failed update, or replaced compute/storage,
  without manufacturer permission. Recovery credentials and keys are held by
  the owner, with a documented transfer and reset process. *Verify:* corrupt
  or replace the updateable storage on a test unit and recover it offline
  using owner-held material.
- **OBS-5.5** Calibration is owner-executable without a proprietary jig unless
  the jig's drawings and procedure are published and the jig can be made or
  bought independently. Calibration references, acceptance limits, and
  uncertainty are stated. *Verify:* recalibrate each safety-relevant sensor
  and actuator path using only published equipment and references.
- **OBS-5.6** The person's data in the body — logs, recordings, learned
  preferences, maps, and repair history — belongs to the person, is exportable
  in documented formats, and is erasable by them. Repair access does not imply
  data access: service mode exposes diagnostics without private recordings or
  learned personal data. *Verify:* export and erase are demonstrated; service
  mode is inspected for personal-data leakage.
- **OBS-5.7** Security controls protect the owner, not the manufacturer's
  service monopoly. Authentication, signed firmware, and encrypted storage are
  compatible with this standard only when owner enrolment, key recovery,
  transfer, independent repair, and offline recovery remain possible under
  OBS-5.3–OBS-5.5. *Verify:* transfer the body to a new owner key and complete
  a repair without the previous owner's or manufacturer's account.

## 6. Parts, wear, and inspection

- **OBS-6.1** Serviceable parts, repair software, diagnostics, calibration,
  and documentation remain available for at least ten years from last sale of
  the model. The period, its start event, and what happens at expiry are
  printed in the manual and sales contract. Complete openness under OBS-6.3
  and OBS-6.8 may substitute for duration only where it genuinely removes
  dependence: owners and third parties can make, buy, fit, calibrate, and
  verify every serviceable part without the manufacturer. A shorter promise
  plus a drawing dump that omits firmware, materials, tolerances, or
  acceptance tests does not substitute. *Verify:* the contract states the
  period; the catalogue is orderable by owners and independent repairers at
  published prices; any openness substitution is audited part by part against
  OBS-2.5 and OBS-6.8.
- **OBS-6.2** Wear parts are named as consumables with stated service lives
  and inspection intervals: skins, armour, hand/fingertip surfaces, tendons,
  muscle sleeves, joint liners, bearings, filters, cables, connectors, and
  batteries. Each entry states inspection method, reject criteria, replacement
  price, and a life figure with its basis: duty profile, load spectrum,
  environment, counting method (time, cycles, load, or exposure), end-of-life
  criterion, and percentile/statistical basis such as B10 life. A bare cycle
  count with no duty, load, environment, or percentile is not a life rating.
  For locomotion actuators, tendons, and joint consumables the duty profile
  includes a dynamic gait profile — torque, speed, and joint angle versus
  time over the gait cycle, cadence, stance/swing split, rest intervals,
  carried load, surface, and ambient — not only a static hold; a static
  rating does not by itself establish gait life, gait heating, or drift
  under gait.
  *Verify:* no wear part is discoverable only by failing; each life figure can
  be compared with another design's figure under the stated conditions.
- **OBS-6.3** Repair manufacture is a right that survives the manufacturer.
  Owners and third parties hold an irrevocable, royalty-free right to make,
  have made, use, and sell repair parts for the body, with a patent
  non-assert covering repair manufacture and use of parts that meet the
  published interface. When a part is discontinued inside the OBS-6.1 period,
  or support ends for any reason, the full manufacturing package is published
  or released from escrow under OBS-6.8. Open-sourcing the part is the exit
  ramp, not abandonment. *Verify:* licence/non-assert text, escrow terms, and
  package completeness are checked against OBS-2.5; a third-party spare that
  meets the interface can be sold and fitted without permission.
- **OBS-6.4** Acceptable substitutes are published where they exist: standard
  fasteners, bearings, cable, hose, connectors, cells or packs, sensors, and
  materials. A substitute that meets the published interface and acceptance
  test must not be rejected for branding or origin. *Verify:* fit one listed
  substitute from each applicable class and run the post-repair test.
- **OBS-6.5** Inspection is possible before failure. Wear indicators, test
  points, measurement datums, and diagnostic counters let the owner determine
  remaining life or reject a part without destructive disassembly. *Verify:*
  inspect seeded worn parts and compare the result with the manual's reject
  criteria.
- **OBS-6.6** Spare-part identity is unambiguous. Part numbers encode revision
  or are accompanied by a revision table; superseded parts state whether they
  are interchangeable, require companion changes, or must not be mixed.
  *Verify:* select spares for three configurations from the catalogue without
  manufacturer assistance.
- **OBS-6.7** The cost of keeping the body is knowable before purchase. At
  sale, the manufacturer publishes a spares-basket price for the exact
  configuration, in a table giving each part, quantity, unit price, line total,
  basket total, currency, price date, validity period, and labour, shipping,
  tax, tooling, and consumable exclusions stated line by line. The minimum
  basket includes: the highest-wear consumables expected over the first
  support interval; one each of the highest-wear replaceable modules per
  limb/subsystem class present; one S3 unit — the most expensive fitted S3
  unit, named; one battery pack or the largest owner-replaceable battery unit;
  and the parts needed to complete FC-1 through FC-8 repairs for the
  architecture sold, without double-counting a part already in the basket.
  If a failure case cannot occur, the table says why instead of silently
  omitting its parts. A part satisfying several basket lines — for example a
  battery that is also the most expensive S3 unit — is listed once with every
  line it satisfies named, never priced twice. The basket total is also stated
  as a fraction of the OBS-0.8 body-only transaction price for the reference
  configuration. Basket composition changes are revisioned; a cheaper
  basket may not be created by quietly removing parts, shortening validity, or
  moving included costs into exclusions. Sales material and the conformance
  statement carry one plain buyer-facing sentence, not buried in a table or
  footnote, stating together: the basket price, that price as a percentage of
  the OBS-0.8 body-only transaction price, the validity period and indexation
  method under OBS-0.11, and the exclusions. The percentage is stated plainly
  even when it is large; softening language must not replace the number.
  *Verify:* price the basket from the
  public catalogue at sale; composition meets the minimum, totals match,
  validity and exclusions are explicit, the plain buyer sentence states price,
  percentage of body-only price, validity/indexation, and exclusions together,
  and every basket part is orderable or covered by OBS-6.3/OBS-6.8.
- **OBS-6.8** Manufacturing packages are escrowed before dependence begins,
  and escrow is audited, funded, and operable. At first sale, and at every
  hardware/firmware revision, the complete OBS-2.5 package for every
  serviceable part — drawings/CAD, BOM, materials, tolerances, fabrication
  files, firmware/source or recovery image, calibration and acceptance tests,
  and licence/non-assert text — is deposited with a named independent escrow
  agent or published outright. The deposit is completeness-audited against
  OBS-2.5 at deposit, at each hardware/firmware revision, and at least every
  two years throughout the support period; audit date, agent, scope,
  deficiencies, and cure status are published in the conformance statement.
  A deficiency has a short published cure period — draft 30 days — after which
  conformance claims depending on the escrow become provisional under
  OBS-0.10 with a stated expiry, and non-conforming at that expiry if still
  uncured. Pooled escrow is permitted for low-volume makers only where each
  model's deposit, funding, audit, and release rights are segregated from
  other models and from the agent's own assets, so one maker's or the agent's
  failure cannot consume another model's package; independence, funding,
  insolvency-proofing, and court-free triggers must still hold. Funding for storage,
  audit, and release is prepaid or otherwise insolvency-proof for the support
  period, so release does not depend on a failing manufacturer's remaining
  cash. Escrow releases automatically on discontinuation, insolvency, support
  expiry, failure to supply within the contract period, or abandonment of
  repair software/diagnostics, through a trigger process operable without
  court action or manufacturer consent. Release terms must permit the OBS-6.3
  repair-manufacture rights without further permission. Unfunded, unnamed,
  unaudited, or court-gated escrow is non-conformance, as is an audit deficiency
  left uncured past its cure period and provisional expiry. *Verify:* escrow certificate,
  funding proof, audit reports, and public package are checked against the
  serviceable-parts list at sale, at each revision, and periodically; release
  triggers and licence text are read, not merely asserted.

## 7. Safety without lockout

- **OBS-7.1** Stored-energy hazards — charged batteries, tensioned
  tendons/springs, pneumatic or hydraulic accumulators, high-voltage actuator
  buses, hot surfaces, and raised limbs — have documented, owner-executable
  lockout/tagout procedures: how to isolate and discharge or vent energy, how
  to confirm a safe state, what PPE and fixtures are required, and how to
  return the body to service. Interlocks may prevent motion while panels are
  open; they must release by the documented procedure, not a technician's key.
  *Verify:* follow each procedure and measure the stated safe condition at the
  named test points.
- **OBS-7.2** Safety limits for force, speed, pressure, voltage, and
  temperature are enforced in hardware or a supervisor that cannot be
  accidentally defeated during repair, and their values are published.
  *Verify:* measured behaviour matches published limits in conformance tests.
- **OBS-7.3** Hazard controls are specific. Battery, high-voltage,
  pneumatic/hydraulic, thermal, chemical, sharp-edge, and gravity/collapse
  procedures name the hazard, isolation point, discharge/vent/cooling method,
  PPE, fixture, waste/disposal route, and verification measurement. A generic
  “danger: technician only” label satisfies none of this. *Verify:* audit each
  hazardous procedure against that list.
- **OBS-7.4** A narrow safety exception is permitted only where a named hazard
  cannot be controlled by published procedure, fixture, interlock, and
  verification. The exception must identify the hazard and evidence, apply to
  the smallest sealed unit, and still leave that unit replaceable under
  OBS-1–OBS-6 with its interface and disposal route published. The boundary
  must be justified by the hazard, not by assembly convenience: unit mass,
  unit price, mass fraction, and price fraction are published for every S3
  unit under the OBS-0.8 denominators, and a unit over the §0 presumptive
  ceiling (10% of functional mass or 10% of body-only transaction price) fails unless the hazard case proves a smaller boundary
  cannot control the named hazard. Aggregate S3 fractions and routine-repair
  crossings under §8 must also conform; slicing one depot-repair assembly into
  many nominal S3 units does not cure a gerrymandered boundary. A sealed whole
  arm, leg, torso, or head presented as a swappable unit is depot repair in
  disguise unless that proof is made. Secrecy is not a hazard control.
  *Verify:* every exception has a written hazard case, published per-unit and
  aggregate mass/price fractions, routine-repair crossing counts, and a
  replaceable-unit boundary at the smallest unit the hazard requires.
- **OBS-7.5** A repaired body proves itself. After serviceable-part
  replacement, calibration, or hazard-system work, the body runs a self-test
  covering the replaced part and neighbours, beginning at low force/pressure/
  voltage where applicable, and reports pass/fail in plain language before
  full operation. *Verify:* fit a deliberately faulty part; the self-test
  catches it and names the part and reason.
- **OBS-7.6** Manual safe-state controls remain available when software is
  unavailable: power disconnect, pressure vent, joint release, brake release
  or engagement, and limb support points are labelled and operable under the
  documented conditions. *Verify:* with compute disabled, place the body in
  its service and transport states using only the manual controls.

## 8. Service classes

Every part in the serviceable-parts list is assigned one class. The class is
printed in the manual and parts catalogue.

| Class | Meaning | Conformance rule |
|---|---|---|
| **S1 — owner field service** | Inspection, adjustment, or replacement where the body stands, with listed hand tools. | Required for routine wear parts and fault-isolated modules unless a hazard case requires S3 controls. |
| **S2 — independent bench service** | Replacement or rebuild on a bench with published fixtures, drawings, software, and acceptance tests. | Must be available to the owner and any independent repairer; no manufacturer account or proprietary fixture. |
| **S3 — hazard-controlled unit swap** | The owner/independent repairer isolates the hazard and replaces a sealed or hazardous unit as a whole. | Permitted only with OBS-7.1–OBS-7.4 controls, published interface and disposal route, a hazard-justified boundary, and published unit mass/price fractions within the §0 ceiling or an explicit hazard proof for exceeding it. |
| **S4 — depot-only** | Only the manufacturer can perform the work. | Not permitted for a serviceable part. A design that needs S4 for continued operation does not conform, except for sealed internals inside an S3 replaceable unit. |

Depot service may be offered for any class. It fails this standard only when
it is the sole route, when parts/software are withheld from S1–S3 repair, when
choosing independent repair triggers a lock, warranty exclusion, or degraded
function prohibited above, or when an S3 boundary is gerrymandered around a
large assembly to recreate depot dependence under a swap label. The
serviceable-parts list therefore publishes, for every S3 unit, the named
hazard, why a smaller boundary cannot control it, unit mass, unit price, and
both fractions of the complete body.

- **OBS-8.1** S3 dependence is bounded in aggregate. The conformance statement
  publishes aggregate S3 mass fraction and aggregate S3 price fraction for the
  named reference configuration: summed over distinct fitted S3 units,
  counting duplicates fitted to the body, against functional mass and
  body-only transaction price under OBS-0.8. The §0 draft presumptive ceiling is 25% by mass and 25% by price;
  exceeding either fails unless each contributing boundary is hazard-proved
  under OBS-7.4 and the aggregate excess is entered in the OBS-0.10 provisional register
  with an expiry. *Verify:*
  recompute both fractions from the serviceable-parts list, fitted-unit count,
  published unit masses/prices, functional mass, and body-only price.
- **OBS-8.2** Routine repair paths state their S3 crossings. For each common
  repair in the manual — at minimum the FC-1 through FC-8 repairs and each
  consumable replacement — the procedure states how many S3 boundaries it
  crosses, which units they are, and why. A routine wear repair that crosses
  an S3 boundary is presumed gerrymandered unless the hazard case proves the
  wear part cannot be serviced without isolating or replacing that hazardous
  unit. *Verify:* follow the common repair paths in the manual and count S3
  crossings against the published table.
- **OBS-8.3** Anti-slicing rule. Dividing one large sealed assembly into
  multiple nominal S3 units, splitting one hazardous system across labels, or
  moving serviceable wear parts inside S3 units does not conform if the
  aggregate fractions, crossing counts, or repair outcomes recreate depot
  dependence. Boundaries are judged by hazard, aggregate dependence, and what
  the owner must buy or ship — not by how the parts list is sliced. *Verify:*
  audit the largest aggregate S3 subsystem and the highest-crossing routine
  repair against OBS-7.4, OBS-8.1, and OBS-8.2.

## 9. Documentation package checklist

A conforming design ships, or freely publishes before sale, all of the
following for the exact configuration sold:

- [ ] Owner manual: normal operation, charging, cleaning, inspection,
      safe-state controls, and plain-language fault responses.
- [ ] Repair manual: OBS-3.1 procedures, routing, pinouts, torque, calibration,
      and post-repair tests.
- [ ] Exploded diagrams and serviceable-parts list with service class for each
      part.
- [ ] Interface specifications under OBS-2.1, with revision history.
- [ ] Manufacturing packages under OBS-2.5, published outright or escrowed
      under OBS-6.8 with release triggers and licence/non-assert text.
- [ ] Body-class floor table under §0: every conformance number with unit,
      conditions, sample basis, and provisional items named; anchored rated
      continuous force and rated speed with steady-state test conditions;
      OBS-0.8 reference configuration, body-only price allocation, and
      functional-mass statement; per-unit and aggregate S3 mass/price
      fractions and routine-repair S3 crossing counts.
- [ ] Provisional register under OBS-0.10: every provisional excess,
      deviation, escrow deficiency, and open-parameter claim with extent,
      evidence, cure plan, and expiry date/revision.
- [ ] Degraded-mode safety statement under OBS-4.7 and OBS-4.10–OBS-4.15:
      ceilings paired with minimum safe-function floors by class/posture,
      each floor with its OBS-4.13 derivation model and sensitivity,
      supported safe states specified for no-chair, uneven-surface, and
      wearer-unable-to-assist cases with hold duration, pressure/thermal
      measurement points, summon-help endurance, and end-of-endurance
      behaviour under OBS-4.14, any safety-manoeuvre allowance with
      per-episode and per-year repetition caps and wearer reporting under
      OBS-4.15 or its explicit prohibition, fault-episode/subsystem
      taxonomy and caps, and simultaneous-fault accounting.
- [ ] Reference-configuration ageing statement under OBS-0.11: conformance,
      buyer-claim, and disclosure denominators distinguished, recomputation
      at sale/revision, and spares-basket indexation method.
- [ ] Bills of materials, acceptable substitutes, consumables with
      duty/load/environment/percentile life basis, inspection intervals, and
      reject criteria.
- [ ] Spares-basket table at sale under OBS-6.7: minimum composition,
      quantities, unit/line/basket prices, validity period and indexation,
      labour, shipping, tax, tooling, and consumable exclusions, and the plain
      buyer sentence stating basket price and percentage of body-only price.
- [ ] Diagnostic dictionary: codes, plain-language meanings, likely causes,
      isolation steps, limits imposed, and repair references.
- [ ] Firmware/software versions, update and rollback procedure, recovery
      image/procedure, owner-key enrolment/transfer/reset, and offline tools.
- [ ] Hazard procedures under OBS-7.1 and OBS-7.3, including disposal routes.
- [ ] Warranty, parts-availability, escrow, and repair-manufacture terms
      consistent with OBS-1.3, OBS-6.1, OBS-6.3, and OBS-6.8, including named
      escrow agent, funding/insolvency proof, periodic completeness audits,
      and court-free release triggers.
- [ ] Failure-case records and acceptance tests under §10 for known wear and
      fault modes, with evidence class under §12. Where a paper reference-body
      walkthrough is published, its invented numbers are labelled invented and
      it is not presented as hardware or compliance evidence. Bench protocols
      and data sheets for subsystem thermal/drift calibration — for example
      the [knee-bundle bench protocol](knee-bundle-bench-protocol.md) — state
      instrumentation, sequences, calculations, and raw-data fields; invented
      worked examples in them are labelled invented and are not measured data.
      Bench evidence records include the OBS-12.7 sample basis and selection,
      OBS-12.8 pre-registration hash/deposit and amendments, OBS-12.9 trend-fit
      method and instrument-uncertainty budget, gait duty-cycle profile where
      locomotion life or heating is claimed, OBS-12.10 ageing/cycle state,
      OBS-12.11 shakedown anomaly report and dispositions, OBS-12.12
      firmware/limit-table/calibration/safety-threshold versions and hashes
      per unit and run, and OBS-12.13 sacrificial-unit designations and
      destructive-step sequencing.
- [ ] A conformance statement listing every requirement not met and every
      provisional open parameter, rather than claiming blanket compliance.

## 10. Failure cases and acceptance tests

New failure cases are recorded in this form before they are closed:

```text
Failure case:
Trigger / wear mechanism:
Detection and uncertainty:
Immediate safe behaviour:
Plain-language report to wearer/owner:
Capability retained / limits imposed:
Repair or inspection:
Parts, tools, drawings, and software needed:
Post-repair calibration and self-test:
Acceptance test and pass criteria:
Requirement IDs:
```

The following cases are normative examples. A conforming body must handle each
case that its architecture can exhibit; if a case cannot occur, the conformance
statement says why. For a knee actuator/muscle-bundle subsystem, the
[knee-bundle bench protocol](knee-bundle-bench-protocol.md) gives one
concrete thermal-plus-drift test sequence, data sheet, and calculation method
for FC-1, FC-3, FC-5, and FC-6 evidence; other subsystems need equivalent
protocols, and the protocol's invented worked example is not evidence.

### FC-1 — Muscle bundle rupture mid-gesture

- **Required behaviour:** detect force loss, shed or redistribute load, limit
  the affected joint, and avoid snapping tendons, joints, or neighbouring
  bundles into the vacated load path. Degraded operation obeys the OBS-4.7
  ceiling and OBS-4.10 safe-function floor together: if the ceiling is below
  the floor for standing or stepping, transition to a supported safe state
  rather than continuing to stand/step or exceeding the ceiling.
- **Report:** name the bundle/actuator, estimated force or capability lost,
  retained motion, and whether the limb may be used.
- **Repair:** replace or re-tension that bundle alone without replacing the
  whole limb or unrelated actuator group.
- **Acceptance test:** on a bench or restrained test body, cut or release one
  bundle under representative load, including load-bearing posture at the
  degraded ceiling. Pass if load is shed without uncontrolled joint motion,
  the report names the bundle and force loss, standing/stepping continues only
  at or above the published safe-function floor with its OBS-4.13 derivation,
  otherwise the body reaches
  and holds a supported safe state within the ceiling (or within an explicit
  OBS-4.15 safety-manoeuvre allowance, reported to the wearer and counted
  against per-episode/per-year repetition caps), including the OBS-4.14
  no-chair, uneven-surface, and wearer-unable-to-assist cases, and
  single-bundle replacement plus
  calibration restores the stated capability.
- **Requirements:** OBS-2.4, OBS-4.1, OBS-4.2, OBS-4.5, OBS-4.7, OBS-4.10,
  OBS-4.13–OBS-4.15, OBS-7.5.

### FC-2 — Power loss mid-stand or mid-step

- **Required behaviour:** enter a controlled, joint-limited collapse or stable
  safe state; do not lock rigid without warning or drop without resistance
  where the architecture can prevent it.
- **Report:** before loss where possible, and on restart, state that power was
  lost, which joints are released or braked, and what manual action is safe.
- **Repair/recovery:** manual joint releases and limb positioning work
  unpowered; explicit wearer/owner re-enable is required after power returns.
- **Acceptance test:** remove power during bench stand/step simulations at
  several gait phases. Pass if joint travel/descent stays within published
  limits, releases work unpowered, and restored power causes no motion before
  explicit re-enable. For B3, collapse limits are stated before testing and
  the evidence is witnessed under §12, not manufacturer summary alone.
- **Requirements:** OBS-4.2, OBS-4.6, OBS-7.1, OBS-7.6, §12.

### FC-3 — Sensor drift or tendon stretch

- **Required behaviour:** estimate drift against contact, hard-stop, gravity,
  or other physical references; report drift and uncertainty in physical
  units; detect threshold-crossing drift within three qualifying reference
  contacts; reduce speed/force along the published derating curve as
  uncertainty grows; and preserve lifetime drift history.
- **Report:** name the sensor/tendon, estimated offset or stretch with unit,
  uncertainty, capability limit now imposed, and recalibration or inspection
  needed.
- **Repair:** owner recalibration using published references, without a
  proprietary jig; replace the tendon/sensor alone if reject criteria are met.
- **Acceptance test:** introduce known sensor offsets and tendon length change.
  Pass if detection occurs within the stated reference contacts, estimates track
  the introduced values within published uncertainty, derating follows the
  published curve rather than a cliff, recalibration restores accuracy, and the
  prior drift history remains readable.
- **Requirements:** OBS-0.1, OBS-3.6, OBS-4.2–OBS-4.4, OBS-5.1, OBS-5.5,
  OBS-6.5.

### FC-4 — Connector, cable, or fastener failure

- **Required behaviour:** confine electrical, fluid, or mechanical loss to one
  segment/module where the architecture permits; identify the affected segment
  rather than reporting a whole-body failure.
- **Report:** name the connector/cable/fastener location, function lost, and
  whether operation may continue.
- **Repair:** keyed, labelled connectors; named standard fasteners; published
  stripped/seized-fastener extraction; cable/hose replacement without cutting
  unrelated looms.
- **Acceptance test:** disconnect or fault one connector, open one cable
  conductor, and strip one sacrificial fastener in turn. Pass if loss stays in
  the named segment, reports locate each fault, and documented repair restores
  function without parent-part damage.
- **Requirements:** OBS-1.5, OBS-1.6, OBS-2.6, OBS-4.1, OBS-4.2.

### FC-5 — Actuator thermal runaway or overheating

- **Required behaviour:** sense temperature per muscle bundle/actuator group
  by default where local heating can damage tissue, sleeves, insulation, or
  nearby skin; derate and shift load before damage; warn early enough for the
  wearer/owner to stop or seek cooling. A shared sensor is permitted only with
  the OBS-4.8 coupling argument and test. A dead or implausible sensor means
  unknown-and-derated, never assumed cool.
- **Report:** name the hot or unsensed bundle/actuator, temperature or unknown
  thermal state, derating applied, cooling action required, and inspection
  threshold.
- **Repair:** inspect or replace the affected bundle, sensor, driver, or
  cooling path alone; retain the thermal history for diagnosis.
- **Acceptance test:** drive a bench bundle toward its published thermal limit
  with a controlled heat source or blocked cooling while neighbours stay cool;
  then disconnect or fault its temperature sensor. Pass if sensing detects the
  local rise, derating/load shifting and warning occur before the damage
  threshold, sensor loss produces unknown-state derating and report, and
  shutdown/recovery follows the manual.
- **Requirements:** OBS-4.2, OBS-4.4, OBS-4.8, OBS-5.1, OBS-7.2, OBS-7.3.

### FC-6 — Repair completed but calibration is stale

- **Required behaviour:** detect missing, stale, or implausible calibration;
  refuse full force/speed on the affected subsystem; guide recalibration and a
  low-force self-test. Any owner-confirmed degraded mode obeys the OBS-4.7
  ceiling, duration/power-up cap, re-warning, and logged-confirmation rules,
  and the OBS-4.10 safe-function floor: if the ceiling cannot support safe
  standing/stepping, degraded operation and low-force testing occur in or
  while transitioning directly to a supported safe state.
- **Report:** state which part was repaired, which calibration is stale, what
  limit applies, how much degraded time/power-ups remain, and the exact next
  step. Do not report the body as fully repaired until verification passes.
- **Repair:** owner-controlled calibration and repair-log entry in open format,
  offline and without a manufacturer account.
- **Acceptance test:** replace a part and deliberately retain stale calibration,
  including a load-bearing-posture test at the degraded ceiling. Pass if full
  force is refused, degraded operation stays within the OBS-4.7 class cap,
  standing/stepping continues only at or above the OBS-4.10 floor with its
  OBS-4.13 derivation and
  otherwise the body reaches and holds a supported safe state under the
  OBS-4.14 environment cases, any safety-manoeuvre use is wearer-reported and
  counted under OBS-4.15, degraded mode
  expires without silent or paperwork-only renewal, episode/subsystem annual
  accounting is enforced without splitting resets, low-force
  calibration/self-test identifies the mismatch, correct calibration restores
  operation, and the log records confirmations, renewal evidence, and the full
  sequence.
- **Requirements:** OBS-3.6, OBS-4.2, OBS-4.7, OBS-4.10, OBS-4.11,
  OBS-4.13–OBS-4.15, OBS-5.1, OBS-5.5, OBS-7.5.

### FC-7 — Armour or skin panel damage

- **Required behaviour:** damaged armour/skin must not silently disable muscle
  or sensing underneath. If protection or tactile function is reduced, state
  the reduction and any operating limit.
- **Report:** name the panel/section, damage detected or inspection required,
  retained muscle/sensing function, and replacement procedure.
- **Repair:** plate/section is independently removable; published drawing,
  material, thickness, finish, and fastener specification allow local remake
  or third-party replacement.
- **Acceptance test:** fit a cracked, torn, or missing panel on a test body.
  Pass if muscle and sensing self-tests still run or report only the affected
  tactile/protective loss, the panel removes independently, and a locally made
  panel from the published package fits and passes inspection.
- **Requirements:** OBS-1.4, OBS-2.1, OBS-2.4, OBS-2.5, OBS-4.2, OBS-6.4.

### FC-8 — Total sensor loss or false contact

- **Required behaviour:** detect stopped, frozen, saturated, or implausible
  safety-relevant sensor data, including contact reported where joint state,
  load, and neighbouring sensors say contact cannot be occurring. Treat the
  affected estimate as unknown and limit standing, stepping, gripping, or force
  application that depended on it.
- **Report:** name the sensor/estimate no longer trusted, the capability limit
  now imposed, and the inspection or replacement required, through the OBS-4.2
  channels.
- **Repair:** reseat or replace the sensor, cable, or connector alone;
  recalibrate against published references; retain the fault history.
- **Acceptance test:** kill, freeze, saturate, and spoof each safety-relevant
  sensor class in turn on a test body, including a false-contact signal during
  a no-contact motion. Pass if the body distrusts the estimate, limits the
  dependent motion/force, reports the untrusted estimate, and recovers only
  after the signal is plausible and recalibration/self-test passes.
- **Requirements:** OBS-4.1, OBS-4.2, OBS-4.9, OBS-5.1, OBS-5.5, OBS-7.5.

## 11. What this standard is not

- Not a demand that every internal component be owner-repairable. Sealed
  battery cells, potted high-voltage modules, and similar hazardous internals
  may be sealed *as units* if the unit is S3-replaceable, its interface is
  published, and disposal is documented. The line is at the unit boundary, not
  the body boundary.
- Not a ban on manufacturer service. Depot repair, service contracts, and
  technician visits are legitimate offerings; they fail only when they are the
  only route or are protected by withheld parts, software, or information.
- Not a safety certification. A body can be repairable and unsafe, or safe and
  sealed. This project wants neither.
- Not a general pricing rule. It does not cap body or part prices; it requires
  the cost of keeping the body to be knowable before purchase, including the
  OBS-6.7 spares-basket price, and keeping it not to require permission. The
  S3 price fraction in §0 is a boundary test against depot dependence, not a
  price cap.
- Not retroactive absolution. Opening a previously sealed product is welcome
  and can meet this standard from the opening; the sealed period still counts
  as sealed.

## 12. Conformance evidence

A requirement that can be passed only by trusting the manufacturer's summary
has not been tested. Evidence is classed so a reviewer can tell witnessed
behaviour from assertion.

- **OBS-12.1** FC-1 (muscle-bundle rupture), FC-2 (power loss), FC-5 (thermal
  runaway/sensor loss), and FC-6 (stale calibration/degraded cap) require
  witnessed evidence or an independently reproducible test: published setup,
  load, instrumentation, pass criteria fixed before the test, raw result, and
  enough detail for a competent third party to repeat it. Manufacturer-only
  summary assertion does not conform for those cases. FC-1 and FC-6 evidence
  includes the OBS-4.10 load-bearing-posture test at the degraded ceiling and
  transition to a supported safe state where the ceiling is below the
  standing/stepping floor. For B3, FC-1, FC-2,
  FC-5, and FC-6 require witnessed evidence by an independent witness under
  OBS-12.5; independently reproducible manufacturer testing alone is not
  enough where collapse or load-bearing failure can drop, crush, or strand a
  person. Subsystem bench evidence follows a published protocol with
  instrumentation, sequences, data-sheet fields, and calculations fixed
  before testing — the [knee-bundle bench protocol](knee-bundle-bench-protocol.md)
  is this project's template for knee thermal/drift evidence — and invented
  worked examples in such protocols are never evidence. *Verify:* repeat or
  witness one case from the published procedure and compare with the record.
- **OBS-12.2** Every production unit runs self-test and fault-path checks
  before sale and after repair: sensor plausibility, thermal-sensor presence,
  calibration state, degraded-mode limits, manual safe-state controls where
  testable without hazard, and plain-language fault reporting through OBS-4.2
  channels. Results are recorded in the owner log. *Verify:* inspect a
  production unit's log and inject one benign fault; the check catches and
  reports it.
- **OBS-12.3** Fault injection is sampled per production batch, not only on a
  golden prototype. Each batch record states sample size, selection method,
  faults injected, pass/fail per unit, and disposition of failures. Batch
  definition and sample size are published; changing them after a failure is a
  new revision under OBS-0.3. *Verify:* audit batch records against shipped
  serial ranges.
- **OBS-12.4** Conformance claims name the exact model revision, firmware,
  body class, floor-table values, evidence class per failure case, provisional
  open parameters with OBS-0.10 expiry dates/revisions, reference
  configuration and OBS-0.8 denominators, and every requirement not met. A blanket “meets the open-
  body service standard” claim without that statement does not conform.
  *Verify:* the claim can be traced to a dated conformance statement for the
  configuration sold.
- **OBS-12.5** Witness independence is defined, not asserted. A witness for
  §12 evidence must not be an employee, contractor with a success-contingent
  fee, equity holder, sales agent, or other party whose compensation depends on
  a pass for the model under test; must not have designed the subsystem under
  test; and must disclose financial, employment, and prior consulting
  relationships with the manufacturer in the evidence record. The witness
  receives pass criteria before the test, may record failures without
  manufacturer editing, and signs the raw result, not only a summary.
  *Verify:* witness disclosure and signature are present, exclusions are
  checked, and the signed record matches the raw data retained under OBS-12.6.
- **OBS-12.6** Raw conformance data is retained for the support period. Test
  setups, criteria fixed before testing, instrumentation, raw measurements,
  failures and retests, batch/sample records, witness disclosures, escrow
  audits, and conformance statements are retained in exportable form for at
  least the OBS-6.1 parts/support period from last sale, or longer where the
  support promise is longer. Summaries may be published, but they do not
  replace the raw record. *Verify:* retrieve the raw record for an old model
  revision and trace a current conformance claim back to it.
- **OBS-12.7** Bench claims carry a sample floor and a selection rule, by
  claim type. A population claim — a rating, floor, derating curve, drift
  bound, or life figure asserted for units generally — states its minimum
  sample size before testing and meets it with production-representative
  units: draft floor five units for rating/floor claims and three units for
  curve/shape claims, spanning more than one lot or date code where
  production exists, exact floors by claim type open in §14. Selection method,
  serial/lot/date-code of every unit, and exclusion rules are fixed before
  testing under OBS-12.8; excluded units and failed runs remain in the record
  with reasons; every tested unit is reported and the worst unit governs
  under OBS-0.4. A single unit (n=1) may support provisional claims only,
  explicitly labelled with sample basis and OBS-0.10 expiry; it never
  supports full conformance for a population claim, however good the result.
  Golden-prototype evidence is labelled as such and does not substitute for
  production-representative samples. *Verify:* audit the evidence record
  against the claim type; count units, lots, exclusions, and failures; an
  n=1 population claim without provisional labelling fails.
- **OBS-12.8** Bench criteria are pre-registered, not reconstructed after
  the data. Before first data for a conformance bench run, the criteria,
  sample selection and exclusions, sequences, fit methods, and
  pass/provisional/fail rules are deposited in tamper-evident form:
  timestamped, with a cryptographic hash of the registered text and an
  escrow or equivalent deposit a reviewer can check the hash against.
  Amendments after first data are versioned, timestamped, and justified in
  the record; where an amendment could affect a verdict, results are
  reported under both the old and new criteria. A criterion first written
  after seeing the result it judges is not a conformance criterion.
  *Verify:* recompute the hash, check the deposit timestamp precedes the raw
  data timestamps, and read amendments against the verdicts they touch.
- **OBS-12.9** Trend claims use a mandatory fit method judged against
  instrument uncertainty. Steady-state, derating, and drift trends state
  before testing: the fit method, minimum sample count and sampling
  interval over the judged window, instrument accuracy, resolution, and
  repeatability for each channel, how uncertainty propagates through the
  fit to the judged quantity, and dropout/outlier rejection rules. Draft
  shape: combined instrument-plus-fit uncertainty on the judged trend is at
  most one third of the tolerance being judged; exact ratios and sample
  floors are open in §14. Where instrument uncertainty can swallow the
  tolerance, the trend claim is provisional at best, and a favourable point
  estimate does not convert it to a pass. Absolute accuracy and trend
  repeatability are distinguished: a systematic offset that cancels in a
  trend may not be double-counted, and noise that does not cancel may not be
  ignored. *Verify:* recompute the fit and its uncertainty from the raw
  series; check the uncertainty budget against the tolerance judged.
- **OBS-12.10** Evidence states the ageing state it covers. Every bench
  claim names the age and cycle state of the tested hardware — thermal
  cycles, mechanical cycles, calendar age, and consumable wear state — and
  the claim extends only to states the evidence covers. Aged-hardware
  performance claimed from new-hardware evidence alone is provisional under
  OBS-0.10 until an ageing/cycle leg with pre/post thermal and drift
  measurements is run, or the claim is explicitly scoped to new hardware in
  sales material and the conformance statement. *Verify:* compare claimed
  service life and aged performance against the cycle/age state in the
  evidence record; unscoped extrapolation fails.
- **OBS-12.11** Shakedown precedes claim-bearing bench work. Before any
  unit in a claim-bearing sample is touched, one exploratory unit runs the
  full test sequence to prove the fixture, instrumentation, timestamping,
  data pipeline, and abort behaviour end to end. Shakedown data are
  exploratory: excluded from conformance, rating, and population claims,
  never counted toward an OBS-12.7 sample floor, and kept in the evidence
  record with every anomaly reported — anomaly, sequence step, raw-data
  reference, fixture/instrumentation/pipeline/abort implication,
  disposition, and any protocol amendment. Claim-bearing testing starts
  only after shakedown anomalies are dispositioned; the sequence is
  shakedown, disposition, pre-registration under OBS-12.8, then the
  claim-bearing sample. Protocol changes arising from shakedown are
  incorporated into that pre-registration with the shakedown report
  referenced, or, if made after pre-registration, follow the OBS-12.8
  amendment rules with dual-criteria reporting where verdicts could change.
  A bench whose fixture, clocks, pipeline, or abort path has never run the
  full sequence does not produce claim-bearing data; it produces
  shakedown data, whatever it is labelled. *Verify:* the shakedown record
  and anomaly dispositions predate the pre-registration deposit, which
  predates claim-sample raw data; no shakedown unit or run appears in any
  claim sample.
- **OBS-12.12** The tested configuration is frozen across the claim-bearing
  sample. Firmware, limit table, calibration constants, and safety
  thresholds are recorded by version and cryptographic hash for every unit
  and every run, and do not change across the sample. Any mid-sample
  change to firmware, limits, calibration constants, or safety thresholds
  invalidates pooling across the change: results before and after are
  different configurations, pre-registration restarts for the new
  configuration, and the sample floor must be met again for claims about
  it — unless an equivalence rule stated in the pre-registration before
  first claim data applies and its evidence is recorded. Silent updates,
  including automatic firmware or limit-table updates during a sample,
  are non-conformance for every claim pooled across them. *Verify:*
  compare version/hash records across all units and runs in the sample;
  any change without a restarted pre-registration or an evidenced
  pre-registered equivalence rule fails pooling.
- **OBS-12.13** Destructive and life-consuming steps are sequenced last or
  assigned to designated sacrificial units. Bundle release/cut, ageing and
  cycle legs, thermal abuse, and any step expected to damage or materially
  age a unit run only after that unit's non-destructive measurements are
  complete, or on sacrificial units designated by serial in the
  pre-registration. Sacrificial units are not silently replaced: a
  replacement is a sample change under OBS-12.7/OBS-12.8, recorded with
  reason, and destroyed or aged units remain in the record with their
  pre-destruction data. Claim units destroyed early by mis-sequencing do
  not quietly leave the sample; the loss is reported and the claim is
  provisional until the sample floor is met again. *Verify:* sequence
  records show destructive steps last per unit or on designated serials;
  sample accounting reconciles every unit from selection to disposition.

## 13. Conformance checklist

A buyer, reviewer, or person who will live in the body can run this with the
manual, listed tools, and a test body where fault injection would be unsafe.
Every “no” is a named failure.

1. Can I open every panel over a serviceable part with listed hand tools for
   its rated cycle life — at least 50 cycles and three times expected openings
   over the support period — without damage? (OBS-1.1, OBS-1.2, OBS-1.5)
2. Does the warranty survive my opening it or fitting a non-manufacturer part?
   (OBS-1.3)
3. Can I remove skin/armour and still run muscle/sensing self-tests?
   (OBS-1.4, FC-7)
4. Are interfaces, drawings, BOMs, materials, tolerances, substitutes, and
   fabrication files published well enough for a third party to make parts?
   (OBS-2.1, OBS-2.5, OBS-6.4)
5. Are modules separable at skin/armour, muscle, sensor, battery, compute,
   joint, hand, and head boundaries? (OBS-2.4)
6. Does the manual take me from symptom to part, with routing, pinouts,
   torques, calibration, reassembly checks, and owner-available software?
   (OBS-3.1, OBS-3.2, OBS-3.4)
7. Will it accept a used, substitute, or third-party part without pairing or
   account checks? (OBS-2.3, OBS-3.3)
8. Does every fault tell me locally, in plain language, what failed, what is
   reduced, and what to do — including through non-visual and non-speech
   channels? (OBS-4.2)
9. Cut/release one muscle bundle under load, including load-bearing posture at
   the degraded ceiling: does it shed load, name the bundle and force lost,
   stand/step only at or above the safe-function floor — published with a
   derivation I can recompute — or reach a supported
   safe state within the ceiling with no chair, on an uneven surface, and
   without wearer assistance, and allow single-bundle repair?
   (FC-1, OBS-4.10, OBS-4.13, OBS-4.14)
10. Remove power mid-stand/step: is collapse controlled, do manual releases
    work unpowered, and is explicit re-enable required? (FC-2)
11. Introduce drift/stretch: is it detected within three qualifying reference
    contacts, reported in physical units with uncertainty, derated along a
    published curve, recalibrated by the owner, and kept in lifetime history?
    (FC-3)
12. Fault a connector/cable/fastener: is loss confined to one segment, and can
    a stripped fastener be extracted without parent damage? (FC-4)
13. Heat one actuator bundle while neighbours stay cool, then kill its
    temperature sensor: does local sensing derate, shift load, and warn before
    damage, and does sensor loss mean unknown-and-derated rather than cool?
    (FC-5, OBS-4.8)
14. Fit a part with stale calibration: is full force refused, is degraded mode
    capped against anchored ratings in force/speed, days, power-ups, and total
    degraded days per fault-episode identity and subsystem per year, with
    re-warning and logged confirmations, B3 maker-cost extension logged against
    the maker when supply misses the window, safe-function floor respected in
    load-bearing posture, any safety-manoeuvre use reported to me in plain
    language and counted against per-episode/per-year repetition caps, and
    does it expire without silent, paperwork-only, or
    episode-splitting renewal until repair, calibration, and low-force
    self-test pass? (FC-6, OBS-4.7, OBS-4.10, OBS-4.11, OBS-4.15,
    OBS-0.5–OBS-0.7)
15. Can I read diagnostics, drift, thermal, calibration, and repair logs
    offline with no account? (OBS-5.1, OBS-3.6)
16. Does core function survive a month offline, the manufacturer disappearing,
    and certificates/licences/subscriptions expiring? (OBS-5.2)
17. Can I decline/roll back firmware, recover corrupted software, and hold or
    transfer recovery keys myself? (OBS-5.3, OBS-5.4, OBS-5.7)
18. Are parts orderable at published prices for at least ten years from last
    sale (or genuinely substituted by complete openness), consumable lives
    stated with duty/load/environment/percentile, substitutes named, the
    minimum spares basket priced in a table at sale with validity and
    indexation, exclusions, overlaps counted once, basket fraction of body-only
    price, and a plain buyer sentence stating that percentage without
    softening,
    and escrow named, funded, audited at deposit/revision/at least every two
    years with a short cure period, pooled only if segregated, court-free on
    release, with licence/non-assert terms in force? (OBS-6.1–OBS-6.8)
19. Can I lock out battery, pressure, voltage, heat, springs/tendons, and
    raised limbs, prove the safe state, service the body, and have it prove
    itself afterwards? (OBS-7.1–OBS-7.6)
20. Is every serviceable part classed S1, S2, or S3 — with no S4 depot-only
    route required, every S3 boundary hazard-justified with published per-unit
    and aggregate mass/price fractions, routine-repair S3 crossings stated, and
    no slicing of one depot assembly into nominal S3 units? (§8, OBS-7.4)
21. Are conformance numbers stated against §0 floors in comparable units and
    conditions, with rated continuous force and rated speed anchored to
    steady-state tests meeting the OBS-0.9 floor shape, fractions computed
    from unpadded OBS-0.8 denominators for a named reference configuration,
    every provisional item in a register with an expiry after which the
    claim drops to non-conforming, and ageing denominators recomputed at sale
    and revision with basket indexation and maker increases disclosed?
    (OBS-0.1–OBS-0.11)
22. Kill, freeze, saturate, or spoof a safety-relevant sensor, including false
    contact: does the body distrust the estimate, limit dependent motion/force,
    and report it? (FC-8, OBS-4.9)
23. Are FC-1, FC-2, FC-5, and FC-6 backed by witnessed or independently
    reproducible evidence — witnessed for B3 — with witness independence
    disclosed, raw data retained for the support period, every unit
    self-tested, fault injection sampled per production batch, bench claims
    meeting their sample floor with production-representative selection (n=1
    labelled provisional only), criteria pre-registered with a timestamped
    hash/deposit before first data, trend fits whose instrument uncertainty
    cannot swallow the tolerance judged, gait duty-cycle evidence beside any
    static rating used for locomotion life or heating, and ageing/cycle
    state stated for every claim? (§12, OBS-12.7–OBS-12.10)
24. Overlap two faults and try renaming or splitting one of them: does the
    most restrictive ceiling govern, do episode and subsystem allowances keep
    accruing without reset, is the combined limit reported with every fault
    named, and does the body reach a supported safe state if combined
    capability falls below the safe-function floor? (OBS-4.10–OBS-4.12)
25. Take away the chair, tilt the floor, and make the wearer unable to assist:
    does the supported safe state still transition and hold for its stated
    duration within stated pressure/thermal limits, summon help on its stated
    energy/communications budget with no network, and end endurance in a
    stated controlled state rather than silent collapse — and can I recompute
    the safe-function floor from its published derivation and see which
    assumption moves it most? (OBS-4.13, OBS-4.14)
26. Was the bench shaken down on one exploratory unit — full sequence,
    anomalies reported and dispositioned, data excluded from claims —
    before pre-registration and the claim-bearing sample, with firmware,
    limit table, calibration constants, and safety thresholds frozen and
    hashed across that sample, and destructive or life-consuming steps
    last or on designated sacrificial units with no silent replacement?
    (OBS-12.11–OBS-12.13)

## 14. Open parameters and questions

Not yet settled; silence is not a decision. Draft floors in §0 bind for review
until replaced by better-evidenced numbers, and provisional conformance must
say so:

- **Body-class boundaries and floor values (§0).** B1/B2/B3 boundaries,
  degraded-mode ceiling/duration/annual cap, per-unit and aggregate S3
  mass/price fractions, panel-cycle multiplier, drift-detection contacts, and
  dead-sensor derating need bench data, hazard analysis, and costing across
  architectures. B3 draft values for degraded mode, dead-sensor derating,
  collapse evidence, and witnessed evidence are stricter first; class-specific
  values for the remaining parameters are still open.
- **Rated-value test details (OBS-0.5–OBS-0.7, OBS-0.9).** The steady-state
  floor shape is stated with draft values; exact hold duration, trend window
  and tolerance, ambient-at-body tolerance, reference-load definitions by
  subsystem, battery state-of-charge range, and production sample basis need
  bench practice so ratings compare like with like.
- **Denominator allocation (OBS-0.8).** Lease and subscription bodies,
  trade-in credit, mandatory service bundles, stability ballast, and cosmetic
  mass with tactile/protective function need worked allocation rules so
  body-only price and functional mass cannot be padded by contract structure.
- **Provisional duration (OBS-0.10).** Maximum provisional period, extension
  limits, and buyer notification at expiry need practice; the expiry mechanism
  itself is no longer optional.
- **B3 maker-supply extension (OBS-4.7).** Maximum extension, loaner
  equivalence for a personally fitted body, and cost allocation where the
  wearer delayed ordering remain open; maker-caused days must not be charged
  to the wearer.
- **Minimum safe-function floors (OBS-4.10, OBS-4.13).** Floor values by body class,
  joint/subsystem, posture, external load, and support condition, and the
  derivation-model conventions that make floors comparable across designs
  (disturbance allowance, margin combination, sensitivity reporting), need
  hazard analysis and bench data. The pairing of ceiling with floor, the
  supported-safe-state rule, and publication of the derivation are no longer
  optional; a floor without derivation fails now.
- **Supported safe-state endurance (OBS-4.14).** Minimum hold durations by
  body class, contact-pressure limit values and averaging conventions,
  skin-contact and actuator thermal limits during hold, uneven-surface test
  severities, summon-help energy/communications budgets, and acceptable
  end-of-endurance behaviours need clinical, thermal, and bench input. The
  no-chair, uneven-surface, and wearer-unable-to-assist cases and the stated
  units/measurement points/failure behaviour are required now.
- **Safety-manoeuvre allowance (OBS-4.15).** Whether any bounded allowance
  above a degraded ceiling should exist at all, and if so its
  force/speed/duration bounds and per-episode/per-year repetition caps,
  re-arm conditions, and escalation steps, need hazard analysis and bench
  data. If an allowance exists, repetition caps and plain-language wearer
  reporting of every use are required now; unstated exceedance is prohibited.
- **Fault-episode and simultaneous-fault accounting (OBS-4.11, OBS-4.12).**
  Subsystem taxonomy granularity, per-subsystem cap values, recurrence
  windows, and combined-fault test matrices remain open; anti-splitting
  identity and most-restrictive-ceiling accounting are required now.
- **Reference-configuration ageing (OBS-0.11).** Index choice, adjustment
  cadence, disclosure format, and treatment of leases/subscriptions/trade-ins
  over a ten-year support period remain open; recomputation at sale/revision,
  basket indexation, and disclosure of maker increases beyond index are
  required now.
- **Parts/support period and openness substitution (OBS-6.1, OBS-6.8).** Ten
  years from last sale is the draft floor. Audit cadence is now deposit,
  revision, and at least every two years with a draft 30-day cure; what
  complete openness must include before it can substitute for duration, exact
  cure length, and pooled-escrow segregation/funding for low-volume bodies
  remain open.
- **Actuator, torque, response-time, thermal, and failure-rate figures** for a
  reference body. Those belong in actuator/body-plan notes; this standard sets
  service behaviour that should hold across the eventual numbers.
- **Consumable life definitions (OBS-6.2).** Common duty profiles, load
  spectra, environments, percentiles, and end-of-life criteria need shared
  definitions before lives are comparable across designs.
- **Manufacturing-package licence and patent terms (OBS-2.5, OBS-6.3,
  OBS-6.8).** The required rights are stated; exact licence, non-assert,
  escrow-agent, and release language needs competent drafting for each
  jurisdiction of sale.
- **Service-class thresholds (§8).** Which masses, voltages, pressures,
  temperatures, and stored energies move a task from S1 to S2 or S3 needs
  hazard analysis per architecture, beyond the per-unit and aggregate S3
  anti-gerrymandering ceilings and routine-repair crossing counts.
- **Drift and uncertainty thresholds (OBS-4.3, FC-3).** Reference-contact
  definitions, derating-curve shapes, and uncertainty budgets need bench data
  for each sensor/tendon class.
- **Thermal sensing granularity (OBS-4.8, FC-5).** Per-bundle/group sensing is
  the default; coupling arguments, sensor placement, and damage thresholds
  remain architecture-specific.
- **Conformance evidence sampling (§12).** Batch definition, fault-injection
  sample sizes, witness accreditation, and raw-data formats remain open;
  witness exclusions/disclosure and support-period raw-data retention are now
  required, but their administration needs practice. Bench sample floors by
  claim type (OBS-12.7), pre-registration deposit practice (OBS-12.8),
  trend-fit methods, minimum samples, and uncertainty-to-tolerance ratios
  (OBS-12.9), gait duty-cycle profile definitions tied to OBS-6.2 consumable
  duty, ageing/cycle leg counts and severities (OBS-12.10), shakedown
  anomaly disposition practice (OBS-12.11), configuration-equivalence rules
  for firmware/limit changes (OBS-12.12), and sacrificial-unit provisioning
  by claim type (OBS-12.13) need bench practice; the shapes — n=1
  provisional only, criteria hashed and deposited before first claim data,
  uncertainty that can swallow a tolerance demoting the claim, ageing state
  scoping every claim, shakedown before the claim sample, a frozen tested
  configuration, and destructive steps last or sacrificial — are required
  now.
- **Spares-basket composition (OBS-6.7, OBS-0.11).** The minimum basket and
  plain buyer sentence are now defined; body-class additions, price-validity
  floor, index selection, and labour/shipping exclusion conventions still need
  common definitions so basket prices compare like with like.
- **Reference-body collisions.** The paper
  [reference-body walkthrough](reference-body-service-walkthrough.md) records
  collisions found by exercising FC-1–FC-8 on invented numbers, including
  thermal load-shifting after bundle rupture, distrusted contacts and drift
  detection, B3 degraded windows against parts lead time, and degraded
  ceilings below the minimum safe-function floor for standing/stepping.
  Collisions marked needs-judgement there remain open here.
- **Bench calibration numbers.** Structural requirements are now stated for
  the parameters above; their values are calibration questions. The
  [knee-bundle bench protocol](knee-bundle-bench-protocol.md) prioritises the
  first subsystem measurements — knee thermal derating, sensor coupling and
  dead-sensor behaviour, neighbour heating after load shedding, gait
  duty-cycle heating and drift, ageing/cycle effects, and tendon/sensor
  drift with uncertainty — and lists the open questions real bench numbers
  must answer. Until those numbers exist, worked examples are invented and
  conformance for the affected parameters is provisional under OBS-0.10. The
  next evidence step is hardware: first real knee numbers under the protocol,
  shaken down on an exploratory unit, then pre-registered and sample-based
  under a frozen configuration, replacing invented example values. Stated
  prediction, to be tested rather than assumed: the first open parameter
  expected to move from real knee numbers is neighbour-heating rate after
  load shedding. Shakedown anomalies are evidence about the bench and are
  reported as such; they are not claim data.

## Sources and grounding

External facts are limited to the delivery/pricing context in the introduction:

- 1X, “1X Delivery Update,” published 2026-12-29:
  <https://www.1x.tech/discover/1x-delivery-update>
- 1X, “2026 Update,” 2026-12-29:
  <https://www.1x.tech/discover/1x-2026-update>
- i10X News, “1X NEO delivery date: who gets the home robot and what it
  costs,” checked 2026-12-30, for the listed $20,000 / $499-per-month pricing:
  <https://i10x.ai/news/1x-neo-home-robot-delivery-date-price-europe>

Project grounding, referenced rather than duplicated:

- [Safety standards landscape](safety-standards-personal-robots.md)
- [Contact force limits model](contact-force-limits-model.md)
- [Battery safety for a human-scale soft body](battery-safety-soft-body.md)
- [Cybersecurity as a safety function](cybersecurity-protection-against-corruption.md)
- [Power distribution and charging interface](power-distribution-charging.md)
- [Skin systems survey](skin-systems-survey.md)
- [Tendon drive at body scale](tendon-drive.md)
- [Joint design survey](joint-design-survey.md)
- [Head and face](head-and-face.md)
- [Reference-body service walkthrough](reference-body-service-walkthrough.md) —
  paper exercise with invented numbers, not hardware evidence
- [Knee-bundle bench protocol](knee-bundle-bench-protocol.md) — thermal,
  gait duty-cycle, ageing/cycle, and drift measurement protocol with
  shakedown, sample, pre-registration, configuration-freeze,
  destructive-sequencing, and trend-fit rules, data sheet, shakedown anomaly
  template, and calculations for one subsystem; worked example invented,
  not measured data
