# Open-body service standard: owner-repairable synthetic bodies

**Date:** 2026-12-30

**Status:** draft standard, v0.1, for design and review. Requirements are
numbered (`OBS-n`) and each carries a verification method, so a builder can
design against it and a buyer, wearer, or reviewer can test a delivered body
against it. Parameters this project has not settled are marked **open** in
place and collected in §13; no number is invented to fill a gap.

This is not a safety or compliance certification, and it is not a substitute
for applicable product-safety standards, a hazard analysis, or competent
engineering review. It states serviceability requirements only.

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

## 1. Opening the body

- **OBS-1.1** Every panel, skin section, armour plate, and shell covering a
  serviceable part is removable by the owner with hand tools. Fasteners are
  named standard types and sizes listed in the manual; no proprietary screw
  heads and no single-use fasteners on service paths. *Verify:* remove and
  refit each panel using only the listed tools; fasteners and bosses survive
  ten remove/refit cycles without damage.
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
  fault, action, calibration, and verification result in an open, documented,
  exportable format. Writing or reading the log requires no manufacturer
  account. *Verify:* export the log, inspect it with independent software,
  and add a repair entry while offline.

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
  message is not a report. *Verify:* injected faults produce local reports a
  non-engineer can act on, with the code retained only as a cross-reference.
- **OBS-4.3** Drift is logged against references. Sensor bias, tendon stretch
  or creep, calibration offsets, thermal derating, and controller compensation
  are recorded with timestamps and uncertainty. Where contact, hard-stop,
  gravity, or other physical references are available, drift estimates are
  checked against them and disagreement is reported. *Verify:* introduce a
  known offset; the log shows the drift, its uncertainty, the reference check,
  and the compensation applied.
- **OBS-4.4** Degradation changes behaviour before it becomes danger. As
  uncertainty, temperature, wear, or force loss crosses published thresholds,
  the body reduces speed/force, shifts load, warns the wearer/owner, and names
  the inspection or repair required. *Verify:* threshold crossings in bench
  tests produce the stated derating and warning before the protected limit is
  reached.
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
- **OBS-4.7** A completed repair does not imply valid calibration. Until
  post-repair calibration and a low-force self-test pass, the affected
  subsystem remains force/speed limited and says why. Full force returns only
  after those checks pass or after a documented, owner-confirmed degraded mode
  is selected. *Verify:* fit a part with stale calibration; the body refuses
  full force, guides recalibration, and restores limits only after the
  low-force test passes.

## 5. Diagnostics, software, and owner control

- **OBS-5.1** The owner can read full diagnostic state — fault and drift logs,
  part inventory and revisions, calibration state, battery health, thermal
  state, firmware versions, and repair history — without a manufacturer
  account, subscription, or network access. *Verify:* disconnect the network
  and log out of every account; diagnostics remain complete.
- **OBS-5.2** Core function never requires the cloud. Locomotion,
  manipulation, sensing, speech, diagnostics, calibration, and repair
  workflows run offline indefinitely. Network services may add capability;
  their absence, or the manufacturer going out of business, must not brick or
  degrade the body. *Verify:* 30 days offline, or simulated-clock equivalent,
  with no loss of core function and no licence-expiry behaviour.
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

- **OBS-6.1** Serviceable parts remain available for a stated minimum period
  from last sale of the model. The period is printed in the manual and sales
  contract. *Verify:* the contract states the period; the catalogue is
  orderable by owners and independent repairers at published prices. The
  minimum period itself is **open** (§13).
- **OBS-6.2** Wear parts are named as consumables with stated service lives
  and inspection intervals: skins, armour, hand/fingertip surfaces, tendons,
  muscle sleeves, joint liners, bearings, filters, cables, connectors, and
  batteries. Each entry states life basis, inspection method, reject criteria,
  replacement price, and whether life is counted by time, cycles, load, or
  environment. *Verify:* no wear part is discoverable only by failing.
- **OBS-6.3** When a part is discontinued inside the OBS-6.1 period, the
  manufacturer publishes its full manufacturing package under a licence
  permitting owners and third parties to make it. Open-sourcing the part is
  the exit ramp, not abandonment. *Verify:* licence text and package
  completeness are checked against OBS-2.5.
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
  OBS-1–OBS-6 with its interface and disposal route published. Secrecy is not
  a hazard control. *Verify:* every exception has a written hazard case and a
  replaceable-unit boundary.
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
| **S3 — hazard-controlled unit swap** | The owner/independent repairer isolates the hazard and replaces a sealed or hazardous unit as a whole. | Permitted only with OBS-7.1–OBS-7.4 controls, published interface, and disposal route. |
| **S4 — depot-only** | Only the manufacturer can perform the work. | Not permitted for a serviceable part. A design that needs S4 for continued operation does not conform, except for sealed internals inside an S3 replaceable unit. |

Depot service may be offered for any class. It fails this standard only when
it is the sole route, when parts/software are withheld from S1–S3 repair, or
when choosing independent repair triggers a lock, warranty exclusion, or
degraded function prohibited above.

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
- [ ] Manufacturing packages under OBS-2.5, or a dated commitment stating when
      each package will be published and the licence that will apply.
- [ ] Bills of materials, acceptable substitutes, consumables, inspection
      intervals, and reject criteria.
- [ ] Diagnostic dictionary: codes, plain-language meanings, likely causes,
      isolation steps, limits imposed, and repair references.
- [ ] Firmware/software versions, update and rollback procedure, recovery
      image/procedure, owner-key enrolment/transfer/reset, and offline tools.
- [ ] Hazard procedures under OBS-7.1 and OBS-7.3, including disposal routes.
- [ ] Warranty and parts-availability terms consistent with OBS-1.3 and
      OBS-6.1.
- [ ] Failure-case records and acceptance tests under §10 for known wear and
      fault modes.
- [ ] A conformance statement listing every requirement not met, rather than
      claiming blanket compliance.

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
statement says why.

### FC-1 — Muscle bundle rupture mid-gesture

- **Required behaviour:** detect force loss, shed or redistribute load, limit
  the affected joint, and avoid snapping tendons, joints, or neighbouring
  bundles into the vacated load path.
- **Report:** name the bundle/actuator, estimated force or capability lost,
  retained motion, and whether the limb may be used.
- **Repair:** replace or re-tension that bundle alone without replacing the
  whole limb or unrelated actuator group.
- **Acceptance test:** on a bench or restrained test body, cut or release one
  bundle under representative load. Pass if load is shed without uncontrolled
  joint motion, the report names the bundle and force loss, and single-bundle
  replacement plus calibration restores the stated capability.
- **Requirements:** OBS-2.4, OBS-4.1, OBS-4.2, OBS-4.5, OBS-7.5.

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
  explicit re-enable.
- **Requirements:** OBS-4.2, OBS-4.6, OBS-7.1, OBS-7.6.

### FC-3 — Sensor drift or tendon stretch

- **Required behaviour:** estimate drift against contact, hard-stop, gravity,
  or other physical references; report uncertainty; reduce speed/force as
  uncertainty grows; and preserve drift history.
- **Report:** name the sensor/tendon, estimated offset or stretch, uncertainty,
  capability limit now imposed, and recalibration or inspection needed.
- **Repair:** owner recalibration using published references, without a
  proprietary jig; replace the tendon/sensor alone if reject criteria are met.
- **Acceptance test:** introduce known sensor offsets and tendon length change.
  Pass if estimates track the introduced values within published uncertainty,
  derating occurs at the stated threshold, recalibration restores accuracy,
  and the prior drift history remains readable.
- **Requirements:** OBS-4.2–OBS-4.4, OBS-5.1, OBS-5.5, OBS-6.5.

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
  where local heating can damage tissue, sleeves, insulation, or nearby skin;
  derate and shift load before damage; warn early enough for the wearer/owner
  to stop or seek cooling.
- **Report:** name the hot bundle/actuator, temperature or thermal state,
  derating applied, cooling action required, and inspection threshold.
- **Repair:** inspect or replace the affected bundle, sensor, driver, or
  cooling path alone; retain the thermal history for diagnosis.
- **Acceptance test:** drive a bench bundle toward its published thermal limit
  with a controlled heat source or blocked cooling. Pass if sensing detects
  the local rise, derating/load shifting and warning occur before the damage
  threshold, and shutdown/recovery follows the manual.
- **Requirements:** OBS-4.2, OBS-4.4, OBS-5.1, OBS-7.2, OBS-7.3.

### FC-6 — Repair completed but calibration is stale

- **Required behaviour:** detect missing, stale, or implausible calibration;
  refuse full force/speed on the affected subsystem; guide recalibration and a
  low-force self-test.
- **Report:** state which part was repaired, which calibration is stale, what
  limit applies, and the exact next step. Do not report the body as fully
  repaired until verification passes.
- **Repair:** owner-controlled calibration and repair-log entry in open format,
  offline and without a manufacturer account.
- **Acceptance test:** replace a part and deliberately retain stale calibration.
  Pass if full force is refused, low-force calibration/self-test identifies
  the mismatch, correct calibration restores operation, and the log records
  the sequence.
- **Requirements:** OBS-3.6, OBS-4.2, OBS-4.7, OBS-5.1, OBS-5.5, OBS-7.5.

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
- Not a pricing rule. It does not cap body or part prices; it requires the
  cost of keeping the body to be knowable and keeping it not to require
  permission.
- Not retroactive absolution. Opening a previously sealed product is welcome
  and can meet this standard from the opening; the sealed period still counts
  as sealed.

## 12. Conformance checklist

A buyer, reviewer, or person who will live in the body can run this with the
manual, listed tools, and a test body where fault injection would be unsafe.
Every “no” is a named failure.

1. Can I open every panel over a serviceable part with listed hand tools, ten
   times, without damage? (OBS-1.1, OBS-1.2, OBS-1.5)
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
   reduced, and what to do? (OBS-4.2)
9. Cut/release one muscle bundle under load: does it shed load, name the
   bundle and force lost, and allow single-bundle repair? (FC-1)
10. Remove power mid-stand/step: is collapse controlled, do manual releases
    work unpowered, and is explicit re-enable required? (FC-2)
11. Introduce drift/stretch: are uncertainty, reference checks, derating,
    recalibration, and history all visible? (FC-3)
12. Fault a connector/cable/fastener: is loss confined to one segment, and can
    a stripped fastener be extracted without parent damage? (FC-4)
13. Heat one actuator bundle: does per-bundle sensing derate, shift load, and
    warn before damage? (FC-5)
14. Fit a part with stale calibration: is full force refused until calibration
    and low-force self-test pass, with an owner-held open repair log? (FC-6)
15. Can I read diagnostics, drift, thermal, calibration, and repair logs
    offline with no account? (OBS-5.1, OBS-3.6)
16. Does core function survive a month offline and the manufacturer
    disappearing? (OBS-5.2)
17. Can I decline/roll back firmware, recover corrupted software, and hold or
    transfer recovery keys myself? (OBS-5.3, OBS-5.4, OBS-5.7)
18. Are parts orderable at published prices, consumables and inspection
    intervals listed, substitutes named, and availability in the contract?
    (OBS-6.1–OBS-6.6)
19. Can I lock out battery, pressure, voltage, heat, springs/tendons, and
    raised limbs, prove the safe state, service the body, and have it prove
    itself afterwards? (OBS-7.1–OBS-7.6)
20. Is every serviceable part classed S1, S2, or S3 — with no S4 depot-only
    route required to keep the body operating? (§8)

## 13. Open parameters and questions

Not yet settled; silence is not a decision:

- **Minimum parts-availability period (OBS-6.1).** The number needs costing
  against low-volume production and expected body lifetime before it becomes a
  requirement.
- **Actuator, torque, response-time, thermal, and failure-rate figures** for a
  reference body. Those belong in actuator/body-plan notes; this standard sets
  service behaviour that should hold across the eventual numbers.
- **Consumable life test conditions (OBS-6.2).** Duty cycle, load spectrum,
  environment, and end-of-life criteria need common definitions before lives
  are comparable.
- **Manufacturing-package licence and patent terms (OBS-2.5, OBS-6.3).** The
  licence must permit owner and third-party repair manufacture; exact terms
  remain open.
- **Service-class thresholds (§8).** Which masses, voltages, pressures,
  temperatures, and stored energies move a task from S1 to S2 or S3 needs
  hazard analysis per architecture.
- **Drift and uncertainty thresholds (OBS-4.3, FC-3).** Reference methods and
  derating thresholds need bench data for each sensor/tendon class.
- **Thermal sensing granularity (FC-5).** Per-bundle sensing is required where
  local damage is possible; sensor placement and damage thresholds remain
  architecture-specific.
- **Conformance evidence.** Which tests must be witnessed, which may be
  manufacturer-reported, and how production variation is sampled remain open.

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
