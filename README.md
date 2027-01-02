# Xynthetix

Open-source engineering for synthetic bodies.

Xynthetix is the open hardware and software arm of Xynthetix LLC. We design
and build the machines, simulations, and tooling for braided synthetic tissue,
soft robotics, and everything on the road to real bodies.

Everything in this repository is open source and stays open source.

## Projects

- **Braiding machines** — maypole braider designs and an accurate braiding
  simulator, working toward Allonic-style 3D tissue braiding for synthetic
  soft tissue. (In progress.)
- **`.braid` spec + simulator** — an open design-to-braid file format and
  its reference simulator (`braid/`), with worked examples (`examples/`)
  and tests (`tests/`). Spec: [docs/braid-spec.md](docs/braid-spec.md).
  Run it: `python -m braid examples/tube-sleeve.braid.json`
  Geometry is evaluated at the yarn-centreline diameter and jammed
  specs are flagged, per the [validation](docs/braid-geometry-validation.md).
- **Roadmap** — the public company roadmap and phase exit criteria:
  [docs/company-roadmap.md](docs/company-roadmap.md).

## Docs

- [Company roadmap](docs/company-roadmap.md)
- [Artificial muscle landscape](docs/artificial-muscle-landscape.md) —
  sourced survey of DEA, McKibben, TCP, HASEL, SMA and motor/SEA
  actuation for full synthetic bodies, incl. the large-joint problem
- [DEA deep dive](docs/dea-deep-dive.md) — dielectric elastomer
  actuators in depth: geometries, materials, HV drive, lifetime, and
  the honest large-joint gap
- [The knee-extensor problem](docs/knee-extensor-problem.md) —
  which actuator classes can actually drive a 100 kg knee: sourced
  demand (110–200 Nm functional band, 46 mm moment arm), per-class
  worked counts — electric and McKibben pass, HASEL/DEA/SMA fail,
  TCP passes on paper and fails on thermodynamics
- [Knee-extensor model](docs/knee-extensor-model.md) — the same note
  as runnable code (`actuators/`): every worked count computed and
  regression-tested, plus four derived findings — the flexed 36.2 mm
  moment arm cuts the DMSP-40 margin 38% → 9%, measured mid-stroke
  derating makes the McKibben count two units not one, levering
  DEA/HASEL/SMA into a thigh multiplies force ×2.2–×6.0, and the
  4× AK10-9 baseline caps at a 106 kg body
- [TCP deep dive](docs/tcp-deep-dive.md) — twisted & coiled polymer
  (coiled nylon) in depth: fabrication (twist/coil/anneal, SLiP and
  hierarchical 2025–2026 methods), strain/force table, the ~1%
  efficiency and cooling-limited bandwidth quantified, drive and
  self-sensing, and the knee veto in numbers (18.5 kJ heat per
  extension) — fingers yes, knees no
- [HASEL deep dive](docs/hasel-deep-dive.md) — hydraulically amplified
  self-healing electrostatic actuators in depth: geometries and the
  force–stroke collapse that governs design (92–97% force loss across
  stroke in the 2026 hand), published performance per device, the open
  toolkit's fabrication process, kilovolt drive (polarity reversal, DC
  decay, catch-state holds), capacitive self-sensing limits, and the
  commercial reality check — a 160 N catalogue unit, no rated lifetime,
  no published price; hands/face/tail yes, knee no (280 catalogue units
  at optimistic force)
- [LT-PAM replication data sheet](docs/lt-pam-replication-data-sheet.md) —
  the open HardwareX 2026 McKibben build as a bench sheet: exact BOM
  and marginal-vs-first-build cost, characterised performance of the
  150 mm unit, and the sizing trap — 400 N is a tensile working
  limit, not generated force (≈130–190 N usable per unit by the
  ideal model), so a knee bundle is 30–40 long units and air supply,
  not muscle cost, is the scaling budget
- [Tendon drive at body scale](docs/tendon-drive.md) —
  cable materials as bought (UHMWPE, Vectran, aramid, stainless wire
  rope), creep and termination efficiency, routing friction as an
  exponential wrap-angle budget, proximal motor placement quantified
  (~42× swing-inertia saving in the worked case), and series
  elasticity — the cable alone is ~2,190 Nm/rad at the knee, several
  times stiffer than published humanoid leg springs, so deliberate
  softness must be added on purpose; worked elbow and knee sizing
- [Sensing & proprioception survey](docs/sensing-proprioception-survey.md) —
  tactile skins, textile/braided sensing, muscle self-sensing, and
  gaps found in our own sensor layer spec
- [Conductive yarn options for tactile sensing](docs/conductive-yarn-tactile-sensing.md) —
  silver-coated nylon vs stainless thread vs PEDOT:PSS yarns: resistance
  per metre, gauge factor and drift, wash behaviour (bleach kills silver),
  and a buying order for first tactile experiments
- [Sensor readout electronics](docs/sensor-readout-electronics.md) —
  how taxel signals get digitised: divider vs constant-current front ends,
  CDC survey, the mux that corrupts readings (4067: +35–120% error) vs the
  one that doesn't, scan-rate arithmetic, and costed BOMs — $17 vs $113 per
  256-taxel patch, ~$930 for a mixed 8,000-taxel body
- [Tendon force sensing](docs/tendon-force-sensing.md) —
  measuring tendon tension at finger (~50 N) and knee (~6 kN) scale:
  inline load cells vs series-elastic deflection vs FBG vs motor
  current, capstan friction and where the sensor sits, whole-body
  cost spread, and a per-scale recommendation
- [Tendon force sensing model](docs/tendon-force-sensing-model.md) —
  the same note as runnable code (`sensing/`): every computed number
  pinned by 29 tests, plus three derived findings — full scale must
  be sized at the sensor not the joint (a μ = 0.10 routing eats the
  knee sensor's whole headroom), a stationary tendon leaves joint
  tension uncertain by a factor of ~1.9 from a proximal reading
  alone, and friction identification only works under load
- [Joint position sensing](docs/joint-position-sensing.md) —
  measuring joint angle at every skeletal axis: magnetic vs inductive
  vs capacitive vs optical encoders from datasheets, why 14 bits is
  really ±0.7–1.2° uncalibrated, magnet placement as the dominant
  error, latency as an interface choice, and a costed 40-axis example
  ($96–120 of magnetic silicon vs $1,400–2,200 of capacitive modules)
- [IMU / vestibular sensing](docs/imu-vestibular-balance-sensing.md) —
  balance state estimation: capture-point latency budgets, MEMS IMU
  grades from datasheets, pelvis/feet/head placement, contact-aided
  invariant EKF vs simpler filters, and why calibration and contact
  correction matter more than navigation-grade bias stability
- [Thermal sensing for skin](docs/thermal-sensing-skin.md) —
  temperature sensing at two depths per heater zone: why 3 mm of
  silicone (~84 s lag, 0.8–2.3 K gradient) defeats any single
  sensor, pulsed-excitation NTCs as the field sensor, Pt1000 and
  ±0.1 °C digital ICs demoted to reference nodes, infrared
  rejected for control on emissivity arithmetic, and the fault
  checks the physics allows
- [Body plan research map](docs/body-plan-research-map.md) —
  subsystem decomposition, open questions, first experiments, and
  scaling for complete synthetic bodies
- [Skeleton materials comparison](docs/skeleton-materials-comparison.md) —
  printed polymers, carbon tube, aluminium, steel, titanium —
  stiffness/weight/cost/repairability with a worked femur example:
  metals tie on specific stiffness, carbon is 3.4× lighter, printed
  polymer cannot be a human-scale femur
- [Joint design survey](docs/joint-design-survey.md) —
  bearing joints vs printed ligament/compliant joints: the UTokyo
  Yoshimura TPU leg read in full, backdrivability as a reducer property,
  and a worked knee in three constructions — bearings carry the load,
  ligaments constrain it, bushings are a friction tax at knee scale
- [Scaling laws: body size](docs/scaling-laws-body-size.md) —
  how mass, torque and power scale from 1.4 m to 2.7 m bodies, checked
  against 12 real 2026 humanoids (m ∝ H^2.01, R² = 0.85) and the
  Oke et al. allometric paper read in full: the single-QDD-knee
  breakpoint lands at ~2.1 m by three independent routes, passive
  cooling fails for a warm-skinned body in the ~2.0–2.4 m band, and
  structure is not the wall — the joint housing is
- [Tendon-driven hands](docs/tendon-driven-hands.md) —
  open-source and commercial hand prior art (Yale OpenHand, LEAP,
  DASH, InMoov, ORCA, Shadow, iCub), DOF vs complexity against the
  Feix/Cutkosky grasp taxonomies, grasp-force data, tendon failure
  modes, and a worked 19 cm hand sizing: 10 N at the fingertip
  already needs ~113 N of tendon tension, human tip pinch needs
  394–540 N — and no open hand hardware is cleanly MIT-licensed
- [Spine and torso](docs/spine-and-torso.md) —
  articulated spine designs, compliance, and load paths with
  proximal motor mass: the waist at 100 kg scale is a hip-class
  ~200 Nm pitch joint (45° bow 116 Nm, bow + 10 kg carry
  185–196 Nm, matching Unitree's published ~220 Nm H1-2 waist
  rating), every working humanoid uses 1–3 waist DOF in a rigid
  torso while multi-vertebra spines remain research-only
  (Kenta's 40 spine muscles, Flexinoid's 2-motor tensegrity
  column at ~15 kg payload demo scale), a tendon routed 80 mm
  off the spine axis changes length ~63 mm over a 45° bend, and
  a chest battery costs ~48 mm of CoM height — Phase 1
  recommendation: rigid pelvis/chest, actuated pitch+yaw waist,
  passive lockable roll, heavy mass low
- [Head and face](docs/head-and-face.md) — expressive face
  mechanisms, eyes, jaw, and ears: the human demand signal is ~30
  muscle-based FACS action units, published expressive heads cluster
  at 15–36 channels, and measured recognition on Ameca collapses for
  anger (12.5%) and disgust (22.5%) while surprise reaches 65% —
  skin coupling, not channel count, binds; blinking is a fatigue
  spec (~5.3M cycles/year, no published eyelid actuator life);
  speech jaw and biting jaw are different machines (1 pitch DOF vs
  300 N-class); ears are 2 DOF/side of cheap expression on
  animal-form heads; worked reference-body sizing (head+neck 6.94 kg
  budget, neck pitch peak ~20 Nm, 28 actuated DOF above the
  shoulders) and a Phase 1 architecture with six bench experiments
- [Power & thermal budget](docs/power-thermal-budget.md) — heating a
  warm body, battery/runtime arithmetic, and cooling a soft insulated
  body, with a worked reference-body budget
- [Power & thermal budget model](docs/power-thermal-budget-model.md) —
  the same budget as runnable code (`thermal/`): every arithmetic
  result in the note recomputed from the same formulas and pinned by
  32 tests, incl. a correction — the first clo saves ~122 W, not the
  ~50–60 W the note's §1.4 phrases it as
- [Skin heater technology comparison](docs/skin-heater-technology-comparison.md) —
  printed PTC vs conductive nonwoven vs etched foil vs serpentine
  wire at the warm body's unusually low design flux (53–117 W/m²,
  where the gentlest catalogue heater is ~33× overpowered), a
  24-zone worked design, the stuck-on-under-a-blanket fault table,
  and a three-layer supervision architecture under a 41 °C
  hardware ceiling
- [Power distribution & charging interface](docs/power-distribution-charging.md) —
  bus voltage (48 V-class, maximum kept under the 60 V DC ES1/SELV
  boundary), wiring drop/loss/mass worked per gauge, conductors
  across flexing joints, rated connectors and hot-swap sequencing,
  and charging: USB-C EPR 240 W as opportunity charging, a docked
  360 W-class charger as primary, Qi2 rejected by arithmetic
- [Evaporative skin & the hot room](docs/evaporative-skin-hot-room.md) —
  sweating sized as a hidden, gated booster for warm rooms, not a
  damp touch skin: 50–200 W shortfall above 27 °C, 0.15 kg/h per
  100 W at the skin-temperature latent heat (correcting the budget
  note's boiling-point figure), flux margin vs Kengoro/Hochberg/
  hydrogel demos, the humidity bound, and drainable/no-aerosol
  water hygiene
- [Phase-change thermal buffer](docs/phase-change-thermal-buffer.md) —
  PCM sized as a thermal capacitor, not a radiator: ~2.6 kg installed
  of 35 °C-class material absorbs the 100 W hot-room shortfall for
  one hour and no more, recharge into a colder sink is the real
  specification, pure paraffin's 0.2 W/(m·K) forces thin packets or
  graphite composites, microencapsulated skin textile buffers about
  a minute at body scale and counts as touch-feel only, and
  kilograms of wax inside a soft body are a fuel load to engineer
- [Skin systems survey](docs/skin-systems-survey.md) — cast silicone
  vs 3D-printed elastomers, fur/hair attachment, and thickness vs
  tactile transparency, with a worked skin mass budget and the
  sensitivity-vs-thickness experiment still to run
- [Self-healing skin deep dive](docs/self-healing-skin-deep-dive.md) —
  six self-healing mechanisms with published numbers, the strength
  vs softness trade-off against Ecoflex/Dragon Skin baselines, robot
  demos that healed in service, what is actually buyable (nothing
  that is a skin), and five cheap bench experiments the literature
  leaves unanswered
- [Maypole braider prior art](docs/maypole-braider-prior-art.md) —
  survey of documented DIY / open braiding machines and the gaps
  Phase 1 fills
- [Allonic claims inventory](docs/allonic-claims-inventory.md) —
  every public technical claim by the closed 3D Tissue Braiding
  platform, dated and sourced, with a numbers audit
- [Open-source humanoid / body projects inventory](docs/open-source-humanoid-inventory.md) —
  25 open humanoid, hand, and simulation/control projects with
  licences read from their own files, activity status, what transfers
  to Xynthetix, and the closed platforms labelled as closed
- [Open-body service standard](docs/open-body-service-standard.md) —
  draft v0.8 for owner-repairable synthetic bodies as numbered,
  testable requirements with anti-circularity floors by body class,
  anchored rated continuous force/speed that percentage ceilings must
  use as denominators, unpadded price/mass denominators for a named
  reference configuration, a steady-state test floor shape, expiring
  provisional status, B3 maker-supply duty paired with the short
  degraded window, degraded ceilings paired with minimum
  safe-function floors published with their derivation models,
  supported safe states specified and tested without assuming a
  chair, level floor, or assisting wearer, safety-manoeuvre
  allowances capped per episode and per year and reported to the
  wearer, fault-episode
  anti-splitting and simultaneous-fault accounting,
  reference-configuration ageing with basket indexation, and escrow
  audit at deposit/revision/at least every two years:
  removable panels, skin, and armour with named standard fasteners
  and service-frequency cycle life; published interfaces and
  manufacturing packages; real repair manuals with no parts-pairing
  locks; fail-soft behaviour with plain-language, non-visual, and
  non-speech fault reports, physical-unit drift logging with a
  derating curve, capped degraded mode, and eight normative failure
  cases (bundle rupture, power loss, drift/stretch,
  connector/cable/fastener failure, thermal runaway and dead thermal
  sensors, stale calibration, armour damage, total sensor loss or
  false contact); offline diagnostics that expiry cannot defeat and
  owner-held recovery keys; ten-year parts/support floor with named,
  funded, periodically audited escrow and court-free release,
  royalty-free repair manufacture, patent non-assert, third-party
  spares, minimum spares-basket pricing with a plain buyer sentence
  stating basket percentage of body-only price, validity/indexation,
  and exclusions,
  consumable-life basis, wear inspection, and substitutes; S1–S3
  service classes with per-unit and aggregate S3 anti-gerrymandering
  mass/price fractions, routine-repair S3 crossing counts, and
  depot-only service rejected; lockout/tagout safety without
  technician-only trapdoors; witnessed/reproducible conformance
  evidence for the highest-risk failure cases with witness
  independence, support-period raw-data retention, bench sample
  floors with n=1 provisional only, timestamped pre-registration of
  criteria, trend-fit uncertainty judged against tolerance, gait
  duty-cycle evidence beside static ratings, ageing-state scope
  on every claim, exploratory shakedown before the claim sample with
  anomalies dispositioned and data excluded from claims, firmware and
  limit-table freeze across that sample, and destructive steps last or
  on designated sacrificial units; and a
  documentation-package and conformance checklist with unsettled
  parameters marked open
- [Reference-body service walkthrough](docs/reference-body-service-walkthrough.md) —
  paper exercise for the service standard: one invented B3 reference
  body with labelled invented numbers, FC-1–FC-8 walked case by case,
  spares-basket and aggregate S3 arithmetic checked, degraded
  ceiling tested against invented safe-function floors, and a
  thirteen-item requirement-collision table feeding fixes back into
  v0.8; not hardware or compliance evidence
- [Knee-bundle bench protocol](docs/knee-bundle-bench-protocol.md) —
  draft v0.8 method for measuring one subsystem's thermal behaviour,
  gait duty cycle, ageing/cycle state, and drift against the service
  standard: operational sequence of exploratory shakedown unit with
  anomaly report, disposition, timestamped pre-registration, then the
  claim-bearing sample under a frozen firmware/limit configuration with
  destructive steps last or sacrificial; test-article definition with
  sample floor/selection, instrumentation and fixture
  requirements with trend-fit uncertainty rules, thermal sequence
  (steady-state hold, derating curve, per-bundle/shared sensing,
  dead-sensor injection, neighbour heating after load shedding, gait
  profile, ageing leg), drift sequence (reference contacts, known
  offsets, uncertainty, owner recalibration, distrusted contacts),
  data-sheet template, calculations with worst-unit reporting, an
  invented-numbers-only worked example, and prioritised open
  calibration questions; no measured data yet
- [Safety standards landscape for personal robots](docs/safety-standards-personal-robots.md) —
  ISO 13482 (2014 and the edition 2 now under publication), the ISO 10218
  family's contact-force numbers, test methods, UL 3300, and the EU
  Machinery Regulation, with the Xynthetix-specific hazards and a
  design-in-now list — a research note, not a compliance claim
- [Safety standards status check 2026-12-19](docs/safety-standards-status-2026-12-19.md) —
  dated update to the safety landscape: the EU Machinery Regulation
  harmonised-standards list adopted 16 Dec 2026 (OJ 31 Dec, with
  corruption/self-evolving-control restrictions on the robot
  standards), ISO 13482 edition 2 still under publication with the
  person-carrier question open, ISO/CD 25785-1 explicitly
  industrial-only, and the AI Act high-risk dates
- [EU Machinery standards list — OJ verification 2027-01-02](docs/eu-machinery-standards-list-2027-01-02.md) —
  Decision (EU) 2026/2813 as published 31 Dec 2026 and applying
  20 Jan 2027: 793 references, 553 restricted (388 excluding
  protection against corruption), the robot rows and their
  restrictions, EN ISO 13482:2014 cited while edition 2 stays
  under publication, and the technical-file shape that forces
- [Cybersecurity as a safety function](docs/cybersecurity-protection-against-corruption.md) —
  protection against corruption for a synthetic body: EN 50742:2026
  scope/method (closing the Dec 19 gap), Machinery Regulation Annex III
  1.1.9/1.2.1, the Cyber Resilience Act, ISO 10218-1:2025 threat
  assessment, the 2025–2026 robot exploit record (UniPwn, G1 telemetry,
  unauthenticated DDS), a worked SRSL table, and twelve design rules
- [Contact force limits model](docs/contact-force-limits-model.md) —
  the safety note's §4 as runnable code (`safety/`): the 29-location
  force/pressure table and the transient speed model pinned by 33
  tests, plus four derived findings — padding past ~1.3 cm² buys
  nothing under the table, robot mass costs speed only where the
  person is heavy (and every region has a floor), resting weight
  busts quasi-static limits at zero speed, and soft padding trades
  speed for compression travel
- [Battery safety for a human-scale soft body](docs/battery-safety-soft-body.md) —
  which battery standards actually cover a ~2.3 kWh pack inside a
  personal robot (none, cleanly — IEC 62619 / UL 2271 by analogy,
  UN 38.3 for transport, EU industrial-battery law by mass),
  thermal-runaway gas/heat numbers worked for the reference pack,
  why LFP is the defensible chemistry despite the kilograms, and
  the segregation, venting, BMS, and no-contact-charging rules
- [Braid geometry validation](docs/braid-geometry-validation.md) —
  simulator predictions checked against published maypole geometry
  relations, with worked numbers and flagged corrections
- [Yarn shortlist for first sleeves](docs/yarn-shortlist-first-sleeves.md) —
  PET, nylon 6,6, UHMWPE, aramid and Vectran compared from datasheets
  for braided sleeves and tendons, with worked break forces, a buying
  order, and the handling traps for each fibre
- [Carrier schedule design](docs/carrier-schedule-design.md) — can the
  simulator emit a machine-ready carrier / take-up schedule? A versioned
  JSON schedule format with a worked three-segment example, ten emitter
  validation rules, and the machine-profile gaps it must not invent;
  implemented 2026-12-23 as `braid/schedule.py` with machine profiles in
  `machines/`, a golden example schedule, and V1–V10 enforced before any
  file is written (`python -m braid.schedule <spec> <profile>
  --segment LENGTH:ANGLE[:PURPOSE] ...`)
- [McKibben braid sleeve deep dive](docs/mckibben-braid-sleeve-deep-dive.md) —
  braid-angle mechanics of the pneumatic muscle sleeve: the Chou &
  Hannaford model inverted against Festo's headline forces (implied
  25° rest angle, confirmed by a 2026 characterisation), why the
  headline force is not the working force at mid-stroke, fibre load
  sharing, bladder–sleeve friction and failure modes, and a worked
  knee-scale sleeve spec
- [Triaxial braid and axial inlay yarns](docs/triaxial-axial-inlay.md) —
  the third (0°) yarn system the `.braid` spec defers to v1: measured
  axial stiffness/strength gains in composite, dry tubular and flat
  braid, the efficiency and geometry-locking costs, why axial yarns
  are vetoed in a contracting McKibben sleeve, machine implications,
  and the spec fields v1 should carry
- [Braid termination and end finishing](docs/braid-termination-end-finishing.md) —
  finishing vs termination kept apart: whipping/seizing/lock-stitching and
  heat-shrink carry no load, splices retain ~90% where knots retain
  30–50%, clamp pressure and potted-socket shear worked at the 4,348 N
  knee reference, UHMWPE's poor resin bond, capstan wraps for adjustable
  ends, five bench pull-out tests, and the `.braid` v1 termination fields
- arXiv sweep, November 2026 — recent-literature updates tied back to
  the docs above: [materials](docs/arxiv-materials-update-2026-11.md),
  [actuators](docs/arxiv-actuators-update-2026-11.md),
  [body design](docs/arxiv-body-design-update-2026-11.md),
  [sensing](docs/arxiv-sensing-update-2026-11.md),
  [control & compute](docs/arxiv-control-update-2026-11.md)
- [`.braid` specification v0](docs/braid-spec.md)
- [braidpy evaluation](docs/braidpy-evaluation.md) — prior art for
  horn-gear machine modelling, and our adoption decision
- [Braided mesh integration](docs/braided-mesh-integration.md) — tendons,
  tactile sensing, embedded systems
- [Sensor layer spec](docs/sensor-layer-spec.md) — low-voltage tactile +
  thermal sensing

## License

MIT. See [LICENSE](LICENSE).

## Contributing

Issues and pull requests are welcome. Keep it open, keep it kind.
