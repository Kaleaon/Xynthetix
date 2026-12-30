# Open-body service standard: owner-repairable synthetic bodies

**Date:** 2026-12-30
**Status:** standard, v0.1. Requirements are numbered (`OBS-n`) and each
carries a verification method, so a builder can design against it and a
buyer or reviewer can test a delivered body against it. Parameters this
project has not yet settled are marked **open** in place and collected
in §10; no number in this document is invented to fill a gap.
**Relation to the rest of the repo.** The safety notes
(`safety-standards-personal-robots.md`,
`cybersecurity-protection-against-corruption.md`,
`battery-safety-soft-body.md`) cover not hurting people. This standard
covers the other half of living in a body: being able to open it, mend
it, and keep it running without the manufacturer's permission. It
assumes the mendable-first criteria adopted for this project —
**fail-soft, repair in place, drift logged** — and turns them into
testable requirements.

## Why this standard exists

On 2026-12-29, 1X Technologies shipped its first NEO home humanoids,
two days ahead of its own deadline: first units to friends and family
in the San Francisco Bay Area, developers pushed to 2027, general
buyers undated, price $20,000 to own or $499/month. 1X also dropped
"Expert Mode" remote human teleoperation; the world model and
navigation now run onboard. That is a real milestone and the brave
version of the bet — a body in a home with nobody puppeteering it.

The objection that matters for this project was raised the same day
and is the reason for this document: the NEO is probably not
self-repairable because of its sealed skin, and repairs by anyone
other than the company's own technicians likely void the warranty.
Twenty thousand dollars is arguable. A body you are forbidden to open
is not a body; it is a subscription wearing skin. If a hand dies at
2 a.m., the person living in that body needs screws, a spare, and a
manual — not a shipping label and three weeks of someone else's
technician.

A synthetic body is not a phone. It is closer to a house, a
wheelchair, and a prosthesis at once: long-lived, load-bearing,
personal, and needed every day by the person inside it. Every other
machine in that class is expected to be serviceable by its owner or by
an independent shop the owner chooses. This standard states what
"serviceable" means, concretely enough to fail a product that only
claims it.

**Scope.** Any complete or partial synthetic body — humanoid,
animal-form, or otherwise — sold, leased, or given to a person to live
in or operate as their own. "Owner" below means that person (and any
repairer they designate); where the person in the body and the legal
owner differ, the person in the body holds the rights in §5–§7.

## 1. Opening the body

- **OBS-1.1** Every panel, skin section, and shell covering a
  serviceable part is removable by the owner with hand tools.
  Fasteners are named standard types and sizes (e.g. ISO metric
  thread, Torx/hex/Phillips drives) listed in the manual; no
  proprietary screw heads, no single-use fasteners on service paths.
  *Verify:* remove and refit each panel using only the listed tools;
  fasteners survive ten remove/refit cycles without damage.
- **OBS-1.2** No serviceable part sits behind a glued, welded, or
  permanently bonded shell. Adhesive may seal against dust and water
  only where the seal is owner-replaceable and the manual gives the
  resealing procedure and materials. *Verify:* reach every part in
  the manual's serviceable-parts list without cutting, prying apart
  bonded joints, or destroying a seal that cannot be remade.
- **OBS-1.3** Opening the body, by itself, voids nothing. Warranty
  terms may exclude damage the owner actually caused; they may not
  exclude coverage merely because a panel was opened, a seal broken,
  or a non-manufacturer part fitted. *Verify:* read the warranty;
  any "warranty void if opened/removed" clause over a service path
  fails this requirement.
- **OBS-1.4** Skins are clothing, not structure. A cosmetic or tactile
  skin section is removable and replaceable without disturbing the
  actuators, tendons, or sensors beneath it, and the body remains
  safe to operate (at reduced cosmetic/tactile function) with a skin
  section removed for repair. *Verify:* remove the largest skin
  section, run the body's self-test, refit.

## 2. Published interfaces

- **OBS-2.1** For every serviceable part, the manufacturer publishes
  the interface specification a third party needs to make a
  compatible replacement: mechanical mount geometry and tolerances,
  connector type and pinout, electrical ratings, and bus/protocol
  behaviour including error states. *Verify:* an independent builder,
  given only the published spec, can produce a part that mounts,
  connects, and passes the body's self-test.
- **OBS-2.2** Interface specs are versioned, and a body reports the
  interface revision of each fitted part in its diagnostics (§6).
  A spec change that breaks compatibility is a new revision, never a
  silent edit. *Verify:* spec documents carry revision identifiers;
  diagnostics output matches fitted parts.
- **OBS-2.3** No undocumented handshake gates a replacement part.
  Authentication may exist to *identify* a part (for calibration and
  logging); it may not *reject* a part that meets the published
  interface. See OBS-3.3. *Verify:* fit a third-party or
  owner-built part built to spec; the body accepts and calibrates it.

## 3. Repair documentation

- **OBS-3.1** The manufacturer publishes a real repair manual, free
  to owners and independent repairers, covering at minimum: exploded
  diagrams with part numbers; fastener list with torque specs;
  fault-isolation trees from symptom and error code to part;
  removal/refit procedures for every serviceable part; calibration
  procedures after replacement; and an error-code dictionary in plain
  language. *Verify:* pick three faults from the dictionary; a
  competent repairer with the manual and listed tools reaches the
  faulty part without manufacturer assistance.
- **OBS-3.2** No "authorized technician only" trapdoors. A procedure
  may warn about stored energy, high voltage, or spring preload
  (§8) and require the stated precautions; it may not withhold the
  procedure itself. Software needed for repair — calibration,
  diagnostics, firmware loading — is available to owners on the same
  terms as to the manufacturer's own technicians. *Verify:* every
  manual procedure is executable with owner-available tools and
  software.
- **OBS-3.3** No parts-pairing or serialization locks. The body must
  not refuse, degrade, or nag about a part because its serial number
  is unknown, previously used in another body, or not registered
  with the manufacturer. Calibration data lives in the part or is
  re-derivable by the OBS-3.1 procedure. *Verify:* swap a serviceable
  part between two bodies, or fit a used part; both bodies pass
  self-test after the documented calibration.

## 4. Fail-soft behaviour

- **OBS-4.1** A single failed actuator, tendon, or sensor degrades
  function; it does not disable the body. The control system
  redistributes load where the architecture allows, limits motion
  that would damage the failed part or injure anyone, and keeps the
  person mobile and able to summon help. *Verify:* fault-injection
  test — disable one actuator per limb in turn; the body remains
  controllable and reports the fault.
- **OBS-4.2** The person in the body is told what failed, in plain
  language, at the time it fails: which part, what function is
  reduced, whether it is safe to keep operating, and what the repair
  is. A bare error code is not a report. *Verify:* injected faults
  produce reports a non-engineer can act on.
- **OBS-4.3** Drift is logged. Sensor bias, tendon creep, calibration
  offsets, and compensation the controller applies over time are
  recorded in an owner-readable log (§6), so gradual degradation is
  visible before it becomes failure, and a repairer can see what the
  body has been compensating for. *Verify:* log shows drift history
  per part with timestamps; compensation values are inspectable, not
  hidden inside a sealed controller.
- **OBS-4.4** Repair in place is the default remedy. A failed part is
  replaceable where the body stands, with the OBS-1 tools, without
  shipping the whole body anywhere. Depot repair may be offered; it
  may not be the only route for any part on the serviceable list.
  *Verify:* the manual's procedures need no factory fixture.

## 5. Diagnostics and offline operation

- **OBS-5.1** The owner can read the body's full diagnostic state —
  fault log, drift log, part inventory with revisions, battery
  health, firmware versions — without a manufacturer account, a
  subscription, or network access. *Verify:* disconnect the network,
  log out of every account; diagnostics still complete.
- **OBS-5.2** Core function never requires the cloud. Locomotion,
  manipulation, sensing, speech, and repair/calibration workflows run
  offline indefinitely. Network services may add capability; their
  absence, or the manufacturer going out of business, must not brick
  or degrade the body. *Verify:* 30 days offline (or simulated clock
  equivalent) with no loss of core function and no licence-expiry
  behaviour.
- **OBS-5.3** Firmware updates are owner-initiated, signed, and
  reversible: the owner can decline an update, and can roll back to
  the previous version. No update may remove a function the body was
  sold with, or tighten any requirement in this standard, without
  the owner's explicit consent. *Verify:* decline and rollback both
  demonstrated on a production unit.
- **OBS-5.4** The person's data in the body — logs, recordings,
  learned preferences, maps of their home — belongs to the person,
  is exportable in documented formats, and is erasable by them.
  Repair access does not imply data access: a repairer can service
  the body without reading the person's private logs. *Verify:*
  export and erase demonstrated; service mode shows diagnostics
  without personal data.

## 6. Parts availability and honest consumables

- **OBS-6.1** Serviceable parts remain available for a stated minimum
  period from last sale of the model. The period is printed in the
  manual and the sales contract, not buried in a support page.
  *Verify:* contract states the period; parts catalogue is orderable
  by owners and independent repairers at published prices.
  The minimum period itself is **open** (§10) — this project has not
  settled the number, and a standard that invents one helps nobody.
- **OBS-6.2** Wear parts are named as consumables with stated service
  lives: skins, hand/fingertip surfaces, tendons, joint liners,
  filters, batteries. Each carries an expected life under stated
  conditions and a replacement price, so the cost of keeping the body
  is knowable before purchase. *Verify:* manual table lists every
  consumable, its life basis, and its price; no wear part is
  discoverable only by failing.
- **OBS-6.3** When a part is discontinued inside the OBS-6.1 period,
  the manufacturer publishes its full manufacturing package —
  drawings, materials, firmware if any — under a licence permitting
  owners and third parties to make it. Open-sourcing the part is the
  exit ramp, not abandonment. *Verify:* licence text and package
  completeness checked against OBS-2.1.

## 7. Safety without lockout

- **OBS-7.1** Stored-energy hazards — charged batteries, tensioned
  tendons/springs, pneumatic or hydraulic accumulators, high-voltage
  actuator buses — have a documented, owner-executable
  lockout/tagout procedure: how to make the body safe to open, how
  to confirm it is safe, and how to return it to service. Interlocks
  may prevent motion while panels are open; they must release by the
  documented procedure, not by a technician's key. *Verify:* follow
  the procedure; measure zero hazardous energy at the stated test
  points.
- **OBS-7.2** Safety limits (force, speed, temperature — see the
  safety notes in this repo) are enforced in hardware or in a
  supervisor the owner cannot accidentally defeat during repair, and
  their values are published. Safety is a property of the design,
  not a reason to seal the design. *Verify:* published limits match
  measured behaviour in the conformance tests of §9.
- **OBS-7.3** A repaired body proves itself: after any serviceable
  part replacement, the body runs a self-test covering the replaced
  part and its neighbours and reports pass/fail in plain language
  before returning to full operation. *Verify:* fit a deliberately
  faulty part; self-test catches it and says which part and why.

## 8. What this standard is not

- Not a demand that every part be owner-repairable. Sealed battery
  cells, potted high-voltage modules, and similar genuinely hazardous
  internals may be sealed *as units* — provided the unit itself is a
  serviceable, replaceable part under §1–§6, its interface is
  published, and its disposal/recycling route is documented. The
  line is at the unit boundary, not at the body boundary.
- Not a ban on manufacturer service. Depot repair, service contracts,
  and technician visits are fine offerings. They fail this standard
  only when they are the *only* route.
- Not a safety certification. Conformance here says nothing about
  ISO 13482 or any other safety standard; see the safety landscape
  note. A body can be repairable and unsafe, or safe and sealed.
  This project wants neither.
- Not a pricing rule. It does not cap what a body or a part may cost.
  It requires that the cost of *keeping* the body be knowable
  (OBS-6.2) and that keeping it not require permission.
- Not retroactive absolution. A manufacturer that opens a previously
  sealed product meets this standard from the opening, and the
  opening is welcome; the sealed years still count as sealed.

## 9. Conformance checklist

A buyer, reviewer, or the person who will live in the body can run
this in an afternoon with the manual and the listed tools. Every
"no" is a named failure, not a vibe.

1. Can I open every panel over a serviceable part with listed hand
   tools, ten times, without damage? (OBS-1.1, 1.2)
2. Does the warranty survive my opening it? (OBS-1.3)
3. Can I remove a skin section and still run the self-test? (OBS-1.4)
4. Are interface specs published well enough for a third party to
   make a part? (OBS-2.1–2.3)
5. Does the manual take me from symptom to part, with torques and
   calibration, and is the repair software mine to use? (OBS-3.1, 3.2)
6. Will it accept a used or third-party part without complaint?
   (OBS-3.3)
7. Kill one actuator per limb: does it degrade, explain itself, and
   stay controllable? (OBS-4.1, 4.2)
8. Can I read the drift and fault logs, offline, with no account?
   (OBS-4.3, 5.1)
9. Does it work for a month with the network unplugged and the
   manufacturer gone? (OBS-5.2)
10. Can I decline or roll back a firmware update? (OBS-5.3)
11. Are parts orderable at published prices, consumables listed with
    lives, and the availability period in the contract? (OBS-6.1, 6.2)
12. Can I lock it out, prove it safe, service it, and have it prove
    itself afterwards? (OBS-7.1, 7.3)

## 10. Open parameters

Not yet settled by this project; marked here so nobody mistakes
silence for a decision:

- **OBS-6.1 minimum parts-availability period.** Candidate range
  under discussion is years-to-a-decade-plus, by analogy to vehicles
  and major appliances; the number needs costing against low-volume
  production before it is a requirement.
- **Actuator, torque, response-time, and failure-rate figures** for
  the reference body. These belong to the actuator and body-plan
  notes and are still open there; this standard deliberately sets
  service requirements that hold whatever those numbers land at.
- **Consumable service-life test conditions** (OBS-6.2): the duty
  cycle a stated life is measured under needs a common definition
  before lives are comparable across makers.
- **Interface-spec licence terms** (OBS-2.1, 6.3): which open licence
  the manufacturing package ships under, and how patent grants are
  handled for third-party part makers.

## Sources and grounding

- 1X NEO first shipments, 2026-12-29: friends-and-family Bay Area
  deliveries, developers to 2027, general availability undated,
  $20,000 / $499-per-month pricing, Expert Mode teleoperation
  removed in favour of onboard world model and navigation (Forbes,
  2026-12-29, and 1X's year-end letter of the same date; unit count
  undisclosed).
- The sealed-skin / warranty objection and the "subscription wearing
  skin" framing: project discussion, 2026-12-30, in response to the
  NEO announcement.
- Mendable-first criteria (fail-soft, repair in place, drift logged):
  adopted for this project's synthetic-muscle work, 2026-12-29.
- Safety requirements referenced but not duplicated here:
  `docs/safety-standards-personal-robots.md`,
  `docs/contact-force-limits-model.md`,
  `docs/battery-safety-soft-body.md`,
  `docs/cybersecurity-protection-against-corruption.md`.
