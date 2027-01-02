# Xynthetix — Research Queue & Log

**Started:** 2026-11-23, at Joe's direction: research daily, add to this
repo daily. One substantive, sourced addition per day — a doc, a spec
extension, a simulator improvement with tests, or a worked example.
No filler, no personal information, everything here stays open source.

**Scope (expanded 2026-11-23, Joe's correction):** the whole synthetic
body programme, not just braiding. Braiding is one workstream among
many. The destination is complete synthetic bodies; every workstream
below feeds that destination:

1. **Artificial muscles** — dielectric elastomer actuators (DEA),
   McKibben / pneumatic, twisted & coiled polymer (TCP), HASEL and
   other electrohydraulic actuators, shape-memory alloy/polymer,
   hydraulic & series-elastic actuation, tendon drive systems.
2. **The 3D body plan** — skeleton and joint design, body proportions
   and scaling across sizes, hands/feet, spine, head and face
   mechanisms, tails and non-human morphologies, structural materials,
   weight budgets, CAD / simulation tooling for body design.
3. **Braiding & woven tissue** — maypole braiders, the `.braid` spec
   and simulator, braided sleeves / tendons / actuators, materials.
4. **Skin & surface** — silicone and elastomer skins, fur and hair
   systems, surface temperature (warm-to-touch bodies), self-healing
   and repairable surfaces, dermal displays.
5. **Power & thermal** — batteries and energy density, runtime
   budgets, heating to body temperature, cooling under load,
   charging, power distribution in a soft body.
6. **Sensing & proprioception** — tactile sensing, joint position and
   force sensing, thermal sensing, sensor skins, readout electronics.
7. **Control & compute** — tendon/muscle control, ROS 2, embedded
   compute for bodies, learned control / foundation models for
   humanoid robots, simulation (MuJoCo, Isaac, etc.).
8. **Landscape & safety** — competitors and prior art (technical,
   public facts only), standards, safety testing, open-source
   projects to learn from or interoperate with. No financial or
   partnership planning in this public repo.

## How a daily run works

1. Check disk first: keep at least 55 GB free on the VM. Research is
   text/code only — no large downloads.
2. Take today's workstream from the rotation below and the top
   unchecked backlog item in that workstream (or note why it is
   blocked and take the next one).
3. Research from primary sources where possible (papers, vendor docs,
   upstream repos, standards). Cite every factual claim with a URL.
4. Add ONE substantive file/change under `docs/`, `braid/`,
   `examples/`, or `tests/`. Update this log.
5. If code changed, run `python -m pytest tests/ -q` (or the stdlib
   test runner) and record the result in the log entry.
6. Commit locally with a clear message. Push to
   `github.com/Kaleaon/Xynthetix` with the workspace's incremental
   Git Database API pusher; if a push cannot land, say so in the log
   entry — never claim a push that did not verify.

## Weekly rotation

- **Mon — Artificial muscles:** DEA first (the programme is
  DEA-forward), then the wider actuator landscape in turn.
- **Tue — 3D body plan:** skeleton, joints, proportions, morphology.
- **Wed — Braiding & woven tissue:** braider hardware, pipeline,
  braided actuators, yarns and fibres.
- **Thu — Skin, power & thermal:** surfaces, warmth, batteries,
  runtime, cooling — the body as a physical system.
- **Fri — Sensing & control:** tactile/proprioception, readout,
  tendon/muscle control, compute, learned control.
- **Sat — Landscape & safety:** competitors, prior art, standards,
  open-source projects (technical, public facts only).
- **Sun — Build & verify:** code, simulator, CAD/tooling notes,
  validation of earlier claims against new sources, queue grooming.
  Rotate the workstream Sunday serves, in the order above.

## Backlog

### Artificial muscles
- [x] Artificial muscle landscape survey: DEA, McKibben, TCP,
      HASEL/electrohydraulic, SMA, hydraulic — force, strain, voltage/
      pressure, bandwidth, cycle life, cost, maturity, all sourced.
      → `docs/artificial-muscle-landscape.md` (2026-11-23).
- [x] DEA deep dive: stack/roll geometries, dielectric materials,
      drive voltages and electronics, failure modes, published force
      at human-muscle scale; what a replaceable DEA cartridge implies.
      → `docs/dea-deep-dive.md` (2026-11-23).
- [x] Knee-extensor problem: what actuator classes can actually
      deliver large-joint torque at 100 kg body scale — sourced
      numbers, not vibes.
      → `docs/knee-extensor-problem.md` (2026-11-30).
- [x] TCP / coiled nylon: fabrication, strain/force data, thermal
      efficiency and cooling limits.
      → `docs/tcp-deep-dive.md` (2026-12-07).
- [x] HASEL actuators: published performance, drive electronics,
      self-sensing claims, replicability.
      → `docs/hasel-deep-dive.md` (2026-12-14).
- [x] Tendon drive: cable materials (UHMWPE etc.), routing friction,
      motor placement (proximal mass strategy), series elasticity.
      → `docs/tendon-drive.md` (2026-12-21).
- [x] LT-PAM (HardwareX 2026) replication data sheet: pressures,
      contraction, force, materials, cost — sourced.
      → `docs/lt-pam-replication-data-sheet.md` (2026-12-28).

### 3D body plan
- [x] Synthetic body plan map: subsystems, interfaces, and the open
      questions per subsystem — the research map for this whole queue.
      → `docs/body-plan-research-map.md` (2026-11-23).
- [x] Skeleton materials comparison: printed polymers, carbon tube,
      aluminium, composites — stiffness/weight/cost/repairability.
      → `docs/skeleton-materials-comparison.md` (2026-11-24).
- [x] Joint design survey: bearing joints vs ligament/printed
      compliant joints (incl. the UTokyo Yoshimura TPU work), range
      of motion, backdrivability, wear.
      → `docs/joint-design-survey.md` (2026-12-01).
- [x] Scaling laws: how mass, torque, and power scale from ~1.4 m to
      ~2.7 m bodies; where designs break.
      → `docs/scaling-laws-body-size.md` (2026-12-08).
- [x] Hands: tendon-driven hand prior art (open-source hands),
      DOF vs complexity, grasp data.
      → `docs/tendon-driven-hands.md` (2026-12-15).
- [x] Spine & torso: articulated spine designs, compliance, load
      paths with proximal motor mass.
      → `docs/spine-and-torso.md` (2026-12-22).
- [x] Head & face: expressive face mechanisms, eyes, jaw, ears —
      actuation options and published builds.
      → `docs/head-and-face.md` (2026-12-29).
- [ ] Tails & extra morphologies: active tail actuation, balance
      role, structural attachment.

### Braiding & woven tissue
- [x] Survey of documented DIY / open maypole braiders: carrier
      counts, track/horn-gear designs, BOMs, what is actually replicable.
      → `docs/maypole-braider-prior-art.md` (2026-11-23).
- [x] Braid angle geometry check: simulator predictions vs published
      maypole geometry relations, with worked numbers.
      → `docs/braid-geometry-validation.md` (2026-11-23).
- [x] Yarn shortlist for first sleeves: PET, nylon, UHMWPE, aramid —
      friction / abrasion / elasticity comparison from datasheets.
      → `docs/yarn-shortlist-first-sleeves.md` (2026-11-25).
- [x] Carrier schedule output: can the simulator emit a machine-ready
      carrier / take-up schedule? Design note first, code second.
      → `docs/carrier-schedule-design.md` (2026-12-02).
- [x] McKibben braid sleeve deep dive: braid-angle mechanics, fibre
      load sharing, bladder–sleeve friction, failure modes, and a
      worked knee-scale sleeve spec.
      → `docs/mckibben-braid-sleeve-deep-dive.md` (2026-12-09).
- [x] Triaxial braid & axial inlay yarns: measured axial gains in
      composite / dry tubular / flat braid, efficiency and
      geometry-locking costs, the McKibben veto, machine changes,
      and the `.braid` v1 fields.
      → `docs/triaxial-axial-inlay.md` (2026-12-16).
- [x] Carrier schedule emitter (code stage of the 2026-12-02 design
      note, steps 1–5): `braid/schedule.py` helpers, machine profiles,
      V1–V10 validator, CLI, golden example schedule.
      → `braid/schedule.py`, `machines/diy-8gear-ring.json`,
      `examples/round-yarn-tube-sleeve.schedule.json` (2026-12-23).
- [x] Braid termination & end finishing: how sleeve/tendon ends are
      cut, whipped, spliced, or potted without unravelling — measured
      pull-out data and what the `.braid` spec should carry.
      → `docs/braid-termination-end-finishing.md` (2026-12-30).

### Skin, power & thermal
- [x] Skin systems survey: silicone casting, 3D-printed elastomers,
      fur/hair attachment, thickness vs tactile transparency.
      → `docs/skin-systems-survey.md` (2026-11-26).
- [x] Warm body budget: heating a human-scale surface to 35–37 °C —
      published power numbers, insulation strategies, control.
      → `docs/power-thermal-budget.md` (2026-11-23).
- [x] Battery survey for bodies: cell energy density, safe placement
      in a soft body, hot-swap / split battery architectures, runtime
      estimates at realistic loads.
      → `docs/power-thermal-budget.md` (2026-11-23).
- [x] Cooling actuators & electronics in an insulated soft body.
      → `docs/power-thermal-budget.md` (2026-11-23).
- [x] Self-healing skin deep dive: mechanisms (H-bonding, DA,
      disulfide, boroxine, metal–ligand, vitrimer) with published
      numbers, trade-off vs Ecoflex/Dragon Skin, robot demos,
      commercial availability, and the unanswered bench experiments.
      → `docs/self-healing-skin-deep-dive.md` (2026-12-03).
- [x] Skin heater technology comparison: printed PTC vs conductive
      nonwoven vs etched foil vs serpentine wire at the warm body's
      design flux, zoned design, stuck-on fault analysis, and
      supervision architecture under a long-contact burn ceiling.
      → `docs/skin-heater-technology-comparison.md` (2026-12-10).
- [x] Power distribution & charging interface: bus voltage under the
      60 V DC boundary, wiring worked per gauge, flexing-joint
      conductors, rated connectors + hot-swap sequencing, USB-C EPR
      vs docked charger vs Qi2 charge times; fills battery-safety
      gap G10.
      → `docs/power-distribution-charging.md` (2026-12-17).
- [x] Evaporative skin & hot-room operation: reservoir sizing,
      hidden-panel vs damp-skin placement, gating, humidity bound,
      water hygiene — closes the power-thermal budget §5 question.
      → `docs/evaporative-skin-hot-room.md` (2026-12-24).
- [x] Phase-change thermal buffer: PCM torso bank vs hotspot pads
      vs microencapsulated skin textile, installed-enthalpy
      derating, conductivity wall, recharge specification, fuel
      load — fills the no-PCM gap flagged in the materials update.
      → `docs/phase-change-thermal-buffer.md` (2026-12-31).

### Sensing & control
- [x] Conductive yarn options for tactile sensing: resistance per
      metre, wash / flex behaviour, sourcing.
      → `docs/conductive-yarn-tactile-sensing.md` (2026-11-27).
- [x] Sensor layer: readout electronics options (voltage divider vs
      constant-current, multiplexing) costed from public listings.
      → `docs/sensor-readout-electronics.md` (2026-12-04).
- [x] Proprioception options: encoders, stretch sensors, muscle
      self-sensing (DEA/HASEL capacitance), fusion approaches.
      → `docs/sensing-proprioception-survey.md` (2026-11-23).
- [x] Learned control for tendon-driven bodies: sim-to-real state of
      the art, MuJoCo/Isaac tooling, open datasets.
      → `docs/arxiv-control-update-2026-11.md` (2026-11-28).
- [x] Tendon force sensing: inline load cells vs series-elastic
      deflection vs FBG vs motor-current estimation, worked at finger
      (~50 N) and knee (~6 kN) scale; closes proprioception-survey
      gap G4.
      → `docs/tendon-force-sensing.md` (2026-12-11).
- [x] Joint position sensing: magnetic vs inductive vs capacitive vs
      optical encoders from datasheets — INL vs bits, magnet-placement
      error physics, latency by interface, power-on absolute, finger
      packaging, costed 40-axis example.
      → `docs/joint-position-sensing.md` (2026-12-18).
- [x] IMU / vestibular sensing & balance state estimation: capture-
      point latency budgets, MEMS grades from datasheets, placement,
      contact-aided estimation, costed pelvis/feet/head set.
      → `docs/imu-vestibular-balance-sensing.md` (2026-12-25).
- [x] Thermal sensing for skin: two-depth NTC pairs per heater
      zone, pulsed excitation, Pt1000/digital-IC reference roles,
      infrared emissivity veto, fault detection and calibration.
      → `docs/thermal-sensing-skin.md` (2027-01-01).

### Landscape & safety
- [x] Allonic 3D Tissue Braiding: public technical claims inventory,
      dated and sourced, no speculation presented as fact.
      → `docs/allonic-claims-inventory.md` (2026-11-23).
- [x] Open-source humanoid / body projects inventory: what exists,
      licences, what to interoperate with.
      → `docs/open-source-humanoid-inventory.md` (2026-11-28).
- [x] Safety standards landscape for personal robots: ISO 13482 and
      neighbours, what they require, testing approaches.
      → `docs/safety-standards-personal-robots.md` (2026-12-05).
- [x] Battery safety for a human-scale soft body: which pack
      standards apply by scope vs by analogy, thermal-runaway
      physics at the 2.35 kWh reference scale, chemistry choice,
      segregation/venting/BMS architecture, charging rules.
      → `docs/battery-safety-soft-body.md` (2026-12-12).
- [x] Safety standards status check: ISO 13482 ed.2 / ISO 25785-1 /
      ISO 12100 revision stages, EU harmonised-standards citations
      under the Machinery Regulation, UL 3300 — closing gaps
      G2/G3/G5/G11 of the Dec 5 landscape note.
      → `docs/safety-standards-status-2026-12-19.md` (2026-12-19).
- [x] Cybersecurity / protection against corruption: EN 50742:2026
      scope and method, Machinery Regulation 1.1.9/1.2.1, CRA,
      robot exploit record, SRSL assignment, design rules.
      → `docs/cybersecurity-protection-against-corruption.md`
      (2026-12-26).
- [x] Open-body service standard: owner/independent repair as
      numbered, testable requirements — anti-circularity floors,
      anchored rated force/speed, access, interfaces, manufacturing
      packages, manuals, legible fail-soft faults, capped degraded
      mode paired with safe-function floors, fault-episode
      anti-splitting, simultaneous-fault accounting, offline
      diagnostics/recovery, parts
      escrow/licence/wear, hazard controls, per-unit and aggregate
      anti-gerrymandered service classes, documentation package,
      conformance evidence, and eight normative failure cases with
      acceptance tests.
      → `docs/open-body-service-standard.md` (2026-12-30, v0.8),
      with paper reference-body walkthrough
      `docs/reference-body-service-walkthrough.md` and knee-bundle
      bench protocol `docs/knee-bundle-bench-protocol.md`.

- [x] EU Machinery Regulation harmonised-standards list, OJ
      verification: Decision (EU) 2026/2813 as published
      31 Dec 2026, robot-row restrictions, ISO 13482 ed.2 still
      uncited — closing the Dec 19 note's final-OJ-text gap.
      → `docs/eu-machinery-standards-list-2027-01-02.md`
      (2027-01-02).

## Log

- **2026-11-23 (Mon)** — Queue created; first run started:
  DIY / open maypole braider prior-art survey.
- **2026-11-23 (Mon)** — Added `docs/maypole-braider-prior-art.md`:
  survey of 5 documented DIY builds (Fraens 12-carrier, kmatch98,
  Caitlyn B OpenSCAD, Nico71 LEGO, one video-only build) plus
  industrial/academic design parameters (4-slot horn gears, 1F1E
  occupancy, tension data), replicability table, Phase 1 gap list,
  and a 3-architecture shortlist. 15 sources, all opened and cited.
  Headline finding: the only complete desktop design is paid /
  personal-use licensed; no openly licensed complete braider exists.
- **2026-11-23 (Mon, scope correction)** — Joe: the queue was too
  braider-narrow. Scope expanded to the full body programme —
  artificial muscles, the 3D body plan, skin/power/thermal, sensing
  & control, landscape — rotation and backlog rewritten. Artificial
  muscle landscape survey started the same day.
- **2026-11-23 (Mon)** — Added `docs/artificial-muscle-landscape.md`:
  artificial muscle landscape survey covering DEA (deepest: stack,
  roll, cone, DEMES geometries, drive/self-sensing, lifetime
  evidence), McKibben pneumatic + hydraulic, TCP, HASEL/Peano-HASEL,
  SMA, and the motor/SEA/tendon baseline, with a sourced comparison
  table, a knee-extensor load case (~kN tendon force at 100 kg
  scale), a scale map, failure/lifetime summary, and Xynthetix
  implications. 32 sources cited, all opened/read.
- **2026-11-23 (Mon, batch)** — Added `docs/power-thermal-budget.md`:
  heating physics for a 35–37 °C body (bare skin ~222 W loss at 21 °C
  ambient; ~1 clo of cover cuts it to ~101 W), battery landscape
  (261 Wh/kg cells → 180 Wh/kg pack planning figure; G1 hot-swap vs
  Figure integrated architectures), cooling limits (~104 W max passive
  rejection at 30 °C ambient), and a worked reference-body budget
  (~235 W average, ~7.7 h on a 2.25 kWh pack). 19 sources.
- **2026-11-23 (Mon, batch)** — Added `docs/body-plan-research-map.md`:
  13-subsystem decomposition with interfaces, 3–4 open questions and a
  first measurable experiment per subsystem, scaling analysis (joint
  torque ×7.2 empirical to ×13.9 isometric from 1.4 m → 2.7 m — one
  architecture cannot span the range), and a fill-in weight/power
  budget template with closure checks. 36 sources.
- **2026-11-23 (Mon, batch)** — Added `docs/dea-deep-dive.md`:
  DEA geometries, dielectric/electrode materials, HV drive, lifetime.
  Key gap: benchmarked devices deliver 10–32 N (largest found 66 N);
  a 100 kg stair-climbing knee needs ~250 cm² of DEA at best measured
  stack stress — not a prime mover today. Electrode process, not
  dielectric, is the lifetime lever (<10⁵ vs >10⁷ cycles). 34 sources.
- **2026-11-23 (Mon, batch)** — Added
  `docs/sensing-proprioception-survey.md`: tactile technologies,
  textile/braided sensor skins, muscle self-sensing. Our sensor spec's
  architecture matches the field consensus (iCub uses the same CDC
  part), but five gaps flagged (G1–G5), incl. textile tactile lifetimes
  of 10⁴–10⁵ cycles vs ≥3M for FSR film, and DEA/HASEL self-sensing
  missing from the spec. 24 sources.
- **2026-11-23 (Mon, batch)** — Added
  `docs/braid-geometry-validation.md`: simulator formulas are exact
  matches to published relations across all examples and sweeps.
  Main flag is a convention, not an error: relations should be
  evaluated at D + yarn thickness (standards use D + 2d); on the
  finger example that shifts angle +5.2° and picks −25%. Also: silent
  jamming cap should report uncapped coverage + D_min. 14 sources.
- **2026-11-23 (Mon, batch)** — Added
  `docs/allonic-claims-inventory.md`: 10 platform, 6 materials, and 4
  robot/body claims, each dated and sourced, plus 8 third-party
  amplifications Allonic itself does not claim (incl. "patented" and
  "OpenAI-backed" — no patent filing was locatable). Speed/cost claims
  shift between sources with no published test data. 19 sources.
- **2026-11-24 (Tue)** — Added
  `docs/skeleton-materials-comparison.md`: printed polymers, carbon
  tube, aluminium, steel, titanium compared on stiffness, weight,
  cost, fatigue/creep, and repairability, with a worked femur link
  at equal bending stiffness (450 mm, 30 mm OD). Headline findings:
  all three metals land at ~187 g — specific stiffness is
  25.5–25.7 GPa per g/cm³ for aluminium, steel, and titanium alike,
  so metal choice is about strength/fatigue/cost, never stiffness
  per weight; pultruded carbon tube is 54 g (3.4× lighter) but
  transverse modulus is only 8.7 GPa; printed polymer needs a
  51–62 mm solid rod weighing 1.1–1.35 kg and still cannot be a
  human-proportioned femur — it belongs in housings and covers,
  not primary load paths. Cost flips the ranking: aluminium femur
  ~$2–$12, carbon ~$8–$10, a solid Onyx femur ~$270 of filament
  alone. Recommendation: aluminium joint blocks + carbon spars +
  printed PA12/Onyx covers. 31 sources cited, all opened/read.
  No code changed; no tests to run.
- **2026-11-25 (Wed)** — Added
  `docs/yarn-shortlist-first-sleeves.md`: PET, nylon 6,6, UHMWPE
  (Dyneema SK78 / Spectra S-900), aramid (Kevlar 49), and Vectran HT
  compared from manufacturer datasheets on tenacity, modulus,
  elongation, density, melt temperature, moisture, creep, abrasion,
  flex fatigue, and friction, with worked break forces and yarn
  diameters at braiding linear densities and a 16-carrier sleeve
  load estimate (SK78 sleeve ≈6,400–7,900 N axial at the 65–80%
  braid derating vs ≈1,100–1,400 N for PET HT). Headline findings:
  PET is the learning yarn; SK78 is the load yarn but its μ ≈ 0.05
  fibre–fibre friction makes knots slip and braids walk, and it
  melts at 147 °C; aramid is disqualified as a flexing sleeve yarn
  (poor bending fatigue, fibrillation, poor abrasion); Vectran is
  the dimensional-stability yarn (creep ~5× less than Kevlar per
  NASA testing, <0.1% moisture). Buying order: PET → nylon →
  SK78 → Vectran → Kevlar only on a named heat/cut need. 17 sources
  cited, all opened/read. No code changed; tests run anyway:
  `python -m unittest discover -s tests` — 14 tests, OK.
- **2026-11-26 (Thu)** — Added
  `docs/skin-systems-survey.md`: cast silicone (Ecoflex 00-30 vs
  Dragon Skin 10–20, zoned soft/durable), 3D-printed elastomers
  (FDM TPU too hard, Agilus30 and Formlabs Silicone 40A as the
  closest printed analogues — still far below cast silicone on
  elongation/tear), fur/hair attachment (fursuit sewing most
  repairable, flocking least, hair punching durable but slow),
  and thickness vs tactile transparency (GelSight <2.5 mm,
  LuxTac 3.5 mm resolving 104 mN; no parametric
  sensitivity-vs-thickness study exists — flagged as the cheap
  decisive experiment to run). Self-healing is lab-only (Bao 2012,
  Terryn 2017, Menasce 2023) with no buyable product; open-source
  skins LuxTac and Digit 360 are both non-commercial licences.
  Headline findings: a 2–3 mm skin costs 4–6 kg on the 1.9 m²
  reference body, and fur must be a removable layer calibrated
  through, not before attachment. 24 sources opened/read (by the
  research subagent via curl — parent browser tools E2BIG-blocked
  this session). 10 gaps logged, incl. silicone $/kg and Wacker/
  Shin-Etsu grades unverified. No code changed; no tests to run.
  README linked. Push verified: remote main
  927909b040578c7c60c93820ba7ea61b4a6042b0, message/date match.
- **2026-11-27 (Fri)** — Added
  `docs/conductive-yarn-tactile-sensing.md`: silver-coated nylon,
  stainless steel thread, PEDOT:PSS-coated yarns, and carbon/copper
  options compared from manufacturer listings and published
  yarn-level sensor data. Headline findings: silver-coated nylon is
  the sensing yarn (300–1,500 Ω/m, gauge factors 5–22 over 4–12%
  strain) and stainless thread is the wiring yarn (33–92 Ω/m,
  washable, non-oxidising, but cannot sense); resistance across
  buyable yarns spans ~30 Ω/m to ~250 kΩ/m, so yarn choice is a
  readout choice; drift (19–64% over ten cycles) and bleach in
  washing (silver 18% → 1.1% surface, past 10 MΩ after 30 cycles)
  are the real limits, not sensitivity. Buying order: Adafruit
  stainless 640/641 for wiring, Adafruit 1088 fibre for a first
  contact-sensor experiment, then quote Shieldex HCB / Madeira HC 40
  for sensing. 8 gaps logged (G1–G8), incl. no public Ω/m for
  Bekinox/Shieldex 235/36/Syscom and no braid-abrasion data for
  conductive yarns. 24 sources cited, all opened/read (research via
  curl — browser tools E2BIG-blocked this session; Semantic Scholar
  / OpenAlex / Crossref APIs 429 through the proxy, papers found via
  PubMed E-utilities and read in full on PMC). No code changed; no
  tests to run. README linked. Push verified: remote main
  55965157922ba79174616d1cc1f8f0f6558d6d03, message/date match.
- **2026-11-28 (Sat)** — Added
  `docs/open-source-humanoid-inventory.md`: 25 open humanoid, hand,
  and simulation/control projects (Poppy, iCub, Reachy 2/Mini,
  Berkeley Humanoid Lite, OP3, Mini Cheetah, ODRI, K-Scale Stompy,
  InMoov, LeRobot/SO-101, Yale OpenHand, LEAP Hand, MuJoCo, Isaac Lab,
  ROS 2 control, Drake, Pinocchio, OpenSim, Gazebo, Webots, SOFA,
  PyElastica, Soft Robotics Toolkit) with licences read from each
  project's own LICENSE file, activity status from the GitHub API
  on the day, and a per-project what-transfers / what-does-not
  verdict, plus the closed platforms (Unitree hardware, Nadia,
  Optimus, Figure, 1X, Atlas) labelled as closed. Headline findings:
  no open DEA-driven humanoid exists; no open braided-muscle body
  exists; no open body approaches the 2+ m Titan scale; the best
  dexterous open hands are all non-commercial; six licences remain
  unverified (InMoov, Berkeley full-size, Soft Robotics Toolkit,
  somogym, DASH hand, Stompy hardware). Recommendations: MuJoCo +
  Pinocchio as simulation core, ROS 2 control as hardware layer,
  Isaac Lab + LeRobot for learning, SO-101 now and ODRI legs next,
  PyElastica first for soft-body sim. 46 sources cited, all opened/
  read (research via GitHub API + curl — browser search E2BIG-blocked
  this session; K-Scale site unreachable from this VM). No code
  changed; no tests to run. README linked.
  changed; no tests to run. README linked. Push verified: remote main
  c06109da93b35ba3d453241b8a3ecf1fc3588416, message/date match.
- **2026-11-28 (Sat, arXiv sweep)** — Joe directed an arXiv-focused
  sweep across the whole programme. Five update docs added, 137 papers
  total, all read at abstract level via the arXiv API:
  `docs/arxiv-materials-update-2026-11.md` (21 papers; 220 V DEA on
  8 µm films updates the deep dive's drive framing; Ni/liquid-metal
  thermal composite 7.5 W/m·K; CNT fibre missing from the yarn
  shortlist), `docs/arxiv-actuators-update-2026-11.md` (30; the
  large-joint verdict survives — no soft actuator nears the knee
  budget; HASEL DC-decay caveat; untethered in-actuator pneumatics),
  `docs/arxiv-body-design-update-2026-11.md` (35 from ~215 screened;
  swappable muscle modules exist but no published cartridge socket;
  tendon vs linkage hand fork; articulated spine is a literature gap),
  `docs/arxiv-sensing-update-2026-11.md` (24; gap G2 substantially
  answered — single-channel tactile skin at 3,500 FPS; G3 is now a spec
  gap not a literature gap; G1 textile durability unmoved at 10⁴–10⁵),
  `docs/arxiv-control-update-2026-11.md` (27; tendon sim-to-real
  cracked for small systems via actuator-model learning; MuJoCable
  adds Capstan-friction cable routing to MuJoCo — adopt-now for the
  Phase 1 finger sim). Learned-control backlog item checked off.
- **2026-11-29 (Sun, build & verify — braiding)** — Implemented
  validation recommendations R1–R5 from
  `docs/braid-geometry-validation.md` in simulator 0.2.0:
  `yarn.thickness_mm` (optional, spec stays v0), geometry evaluated
  at the yarn-centreline diameter `D + t`, jamming reported with
  uncapped coverage and `D_min` instead of silently capped, picks
  defined as same-direction carrier crossings, finished outer
  diameter `D + 2t` reported, and the physical-bias direction stated
  in the spec (model over-predicts angle up to ~+15%, under-predicts
  cover up to ~−25%). New example
  `examples/round-yarn-tube-sleeve.braid.json` reproduces the
  validation doc's centreline numbers (47.7°, K = 0.570, picks
  0.255/mm); the three older examples reproduce their original
  numbers exactly (pinned by test). `cover_factor()` now returns a
  `CoverResult` instead of a tuple; `BraidResult` gains centreline /
  outer diameter, uncapped cover, jam flag, `D_min`. Spec doc and
  validation doc (§7 addendum) updated; README linked. 0 sources
  newly opened (all numbers re-verified against the already-cited
  validation sources). Tests: `python -m unittest discover -s tests`
  — 21 tests (14 old + 7 new), OK. No backlog item checked off — the
  validation follow-ups were not backlog items; the next braiding
  item (carrier-schedule design note) stays open. Push verified:
  remote main c8ce3f6264406faaa4ab4bb1af86ba4b4c075987, message/date
  match local commit f3ce472.
- **2026-11-30 (Mon)** — Added
  `docs/knee-extensor-problem.md`: the knee-extensor backlog item,
  worked per class at the 100 kg scale. Demand nailed down from
  measured literature — stair ascent 116 Nm mean (Costigan 2002),
  up to 150 Nm functional max; sit-to-stand up to ~197 Nm (Yoshioka
  2007); squat ~107 Nm (arXiv 2610.41981, Oct 2026) — against a
  200 Nm / 4,348 N reference peak at a now-measured 46 mm
  patellar-tendon moment arm (in-vivo biplane X-ray), with a 96 mm
  tendon excursion and a thigh-length stroke filter (only PAM, TCP,
  hydraulic, and motor fit directly). Verdicts: electric passes
  (4× AK10-9 peak = 212 Nm, 3.76 kg; H1/JAXON/BHR8-J1 precedent
  318–700 Nm) and is the Phase 1 knee; McKibben passes on force
  (one DMSP-40, 6,000 N, 1M-cycle life — the only proven soft
  lifetime) with the compressor as the real test; hydraulic passes
  the joint (one 25 mm bore @ 210 bar = 474 Nm) but the wearable
  power pack is unsourced; HASEL fails (172 triple-stacks, force
  collapses 25.3 N → 2 N with stroke); DEA fails (50 units at the
  new 87 N compression record — which corrects the deep dive's
  66 N figure, now the tensile record; 133 commercial stacks);
  TCP passes on paper (81 g fibre) and fails on ~1% efficiency /
  1–2 Hz cooling; SMA fails (125 wires, 500 A, ~20.6 kW heat,
  <0.1 Hz). 28 sources cited; headline figures spot-checked by
  the parent (AK10-9 18/53 Nm on OpenElab, DMSP-40 6,000 N in the
  Festo datasheet, 81.9 Nm in the arXiv PDF text). Research via a
  subagent (curl/arXiv API/PDFs; Semantic Scholar + OpenAlex 429'd
  from this VM). Small dated addendum added to `dea-deep-dive.md`
  correcting the 66 N record. README linked. Disk: 54 GB free,
  just under the 55 GB floor — cleared my own 142 MB Hugging Face
  cache; the 2.4 GB Calibre pile is Joe's, left alone; this run
  adds only a few KB of text. No code changed; no tests to run.
  README linked. Push verified: remote main
  0c8c7b77d0387dd4025271b0940d43b5dd1c669f, message/date match
  local commit a943aea.
- **2026-12-01 (Tue)** — Added
  `docs/joint-design-survey.md`: the joint-design backlog item,
  bearing joints vs ligament/printed compliant joints at the 100 kg
  scale. Yoshimura et al. 2026 (UTokyo, Adv. Intell. Syst.) read in
  full: printed TPU-95A ligament joints reach human-scale ROM (hip
  90° flex, knee 150°) and survive 999 cycles without rupture, but
  the ligament's own constraint torque is only ±1.5 Nm against the
  200 Nm knee demand, stiffness drifts −13–21% at the joints (−47%
  in the tendon lattice) over those cycles, ankle plantarflexion is
  15° vs a 60° human bar, and the stepping demo was partially
  weight-supported with no full-weight walking shown. Worked knee in
  three constructions at 200 Nm / 4,348 N: a THK RB 5013
  crossed-roller bearing passes the static check at ~4.8× margin
  with ~0.22 Nm friction; an iglide G bushing passes pressure but
  costs ~4.3 Nm friction (~20× the bearing) plus a wear-distance
  budget; a printed ligament joint is a constraint, not a load path.
  Backdrivability is a reducer property, not a bearing one (QDD
  5.8:1: 103.7 Hz force bandwidth, 0.25 N current-based force
  sensing; a 294 Nm harmonic needs 46 Nm just to backdrive).
  Headline findings: no open design publishes a 200 Nm bearing
  joint (open tops are ~20 Nm Berkeley 6512, ~15 Nm Orbita 3D yaw);
  the bearing is not the problem at knee scale — the housing,
  preload, and integration are the unpublished craft. Recommendation:
  bearing joints for load (crossed-roller/ball in aluminium
  housings), printed ligaments as secondary constraints/range
  limiters, QDD where the joint must yield; do not build a Phase 1
  leg on printed ligament joints alone. 47 sources cited, all
  opened/read (research via subagent; parent spot-checked the
  Yoshimura paper and the Berkeley Humanoid Lite paper live, and
  re-verified the §6 arithmetic: 4,348/20,900 = 0.208,
  0.5·0.002·4,348·0.05 = 0.22 Nm, 0.10·4,348·0.01 = 4.3 Nm,
  42 km × 6.30 µm/km ≈ 265 µm). Unverified items flagged in the
  doc: THK list prices, oscillating-duty L10 life, Yoshimura leg
  mass/joint torques, any ligament data beyond 999 cycles, harmonic
  backdrive figure from a distributor-hosted datasheet. No code
  changed; no tests to run. README linked. Disk: 54 GB free, just
  under the 55 GB floor — text-only run, a few KB added, nothing
  cleaned (the only own cache left, ~5 MB HF, is already minimal;
  the Calibre pile is Joe's, left alone). Push verified: remote main
  df6beabc67e8fce57ee3b0404887d2973bc7c7d8, message/date match
  local commit cd7330c.
- **2026-12-02 (Wed)** — Added
  `docs/carrier-schedule-design.md`: the carrier-schedule backlog item,
  design note first (code stage is next, §7 of the note). Verdict: yes —
  for a constant-diameter, single-layer, biaxial maypole braid the
  simulator already computes everything a schedule needs except the
  machine's own transmission numbers; the note proposes a versioned
  JSON `.schedule.json` format (segments + machine profile + events +
  validation block), ten emitter validation rules V1–V10, and a
  six-step implementation plan. Key research finding: no published
  standard or open format for a machine-readable braiding schedule
  exists — weaving has WIF (in continuous use since the 1990s, drives
  computerized looms directly) and braiding has nothing comparable;
  the nearest things are proprietary (Herzog CAB, Braidsim/TexMind).
  Worked example on `round-yarn-tube-sleeve` (16 carriers, 10 mm core,
  1.0 mm PET, centreline 11 mm): the filed 12 rpm / 377 mm·min⁻¹
  point yields 47.7°, not the filed 45° target — flagged as the
  mismatch validation rule V8 exists to catch. Three-segment schedule
  at constant 12 rpm orbit: 35°/592.2, 45°/414.7, 55°/290.4 mm·min⁻¹
  take-up; 1,000 mm in 2.47 min, 23.1 m yarn, 237 picks; picks/min
  exactly 96.0 in every segment (R3 identity: picks/min = (N/2) ×
  orbit rpm, angle-independent). Horn-gear conversion
  (orbit rpm = horn-gear rpm × 2/G) cross-checked against MMBT's own
  numbers (300 horn-gear rpm → 600 peaks/min at 16 carriers implies
  75 rpm orbit, exactly the 8-gear prediction). 44 sources cited, all
  opened/read (research via subagent; parent re-verified the §3
  arithmetic independently — picks/mm, take-ups, durations, yarn and
  cover figures all recompute — re-ran the simulator on the example
  file: 47.7°, K = 0.570, picks 0.255/mm match; confirmed the MMBT
  300 rpm / 600 peaks/min figures and the WIF loom-driving claim live
  on the vendor/spec pages; schema JSON block parses; PII scan clean).
  Unverified items flagged in the doc: horn-gear ratio needs a second
  machine's confirmation (Q1), transition allowance 25 mm is a
  placeholder (Q3), dwell semantics unpublished (Q7). No code changed;
  tests run anyway: `python -m unittest discover -s tests` — 21 tests,
  OK. README linked. Disk: 52 GB free, below the 55 GB floor — cleared
  my own 605 MB Hugging Face cache at run start; text-only run, ~55 KB
  added. Push status: see verification commit below.
  Push verified: remote main
  dab503d19aa4d79cc7512ca90ee9ce19820bb637, message/date match
  local commit 855859c; file confirmed on main via contents API
  (docs/carrier-schedule-design.md, 54,468 bytes).
- **2026-12-03 (Thu)** — Added
  `docs/self-healing-skin-deep-dive.md`: the self-healing backlog item
  (new — all four prior skin/power/thermal items were already done),
  the deep dive the skin survey's §5 deferred. Six mechanisms with
  published numbers (H-bonding, Diels–Alder, disulfide, boroxine,
  metal–ligand, vitrimer), a comparison table, and the trade-off
  verdict: room-temperature healing at useful strength is now
  published repeatedly, but mostly in polyurethanes (16.26 MPa /
  ~100% RT 12 h, 2025; 30–34 MPa e-skin, Nat. Commun. 2024), while
  silicone self-healers cluster at 0.1–0.9 MPa vs Ecoflex 1.38 /
  Dragon Skin 3.3–3.8 MPa — the closest silicone candidate is the
  2025 Fe/indole siloxane (2.86 MPa / 487% / 99% RT 8 h, Shore
  unreported). Robot demos: Terryn 2017 (9.5 mm cuts, 98–99%
  functional, 80 °C bake), Yuan 2026 DLP gripper/crawler (94.5% /
  87.5% functional, RT 24 h), Nat. Commun. 2024 e-skin gripper.
  Commercial: nothing buyable is a skin (SYLGARD 527 gel re-closes
  probe tracks; Feynlab heals paint scratches; one unverified
  vendor listing at Shore D 30–40). Five cheap bench experiments
  specified (E1 platinum-cure patch test, E2 Shore + tear, E3
  healing-vs-thickness, E4 healing-after-fatigue, E5 sensor-layer
  healing), with a decision rule for ever adopting a healing skin
  layer. 45 sources cited; headline figures spot-checked by the
  parent in the saved full texts (Terryn 67 kPa / 9.5 mm / 98–99%,
  Yuan 3.51 MPa / 94.5% / 87.5%, Menasce ~40% in 5 min / ~90% in
  24 h, Huang 0.23 MPa / 150 °C) and live (Nat. Commun. 2024
  34 MPa, J. Mater. Chem. A 2025 2.86 MPa, Mater. Horiz. 2025
  16.26 MPa). Gaps flagged in the doc (G1–G14), incl. Shore hardness
  and tear strength essentially never reported in the literature,
  and zero published data on platinum-cure compatibility or
  healing-after-fatigue. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 21 tests, OK.
  README linked. Disk: 53 GB free, below the 55 GB floor — cleared
  my own 605 MB Hugging Face cache at run start (note: that cache
  held the faster-whisper models; a later AGENTS.md entry records
  it was restored via snapshot_download the same morning — do not
  delete it again); text-only run, ~43 KB added plus ~21 MB of
  source PDFs kept in the goal hidden_files research dir.
  Push verified: remote main
  ca422a234321306c5a2aaddeb8b576f9eabed38c, message/date match
  local commit 4b62fb1; file confirmed on main via contents API
  (docs/self-healing-skin-deep-dive.md, 42,350 bytes, blob sha
  matches local).
- **2026-12-04 (Fri)** — Added
  `docs/sensor-readout-electronics.md`: the sensor-layer readout
  backlog item — the companion to the sensor-layer spec that answers
  how a taxel signal reaches the bus. Voltage divider (10 kΩ ref)
  is the right resistive front end (reads the full 200 Ω–100 kΩ FSR
  span in one fixed circuit; constant-current saturates above 33 kΩ
  at 100 µA and falls below 3 LSB at 200 Ω at 10 µA); bridges and
  TIAs belong to load cells/strain channels only. The cheap mux is
  the expensive mistake: a CD74HC4067 ($0.92) corrupts a hard-press
  FSR by +35% (typ) to +120% (max) via 70–240 Ω R_on and can inject
  ~136 mV of leakage error into a light-touch reading, while a
  TMUX1108 ($2.10, 2.5 Ω, 3 pA) cuts both to ~1.5% and ~14 µV.
  CDC survey (AD7147 still the default: 13 ch, 111 Hz, shielded,
  iCub-proven; FDC1004 for remote/low-power, FDC2214 for EMI-hostile
  pockets only — a full FDC2214 body would draw ~14 W; MPR121 for
  touch presence; AD7746 kept for the bench, 52-week lead time).
  Zero-potential method is the recommended matrix ghosting fix
  (30% crosstalk errors in the literature without it). Scan rates
  for a 256-taxel patch: MCP3008 ~293 Hz at 3.3 V, 4× ADS1115
  13.4 Hz (fails the 50 Hz bar), AD7147 111 Hz. Costed BOMs: mux +
  MCP3008 ~$17/patch ($0.067/taxel) vs 20× AD7147 ~$113/patch
  ($0.44/taxel) — 13× gap; full body ~$550 vs ~$3,614; mixed body
  (28 area + 4 hotspot patches) ~$930. Full-body raw data is
  14–16 Mbit/s under either architecture, so the spec's event-driven
  rule is load-bearing. 39 sources cited (datasheets, DigiKey/TI/
  Adafruit listings read 2026-12-04, four crosstalk papers); headline
  figures spot-checked by the parent live (MCP3008 200/75 kSPS and
  $1.95, TMUX1108 2.5 Ω / 3 pA, MPR121 $7.95, TCA9548A $6.95) and
  the worked arithmetic recomputed independently — three
  inconsistencies in the draft's key findings were corrected before
  filing (silicon-only CDC body $3,049 → $3,168 = 640 × $4.95;
  patch silicon $8.71 → $8.25; light-touch LSB 3,714 → 3,724).
  Gaps flagged in the doc (G1–G12), incl. AD7746 availability,
  FDC2214 variant obsolescence, and the unmeasured DEA-EMI coupling
  into CDC inputs. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 21 tests, OK.
  README linked. Disk: 52 GB free, below the 55 GB floor — text-only
  run, ~62 KB added; nothing cleaned (no own caches of size to
  clear; the HF cache must not be deleted again per the Dec 3 note).
  Push verified: remote main
  832bbac7a4c7cd45a638da8e836c1f96b2acb2d3, message/date match
  local commit 58211b7; file confirmed on main via contents API
  (docs/sensor-readout-electronics.md, 61,649 bytes).
- **2026-12-05 (Sat)** — Added
  `docs/safety-standards-personal-robots.md`: the safety-standards
  landscape backlog item. ISO 13482:2014 mapped in full (three robot
  types, 22-hazard minimum set, ISO 12100 risk method and three-step
  order, PL/SIL for seven safety functions, four operational modes,
  V&V methods) plus the live news that edition 2 — retitled for
  service robots — is at stage 60.00, under publication, FDIS voting
  closed 2026-11-11, and will replace the 2014 edition. ISO 10218-1/
  -2:2025 (Feb 2025) absorbs ISO/TS 15066; the Annex A body-region
  table is reproduced from the DGUV FB HM-080 / Fraunhofer IGCV
  cross-check (face 65 N, abdomen 110 N, chest 140 N quasi-static;
  transient = 2× except head/face), with the secondary-source
  disagreement on head rows documented rather than smoothed over.
  Speed model from the body-model formula (chest caps a 20 kg arm at
  ~0.58 m/s; a 100 kg body has no published model at all). Test
  methods (ISO/TR 23482-1/-2, ISO/PAS 5672 PFMD, ISO 18646 parts
  1–5 incl. legged part 5, Jul 2026), UL 3300 SCIEE route, IEC 63327
  set aside as out of scope, and ISO/CD 25785-1 named as the
  humanoid-shaped hole (still a committee draft — no published
  standard covers a walking humanoid). EU: Machinery Regulation
  applies 20 Jan 2027 and no harmonised standard has yet been cited
  under it, so the technical file does the work. Xynthetix mapping:
  nine prioritised design-in-now items (hazard log first, PFL table
  as hard ceilings, safety envelope separate from the learned
  controller, power-loss state, pinch-point geometry, HV discharge,
  thermal limits, battery segregation, four modes written down).
  45 sources cited (ISO catalogue pages read; paywalled full texts
  not read, stated plainly); 12 gaps flagged (G1–G12), incl. Annex A
  values unverified against the paid text and UL 3300 numeric class
  limits unconfirmed. Post-filing read-through caught a reference
  flaw in the first version: 7 Sources entries (MM Science, AOMAN,
  Physical AI Guide, UMA, NIST, Daptic, arXiv) were listed but never
  cited in the body — the filed copy was corrected before the log
  closed (6 uncited entries removed, arXiv kept and cited in §4.3,
  list renumbered 45 → 39, every in-text reference re-verified
  against the list). A second pass restored the reduced-mass μ
  column the §4.3 speed table had dropped and re-verified all 9
  rows arithmetically (parent recomputed each μ, speed, and energy
  independently — all match to 2 decimals); final file 71,328 bytes. Headline findings spot-checked by the parent
  live (ISO 13482 ed. 2 stage 60.00 on iso.org; 10218:2025 absorbing
  TS 15066; Annex A rows against the Physical AI Lab reproduction).
  No code changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 21 tests, OK. README linked. Disk: 59 GB free, above
  the 55 GB floor; text-only run, ~71 KB added (corrected copy).
  Push verified: remote main
  0e09c43b90ebc2034df0f7e138f1d1889b5a4343, message/date match
  local commit af029b8; file confirmed on main via contents API
  (docs/safety-standards-personal-robots.md, 72,588 bytes).
- **2026-12-06 (Sun, build & verify — skin / power / thermal)** — Built
  the power-thermal budget as executable code: new `thermal/` package
  (`budget.py`, `__init__.py`, `__main__.py`) implementing every
  arithmetic result in `docs/power-thermal-budget.md` from the same
  formulas — Du Bois area, bare/clo heat loss, passive rejection,
  evaporative water cost, series-pack energy, pack mass, runtime,
  battery-for-a-day, and the §4 reference-body budget as a dataclass —
  plus `tests/test_thermal.py` (32 tests) and a model note
  `docs/power-thermal-budget-model.md` with a doc-number vs
  model-output validation table. All of the note's arithmetic
  reproduces: all 12 runtime-table rows, all five heat-loss rows, all
  three rejection rows, the 8 h-day battery (2.35 kWh, 13.06 kg), and
  the reference budget (235.6 W total, 7.6 h runtime — the note's
  ~235 W / ~7.7 h are the same figures rounded). One genuine
  correction fell out of the build and is now pinned by test: the
  note's §1.4 says each clo is "worth roughly 50–60 W", but the first
  clo saves 121.7 W (222.3 → 100.6 W) and only the second saves 35.6 W
  (100.6 → 65.0 W) — the loose phrasing understates the first clo.
  Second finding: the 120 W actuation line (the note's own softest
  number) dominates the budget — ±30 W there moves the 8 h-day
  battery by ±1.67 kg, more than any heating or compute assumption.
  0 new external sources (all numbers are the note's own, re-verified
  arithmetically). Tests: `python3 -m unittest discover -s tests` —
  53 tests (21 braid + 32 thermal), OK. `python -m thermal` prints
  the budget. No backlog item checked off — the skin/power/thermal
  backlog is already complete; this is the Sunday build serving that
  workstream, and the next steps (per-zone budget, hot-room envelope)
  are listed in the model note. README linked. Disk: 57 GB free,
  above the 55 GB floor; text/code only, ~28 KB added.
  Push status: see verification commit below.
  Push verified: remote main
  afe8bc88593616dc24a4e0314e00677dd4317129, message/date match
  local commit 0daa049; file confirmed on main via contents API
  (docs/power-thermal-budget-model.md, 6,820 bytes, blob sha matches
  local).
- **2026-12-07 (Mon)** — Added
  `docs/tcp-deep-dive.md`: the TCP / coiled nylon backlog item.
  Fabrication (precursor table from Haines 2014, twist densities
  1,400–3,000 turns/m, self- vs mandrel coiling, annealing — LLDPE
  100 °C/30 min per Witham 2025, four Joule-heating routes, SLiP
  single-step anneal and programmable helical hierarchy 2025–2026),
  performance (49% @ 1 MPa / 21% @ 22 MPa / 9.3% @ 50 MPa; 2.48 kJ/kg
  and 27.1 kW/kg contraction / 5.3 kW/kg cycle-normalised; >1M cycles
  at 1 Hz, <2% creep; SLiP 95.1% contraction, 3.5 kW/kg),
  efficiency and cooling (~1.08% nylon / 1.32% PE, unchanged in a
  decade; wearable-scale cooling 21.7 s passive, 12.5 s forced-air
  at −28% stroke; 5 Hz only in water, >7.5 Hz only in helium at
  26 µm), drive (Shieldex 117/17 <1.5 kΩ/m; 30 V/cm; 0.27 A / 2.16 W
  nichrome point) and three self-sensing mechanisms kept distinct,
  and the knee veto quantified (198 mm² / 81 g pass on paper;
  18.5 kJ heat per 200 J extension, ~18.5 kW per knee at 1 Hz —
  TCP passes on paper, fails on thermodynamics; fingers yes, knees
  no). Ten gaps (G1–G10) and six cheap bench experiments (E1–E6),
  incl. the decisive thermal-loop test. 35 sources cited.
  Headline figures spot-checked by the parent live: Haines PDF text
  (49%, 2.48 kJ/kg, 27.1 kW/kg, 1.08/1.32%, 5.3/5.26 kW/kg, >1M
  cycles), Witham PMC full text (1.75 turns/mm, 38° bias, >40% /
  >0.3 MPa / 8 MPa, 70±3 rev/coil, 33% shrink), Shieldex datasheet
  (<1.5 kΩ/m), PubMed E-utilities abstracts (SLiP 95.1% / 560% /
  3.5 kW / 40%/s; Lizotte 21.71 → 12.54 s), and all §6 computed
  figures recomputed independently (198 mm², 81 g, 18.5 kJ,
  457 mm, 340 / ~7,800 / ~15,500 fibres). One correction caught in
  verification: the draft's Witham anneal was "100 °C for 30 s" —
  the paper says 30 minutes; fixed in all three places before
  filing. MDPI TCP review (landscape doc's source) could not be
  re-read this pass (Access Denied) — its figures are corroborated
  by the Haines PDF. Also filed: a dated addendum in
  `docs/knee-extensor-problem.md` correcting its "newest TCP paper"
  line (superseded by the Feb/Sep/Nov 2026 papers). README linked.
  No code changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 53 tests, OK. Disk: 56 GB free, above the 55 GB floor;
  text-only run, ~50 KB added.
  Push verified: remote main
  520bae06f3e418f69221927679a50885026d9bf4, message/date match
  local commit 2d2363f; file confirmed on main via contents API
  (docs/tcp-deep-dive.md, 50,133 bytes, blob sha a80744ec matches
  local).

- **2026-12-08 (Tue)** — Added
  `docs/scaling-laws-body-size.md`: the scaling-laws backlog item, the
  deep dive the research map's §3 deferred. Anchor paper Oke et al.
  arXiv:2603.22560v5 read in full (m ∝ L^1.91–1.95 for bipeds;
  τ ∝ mL; fitted torque exponents L^2.92–3.49 under m ∝ L²,
  L^3.90–4.07 under m ∝ L³; v ∝ L^0.47–0.51; feet L^0.95–1.03;
  controlled study spans leg lengths 0.02–1.2 m only, quasi-passive
  walkers only — stated limits). Independent check: a log–log fit over
  12 real 2026 humanoids (Berkeley Lite 0.8 m/16 kg through Atlas
  1.9 m/90 kg) gives m = 23.5·H^2.01, R² = 0.85 — the L² law survives
  contact with current hardware. Knee torque/(mass×height) clusters at
  1.6–2.0 Nm/(kg·m) for G1, Berkeley Lite and Figure 02; H1 (4.26) is a
  dynamic-peak outlier, not a refutation — peak rating vs demand kept
  distinct throughout. Headline findings: the single-QDD-knee
  breakpoint is ~2.1 m by three independent routes (human-density
  2.19 m, isometric 2.08 m, G1 light-robot family 2.10 m); buyable QDD
  modules deliver only 40–56 Nm/kg peak (CubeMars ladder, datasheets
  read) vs 189 Nm/kg claimed for the M107 with an unstated mass basis,
  so the two knee motors grow from ~6% to ~12% of body mass across the
  range on buyable hardware; tendon force scales only with mass, so
  McKibben (2 units) and hydraulics (same 25 mm bore → 711 Nm at
  2.7 m) scale gracefully while DEA/HASEL/TCP fail at every size;
  passive heat rejection per kg falls 1.69 → 1.27 W/kg (empirical)
  while warm-body heating per kg also falls (3.6 → 2.7 W/kg) — large
  bodies are easier to keep warm and harder to keep cool, and passive
  cooling likely fails for a warm-skinned body in the ~2.0–2.4 m band
  (stated as a band, needs a measured duty cycle); battery fraction is
  scale-invariant (~27% of body mass for 8 h active at 6 W/kg,
  180 Wh/kg pack) — no energy breakpoint, the story is packaging a
  40–77 kg pack; a femur section scaled with the body keeps its ~31×
  Euler buckling margin, carried unchanged it drops to 2.3×/1.19× —
  a discipline wall, not a physics wall; fall energy is the steepest
  scaling (275 J → 1,987–3,801 J). Posture named as a design variable
  (Biewener's elephant cheat). 40 sources cited; 17 gaps flagged
  (G1–G17), incl. no published scaling law for soft-actuator force,
  pack fraction, warm-skin rejection, or housing mass vs size — four
  original contributions the programme must make by measurement.
  Research via subagent (brief saved in the goal hidden_files research
  dir); parent recomputed every derived figure independently (all
  match: Du Bois areas, Euler loads, copper losses, breakpoint solves,
  the log–log fit at 23.5·H^2.01) and re-verified the anchor paper's
  abstract live on arXiv. One correction caught in verification: the
  brief's fit constant 23.6 → 23.5 as recomputed. No code changed;
  tests run anyway: `python3 -m unittest discover -s tests` — 53 tests,
  OK. README linked. Disk: 55 GB free, at the 55 GB floor — text-only
  run, ~75 KB added; nothing cleaned (no own caches of size to clear;
  the HF cache must not be deleted again per the Dec 3 note).
  Push status: see verification commit below.
  Push verified: remote main
  7d568756b6e75eedba8030bf3c635331cb501715, message/date match
  local commit 0b01c7e; file confirmed on main via contents API
  (docs/scaling-laws-body-size.md, 74,725 bytes, blob sha
  de7226aaa47405c490044dd56e92f20daeab71b6 matches local).

- **2026-12-09 (Wed)** — Added
  `docs/mckibben-braid-sleeve-deep-dive.md`: the braiding backlog's
  new McKibben-sleeve item — what the braided sleeve itself does and
  costs in a pneumatic muscle. Inverts the Chou & Hannaford model
  against Festo's headline forces: DMSP-20/40 imply θ₀ = 25.29°,
  independently confirmed by the 2026 CPAM paper's Table 1 (25°);
  DMSP-10 implies 20.46°, DMSP-5 21.5°. The headline force is not
  the working force: a DMSP-40 falls 6,000 N → 3,626 N at 12.5%
  contraction → 1,568 N at 25%, so at the knee's mid-stroke it gives
  167 Nm, not the knee doc's 276 Nm — holding 4,348 N at mid-stroke
  at 6 bar needs a 43.8 mm muscle or two DMSP-40s (a dated correction
  to the knee doc's headline-based verdict is flagged in the note).
  The ideal model over-predicts badly in practice: wall thickness
  ~8–9%, braid stretch up to 70% with a low-stiffness braid, a 2002
  bench test measured a DMSP-10 at 235 N blocked vs 630 N
  theoretical (37%), zero force below ~3 bar. Fibre tension is
  small and checkable: the published relation predicts 37.4 N/thread
  vs 38 N measured on a 22.2 mm Kevlar-braid muscle; at 48 carriers
  a DMSP-40 loads each fibre to ~156 N at rest (SF ~4 for SK78,
  impossible for PET at that carrier count). Festo's embedded-fibre
  membrane (up to 240 aramid fibres in the rubber wall) sidesteps
  the strand-on-strand friction that dominates the academic
  literature's hysteresis — the two constructions must not be
  modelled as one system. Bladder, not braid, dies first: latex
  outlives silicone 24× at large contraction. Round yarn covers
  only ~19% of a 40 mm muscle at 48 carriers; 90% cover needs
  3.2 mm flat tape or 96–144 carriers, and cover falls as the muscle
  contracts. DIY state of the art is a bought sleeve (LT-PAM 2026:
  $5, rupture 600–800 N, >9,000 cycles); no published paper
  describes braiding a McKibben sleeve on a maypole machine.
  15 gaps (G1–G15) and 6 bench experiments (E1–E6) specified.
  22 sources cited. Parent verification: recomputed the §2 force
  table independently (bracket 7.959, F₀ 6,001 N, F(12.5%) 3,626 N,
  F(25%) 1,568 N, ε_max 36.15%, mid-stroke torque 166.8 Nm,
  LT-PAM ε_max 31.9% — all match the doc); confirmed the CPAM
  Table 1 25° braid angle live from the MDPI PDF text; PII scan
  clean. One doc claim rests on a source the parent could not
  re-open in full this pass (Tondu & Lopez 2000 / Davis 2003
  originals, paywalled — used via Tondu 2012 / Davis & Caldwell
  2006, flagged in the doc). No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 53 tests, OK.
  README linked. Disk: 55 GB free, at the 55 GB floor — text-only
  run, ~64 KB added; nothing cleaned (no own caches of size to
  clear; the HF cache must not be deleted again per the Dec 3 note).
  Push status: see verification commit below.
  Push verified: remote main
  816c6af6ea98e5cce5909ac50816bd393ec232d3, message/date match
  local commit c115e8b; file confirmed on main via contents API
  (docs/mckibben-braid-sleeve-deep-dive.md, 64,423 bytes, blob sha
  0319e263785840404165b3aa7f334b6800ba2668 matches local).

- **2026-12-10 (Thu)** — Added
  `docs/skin-heater-technology-comparison.md`: the skin-heater
  comparison the power-thermal budget's §5 left open (the
  skin/power/thermal backlog was otherwise complete). The design
  flux is the surprise: 117 W/m² bare / 53 W/m² at 1 clo is
  0.012 / 0.005 W/cm², so Omega's gentlest silicone blanket
  (0.39 W/cm²) is ~33× overpowered for bare skin and ~74× for
  covered — skin heating is a very weak, very even, very well
  supervised resistor, not a catalogue heater. Five technologies
  compared (printed PTC ink, conductive nonwoven/carbon sheet,
  etched-foil/wire-wound in silicone, serpentine wire/thread,
  laboratory AgNW textiles) on flux match, uniformity, and
  failure behaviour. Safety ceiling set from the burn literature:
  pain just above 43 °C, injury at 44 °C basal layer (Martin &
  Falder 2017), burn signs in an 8-hour human study at
  43–44 °C (Greenhalgh 2004) — so normal control 35–37 °C,
  software limit 39 °C, independent hardware cutoff before the
  touch surface reaches 41 °C; catalogue PTC regulating points
  (45/60/80 °C; another vendor 60–65 °C, no direct skin contact)
  are disqualified as sole protection, while a 2026 lab PTC
  self-regulating at ~36 °C shows the physics allows better.
  Worked design: 150 W/m² installed, 24 zones × 0.079 m² ×
  11.9 W at 24 V (48.5 Ω, 0.50 A/zone, 285 W total installed);
  nonwoven sheet for torso/limbs (EeonTex 8–105 Ω/sq tunable,
  ~323 g over the body), etched foil for hands/face/feet,
  serpentine wire prototypes only (22–57 mm pitch stripes
  through 0.2 W/(m·K) silicone). Fault table is the core result:
  even the normal covered flux (53 W/m²) stuck on under 2 clo
  settles at ~44 °C, and bare-normal flux under clothing at
  ~54 °C — no fixed power cap is both warm bare and safe under
  a blanket, so per-zone temperature feedback plus current
  supervision plus an independent thermal cutoff are the safety
  mechanism, not refinements. Warm-up arithmetic: 3 mm skin is
  ~44 Wh per 15 K, ~27 min at 100 W net — keep-warm or dock
  pre-heat, never oversized elements. 17 sources cited, all
  opened/read; derived figures recomputed independently
  (fluxes, zone R/I, gradients, fault settling temperatures,
  warm-up energy). Gaps G1–G5 and bench experiments E1–E5
  specified, incl. the blanket stuck-on test and flex-life of
  sheet goods. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 53 tests, OK.
  README linked. Disk: 55 GB free, at the 55 GB floor —
  text-only run, ~22 KB added; nothing cleaned (the HF cache
  must not be deleted again per the Dec 3 note).
  Push verified: remote main
  1fee2f92a11c10fc3361fd83cf3b507022a9967a, message/date match
  local commit d5f967b; file confirmed on main via contents API
  (docs/skin-heater-technology-comparison.md, 22,154 bytes, blob sha
  943470f9142244175d3309fcff0b0dbe2e60ee2b matches local). First
  push attempt dropped at the commit POST (remote disconnected);
  head verified unchanged before the retry, which landed.

- **2026-12-11 (Fri)** — Added `docs/tendon-force-sensing.md`: the
  tendon-tension item closing gap G4 of the proprioception survey
  (the sensing & control backlog was otherwise complete). The two
  scales split cleanly: the knee is procurement — a Transducer
  Techniques TLL-2K tension link (8,896 N, 0.25% nonlinearity, 150%
  safe overload, $505 list) takes the 4,348 N reference peak at 49%
  of capacity — while the finger is the hard packaging problem, and
  the best published answer is Kim & Kim 2025's photo-reflector
  flexure (13 × 7 × 6.5 mm, 200 N range, 9.9 mN resolution, 0.455 N
  RMSE, 5 kHz sampling); the Shadow Hand's ~30 mN per tendon pair is
  the production reference. Placement is a measurement choice, not a
  mounting detail: capstan friction e^(−μθ) means at assumed μ = 0.1
  over π rad only 73% of proximal tension reaches the joint (28% at
  μ = 0.2 over 2π), so proximal sensors read actuator effort and
  distal sensors read joint delivery — recommendation is proximal
  everywhere plus distal reference tendons to identify friction.
  FBG-in-tendon multiplexes on one fibre (1.2 pm/µε, ~10 pm/°C;
  computed 24 pm/N at finger scale vs 0.2 pm/N at knee scale, i.e.
  0.42 vs 50 N/°C uncompensated temperature error) but the
  interrogator is a 4.5 kg bench instrument, so it waits for a
  gram-scale interrogator. Motor current is a cross-check only
  (~7% FS distal estimation, fixed sheath shape); HX711-class
  readout at 80 SPS cannot close a force loop, ADS124S08-class
  (4 kSPS, 12 ch, $7.68) can. Whole-body spread at 60 tendons:
  ~$30,900 in calibrated miniature buttons vs ~$600 generic
  (dated prices) — custom flexure plus shared bridge ADC is the
  middle path. 30 sources cited; parent spot-checked the Kim &
  Kim abstract and the TLL vendor page live (one correction: the
  TLL-2K weighs 0.7 oz ≈ 20 g, not 17 g — fixed in both places)
  and recomputed the capstan table, FBG sensitivities, fibre EA,
  and cost/data-rate arithmetic — all match. Gaps G1–G9 and bench
  experiments specified, incl. no published kN-scale humanoid
  tendon sensing, Futek prices quote-only, and real routing μ
  unmeasured. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 53 tests, OK.
  README linked. Disk: 67 GB free, above the 55 GB floor;
  text-only run, ~51 KB added.
  Push verified: remote main
  f458f96a696d968588e11e0482bb582c426fedb9, message/date match
  local commit 14d9b36; file confirmed on main via contents API
  (docs/tendon-force-sensing.md, 51,057 bytes, blob sha
  3ea5329c183808c89bfeb5b5e7f1a40d8c42130c matches local).

- **2026-12-12 (Sat)** — Added `docs/battery-safety-soft-body.md`:
  the battery deep dive the safety-standards note flagged (the
  landscape & safety backlog was otherwise complete). No battery
  standard cleanly covers a ~2.3 kWh pack inside a personal robot:
  IEC 62619 (industrial, AGVs named) and UL 2271 (light EVs, pack
  plus BMS) are the closest design-reference regimes by analogy,
  IEC 62133-2 / UL 2054 are portable-only, UL 2849/2580/9540 are
  category mismatches (9540A borrowed as a characterisation
  method), UN 38.3 governs transport only, and in the EU the
  ~13 kg pack is an industrial battery by the >5 kg catch-all in
  Regulation (EU) 2023/1542, crossing the >2 kWh battery-passport
  threshold from 18 Feb 2027. Thermal-runaway numbers worked for
  the 2.35 kWh reference pack (8.46 MJ stored): whole-pack
  bounding vent gas ~510 L (LFP at 0.7 L/Ah) vs ~840–1,220 L
  nickel-based (1.29–1.89 L/Ah), ~7–12 MJ thermal yield, 47–470 g
  HF extrapolation — against ~10 L for a single LFP cell, the
  ~50× ratio that makes segregation the safety mechanism. LFP
  recommended as the main-pack chemistry (peak 440 °C vs
  896–933 °C for NCA at 100% SoC in the same ramp series; onsets
  similar ~140 °C, severity is the gap) at an honest 17–19 kg
  pack vs the 13 kg nickel planning figure; LTO ruled out on
  mass (>22 kg of cells). Architecture: sealed segregated
  modules, lab-proven barriers (aerogel-felt threshold 6–10 mm
  in one 18650 setup, not copyable as a thickness), directed
  venting, per-cell fusible links, autonomous BMS with
  second-level permanent disable, coldest-cell charge gating,
  sub-100% default charge ceiling, off-gas detection wired to
  action, and no charging while held/in contact or unattended
  overnight until measured otherwise. 32 sources cited, all with
  URLs; parent spot-checked the EU industrial/passport rules,
  IEC 62619 scope, UL 2271 scope, UN 38.3 test list, LFP gas
  figures, BQ76952 permanent-fail behaviour, FM off-gas timing,
  and ISO 13482 edition-2 status live, and recomputed the §3.5
  arithmetic — one correction caught (single-cell cross-check
  scales to ~1,070 L, not ~780 L) and eleven Sources entries
  completed with URLs/titles before filing. Paywalled standard
  texts read at scope/abstract only, stated per standard; gaps
  G1–G12 and bench experiments E1–E10 specified, with cell/module
  abuse testing explicitly outsourced to a test laboratory. No
  code changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 53 tests, OK. README linked. Disk: 65 GB free,
  above the 55 GB floor; text-only run, ~47 KB added. An
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted.
  Push verified: remote main
  f55f12c574d0aca491bc8a57d0ea20b898269808, message/date match
  local commit 53f6e00; file confirmed on main via contents API
  (docs/battery-safety-soft-body.md, 47,275 bytes, blob sha
  bf1caadcfc931298a33742af2efc286613b65324 matches local).

- **2026-12-13 (Sun, build & verify — sensing & control)** — Built
  the tendon-force note as executable code: new `sensing/` package
  (`tendon.py`, `__init__.py`, `__main__.py`) computing every
  arithmetic result in `docs/tendon-force-sensing.md` from the same
  formulas — torque/tension conversion, sensor sizing, capstan
  transmission, series-elastic deflection/resolution, cantilever
  flexure strain/stress/deflection, FBG sensitivity/resolution/
  temperature error, pulley geometry, sampling/multiplexing/data
  rate — plus `tests/test_sensing.py` (29 tests) and a model note
  `docs/tendon-force-sensing-model.md` with a doc-number vs
  model-output validation table. All of the note's arithmetic
  reproduces (capstan table, SEA table, both flexures, FBG figures,
  480 kbit/s); the one loose rounding is the 7,500 N safety trip,
  345 Nm at 46 mm where the note says ~350 Nm. Three derived
  findings quantified from the note's own formulas at its assumed
  mu values (gap G9 still open): (1) full scale must be sized at
  the sensor, not the joint — delivering the 4,348 N knee peak
  through a pi-rad routing needs 5,953 N proximally at mu = 0.10,
  99% of the 6,000 N FS, and 8,150 N at mu = 0.20, past FS; the
  TLL-2K recommendation survives (92% of its 8,896 N capacity at
  mu = 0.20), the generic 6,000 N design point does not unless
  mu*theta is small. (2) At rest the stationary hysteresis band
  e^(-mu*theta)..e^(+mu*theta) leaves joint tension uncertain by
  a factor of 1.87 at mu = 0.10/theta = pi (12.3 at mu = 0.20/
  theta = 2pi) from a proximal reading alone. (3) Friction
  identification from a proximal/distal pair needs load: mu*theta
  uncertainty ~0.0085 near finger full scale vs ~0.085 at a tenth
  of it, so continuous re-identification needs a load gate. Two
  smaller closures: the section 5.2 springs need 1 um (finger) /
  2.8 um (knee) displacement readout to hit the section 2
  resolution targets, or softer springs with 10 mm / 7.2 mm
  deflection; the section 5.3 finger flexure runs 150 MPa at full
  scale and 450 MPa at its 3x overload point, an alloy question
  for experiment E2. 0 new external sources (all inputs are the
  note's own, re-verified arithmetically). Tests:
  `python3 -m unittest discover -s tests` — 82 tests (21 braid +
  32 thermal + 29 sensing), OK. `python -m sensing` prints the
  design points and findings. No backlog item checked off — the
  sensing & control backlog is already complete; this is the
  Sunday build serving that workstream (next Sunday rotates to
  landscape & safety). README linked. Disk: 64 GB free, above the
  55 GB floor; text/code only. The untracked pre-existing draft
  in docs/ was left untouched and uncommitted.
  Push verified: remote main
  6d7368e25a434bb267a41d70df8460bfc7977a9f, message/date match
  local commit 5128e1c; file confirmed on main via contents API
  (docs/tendon-force-sensing-model.md, 8,416 bytes).

- **2026-12-14 (Mon)** — Added `docs/hasel-deep-dive.md`: the HASEL
  backlog item. Eleven geometries catalogued with the force–stroke
  curve as the design object: the 2026 hand's Peano stacks lose
  92–97% of force across their stroke (two-stack 25.3 N → 2.0 N over
  6 mm; three-stack 26.1 N → 0.8 N over 8.5 mm at 5.5 kV), which
  corrects the knee doc's attribution of the 25.3 N figure to a
  triple-stack — a dated addendum now sits in
  `docs/knee-extensor-problem.md`, verdict unchanged. Performance
  table per device (donut/planar records through HALVE at 1.1 kV);
  specific work of practical contracting devices is 2.3–4.9 J/kg,
  an order under muscle, while specific power holds at 50–160 W/kg;
  efficiency 15–21% full-cycle in founding hardware vs a 2026 PNAS
  best-condition 63.6% — budget 20%. Commercial state re-checked
  live: Artimus's catalogue now lists a 160 N / 10 mm / 144 g
  contracting unit (C-3509-24-12) and 90 N C-6519, PS2 drivers to
  10 kV — with no lifetime figure and no price on the product pages,
  so the old 10^4–10^5 datasheet vs 1M+ marketing gap is now
  unrated vs marketing. Replicability: Mitchell toolkit process in
  full (18 µm BOPP, FR3, carbon paint, CNC heat seal at 195 °C,
  ~$0.10/actuator materials); no licensed open-source HASEL design
  found, core patents exist, Peta-pico-Voltron (GPL v3) is the open
  HV supply. Drive rules verified: BOPP charge retention forces
  polarity-reversing waveforms, displacement decays under constant
  DC (AC + series elasticity fixes it), catch-state hold is
  milliwatt-scale, charge recovery is potential only (PELE's 85%
  recuperation electronics "yet must be designed"). Self-sensing:
  <4% displacement error, F-HASEL dedicated electrodes to 20 Hz,
  current-only contact detection — but one capacitance scalar
  cannot separate load from actuation or measure force; PELE still
  carries encoders. Knee recomputed in buyable units: 28 parallel
  × 10 series C-3509 = 280 units / 40 kg / ~51 L at blocking-force
  optimism, ~1 kW electrical at 1 Hz at 20% efficiency; win zone
  is fingers/hands/face/tail/haptics, elbow-class only
  prototype-plausible. 30 sources cited, all opened/read; parent
  spot-checked the Artimus catalogue live, the hand's force
  figures in the saved full text, Mitchell's process numbers, and
  the PNAS 63.6% via Crossref abstract, and recomputed every
  derived figure (280 units, 40.3 kg, 51.0 L, 237 kPa, collapse
  percentages, energy bounds — all match). One unreliable 2026
  search result was excluded entirely. Gaps G1–G9 and bench
  experiments E1–E7 specified, incl. originating the cycle-life
  dataset the vendor does not publish. No code changed; tests run
  anyway: `python3 -m unittest discover -s tests` — 82 tests, OK.
  README linked. Disk: 55 GB free, at the 55 GB floor — text-only
  run, ~43 KB added; the untracked pre-existing draft in docs/
  was left untouched and uncommitted.
  Push verified: remote main
  69c6072785deb21386ec491b6a44b0f04ecf3c2a, message/date match
  local commit b6f3e58; file confirmed on main via contents API
  (docs/hasel-deep-dive.md, 43,059 bytes, blob sha
  9ff86f7a844f6c184410d9252c74dfb96046c60e matches local).

- **2026-12-15 (Tue)** — Added
  `docs/tendon-driven-hands.md`: the hands backlog item — tendon-driven
  hand prior art, DOF vs complexity, and grasp data. Human baseline
  first (20–23 kinematic DOF by counting convention; median hand
  180–193 mm, ~0.4 kg; grip 235–548 N vs tip pinch 35–48 N — the
  ~10× gap means force targets must name grasp type and population),
  then Feix GRASP (33 types, reducible to 17) and Cutkosky (16) as
  coverage checklists rather than actuator counts — BiDexHand covers
  33/33 at 2.14 N fingertip force, so coverage is not force. Prior
  art with actuated-vs-kinematic DOF, motor placement, mass, force by
  test type, sensing, and cost: Yale OpenHand T/T42/O/Q/M2, LEAP v1
  (direct-drive counterpoint), DASH, InMoov/i2, ORCA, Shadow, iCub,
  Ability, Allegro V4, Tesollo DG-5F, Robotiq 2F-85, plus 2024–2026
  SoftHand-A, Lee et al. proprioception hand, PHANTOM, Aero Hand
  Open, BiDexHand. Headline licence finding: no open hand hardware
  is cleanly MIT — Yale/InMoov CC BY-NC 3.0, LEAP's readme claims
  MIT while its LICENSE file is CC BY-NC 4.0, several recent hands
  state no licence at all, ORCA and iCub wording is ambiguous or
  inconsistent; only Yale's `openhand_node` code is clearly MIT, so
  the recommendation is a clean-room implementation. Failure modes
  quantified: capstan friction F = e^(μθ) (36.9% penalty at 90° with
  μ = 0.2, 1.87× at 180°), Dyneema DM20 cyclic elongation 22.41 mm
  over a 239 mm length in 500 cycles against a "<1%" catalogue
  stretch figure, D/d wear dependence, spring-return vs antagonistic
  pair trade. Worked sizing at 19 cm with 8 mm moment arms: 10 N
  fingertip force needs 113 N tendon tension at the MCP joint
  (180 N at 5 mm arms), 20 N needs 225 N, human tip pinch needs
  394–540 N — which is why light hands do not reach it; scaling
  tied to the scaling-laws doc (same-objects tendon force is
  scale-free, empirical-payload ∝ s², isometric-payload ∝ s³ and
  breaks). Recommendation: first build is a one-motor-per-finger
  underactuated forearm-tendon hand, ~15–17 kinematic / 6 actuated
  DOF with dedicated thumb opposition, 10–15 N fingertip target
  (20 N stretch), distal tension sensing on thumb and index; six
  bench experiments and eight open questions listed. 46 sources
  cited, all opened/read (research via subagent); parent recomputed
  the sizing and capstan arithmetic independently (112.5/68.75/31.25 N
  per joint at 10 N, 180 N at 5 mm, 225 N at 20 N, 394–540 N pinch,
  e^0.314 = 1.369, e^0.628 = 1.874 — all match) and confirmed the
  LEAP CC BY-NC 4.0 LICENSE file and Yale OpenHand README live.
  Unverified items flagged in the doc: unpublished masses (DASH,
  iCub hand, SoftHand-A, PHANTOM), ambiguous forearm inclusion in
  ORCA/InMoov masses, Shadow price secondary-source only, no
  published tendon-hand backlash figure, Aero Hand 12 N vs 10 N
  discrepancy. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 82 tests, OK.
  README linked. Disk: 41 GB free, below the 55 GB floor — own
  caches total only 144 MB, nothing of size to clear; text-only
  run, ~60 KB added; the untracked pre-existing draft in docs/
  was left untouched and uncommitted.
  Push status: see verification commit below.
  Push verified: remote main
  82cd287d728dbb17d2785b9f09e9cd0c001eca1f, message/date match
  local commit e70eac9; file confirmed on main via contents API
  (docs/tendon-driven-hands.md, 60,322 bytes, blob sha
  06d24035be5b849c466fbeece49ffc7c2f89d890 matches local).

- **2026-12-16 (Wed)** — Added `docs/triaxial-axial-inlay.md`: the
  triaxial / axial-inlay item the `.braid` spec defers to v1 (the
  braiding backlog was otherwise complete). Measured gains, kept in
  their regimes: carbon composite at ±45° goes 14.7 → 42.9 GPa axial
  modulus and 127 → 657 MPa axial strength when the axial system is
  added (Heieck & Middendorf 2016, normalised to 60% fibre volume),
  but cover 99.4% → 94.0% costs the triaxial laminate 28.9% of
  strength via axial misalignment; dry tubular braid on a 16-carrier
  machine at 40° — 8 axial basalt yarns out-pull 12 basalt bias
  yarns, with staged double-peak failure and a 0.43–0.47 void
  correction on the axial term (Ghamkhar et al. 2022); flat PET
  braid — multi-strand inlay cores raise breaking load predictably
  while strength efficiency falls 0.89 → 0.75–0.76, no further loss
  as core count rises (Jordan et al. 2026). Worked 16 + 8
  construction: axial yarns are 26% of mass at 45° (20% at 60°) and
  carry 50–67% (67–89% at 60°) of axial stiffness across the
  cos²–cos⁴ orientation bracket; 8 axial SK78 yarns are 4,944 N of
  straight fibre at 5.4 g/m total. Verdicts: axial inlay earns its
  place in tendons/ligaments, structural tubes, dimensionally
  stable sleeves and slack length limiters; it is vetoed taut in a
  McKibben sleeve (it fixes the length the muscle exists to change)
  and it kills the biaxial sleeve's expand-over-the-part trick.
  Machine change is guide tubes + creel + axial tension control, not
  a new deck; `.braid` v1 field proposal and six bench experiments
  (E1–E6) included. 10 sources cited, all opened/read; derived
  figures recomputed (axial content, stiffness shares, ECCM ratios
  2.9×/5.2×, SK78 loads/mass, axial cover ~11%). No code changed;
  tests run anyway: `python3 -m unittest discover -s tests` — 82 tests, OK. README linked. Disk: 50 GB free, below the 55 GB floor —
  text-only run, ~23 KB added; the untracked pre-existing draft in
  docs/ was left untouched and uncommitted.
  Push verified: remote main
  9807bcfb2edf363872c76c4fc19738490b17c41c, message/date match
  local commit 224f61e; file confirmed on main via contents API
  (docs/triaxial-axial-inlay.md, 23,049 bytes).

- **2026-12-17 (Thu)** — Added `docs/power-distribution-charging.md`:
  the skin/power/thermal backlog was complete, so this fills
  battery-safety gap G10 (connector limits unread, no IP claim).
  Bus: 48 V-class nominal with every maximum voltage kept under
  60 V DC (IEC 62368-1 ES1 / SELV boundary, secondary summaries
  labelled); currents 4.9/9.8/19.6 A at the 235 W average for
  48/24/12 V, 20.8 A at an assumed 1 kW burst. Wiring worked per
  gauge on a worst-case 3 m loop: 14 AWG loses 0.60 W at 48 V vs
  9.53 W at 12 V (62.1 W at assumed 600 W/12 V); copper 56–141 g,
  so mass never justifies the lower voltage. Flexing joints are
  continuous-flex duty (igus CF30 5–10M cycles only at ≥7.5–9.5×OD
  radius; generic silicone wire carries no cycle rating; solid
  core, CCA and liquid-metal traces excluded with numbers — EGaIn
  trace 20 Ω/m). No catalogue connector gives current + sealing +
  interlock + touch-proofing at once: XT90 40–45 A and Anderson
  PP45 45 A/0.525 mΩ are unsealed, sealed Bulgin 6000 (IP66/68/69K
  mated, 16 A) only bounds contact R <10 mΩ (<3.13 W/pair at
  12.5 A at that bound), pogo contacts are dock signalling only;
  hot-swap sequence specified (ground first, precharge, power,
  presence last; reversed on removal). Charging: USB-C EPR 240 W
  refills 1.88 kWh usable in ~8.7 h at assumed 90% efficiency —
  opportunity charging; docked 360 W Satiator-class ~5.8 h;
  Qi2 25 W needs 75.2 h lossless and is rejected. Architecture:
  48 V star, per-branch eFuse (TI TPS1663 0.6–6 A/31 mΩ fits a
  limb, not the main), right-sized point-of-load conversion
  (Vicor example peaks 96.5% but idles at 5.4–7.5 W). 21 sources
  cited, all opened/read (research via subagent); parent
  recomputed the wiring/charge/contact/inrush/conversion
  arithmetic independently (all match) and spot-checked USB-IF
  EPR 240 W, TI TPS1663 and Grin Satiator live. Gaps G1–G20 and
  bench experiments E1–E6 in the doc, incl. primary Amass
  datasheet still unread and no sourced 500 W charger. No code
  changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 82 tests, OK. README linked. Disk: 59 GB free,
  above the 55 GB floor; text-only run, ~30 KB added; the
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted. Push status: see verification commit below.
  Push verified: remote main
  72a2aa13734f94255ef434dcbe82ebae2abaed28, message/date match
  local commit b831507; file confirmed on main via contents API
  (docs/power-distribution-charging.md, 29,549 bytes).

- **2026-12-18 (Fri)** — Added `docs/joint-position-sensing.md`: the
  sensing & control backlog was complete, so this fills the
  proprioception survey's unnamed encoder rule (§3.1) with parts.
  Magnetic absolute ICs are the default axis (MA732 class 3×3 mm,
  8–10 µs, ~$2.40 listed; AS5047P class with 1.5–1.9 µs DAEC ABI vs
  90–110 µs SPI — latency is an interface choice); headline finding is
  that 14 bits means ±0.7–1.2° INL uncalibrated, and magnet placement
  dominates every electronic term (0.1 mm eccentricity at 15 mm radius
  = 0.76°; ±5° magnetisation tilt ≈ 2.5°), so per-joint harmonic
  calibration at assembly is the accuracy lever. Inductive IPS2550
  ($2.50 budgetary @1k, <5 µs, stray-field immune, 25–30 mm coils) is
  the stray-field/through-shaft answer; capacitive AMT modules (0.2°,
  ~28.6 mm, 200 ms stationary startup) are bench/bought-in only;
  optical incremental is motor-side only, never posture. Practice:
  dual encoders only where deflection must be observed (SEA), single
  motor-side for QDD, and a walking open humanoid on 12-bit magnetic
  encoders at 250 Hz CAN sets the real accuracy bar. Worked 40-axis
  example: $96–120 magnetic silicon and ~1.5–2.0 W always-on vs
  $1,400–2,200 / 3.2 W for capacitive modules. 30 sources cited, all
  opened/read (research via subagent); parent recomputed the phase-lag
  table, eccentricity/tilt figures, and 40-axis cost/power
  independently (all match) and spot-checked the IPS2550 product page
  live ($2.50 @1ku, <5 µs, stray-field immunity). Gaps G1–G8 and bench
  experiments E1–E6 in the doc, incl. no degrees-per-mT stray-field
  data and unverified AMT multiturn retention. No code changed; tests
  run anyway: `python3 -m unittest discover -s tests` — 82 tests, OK.
  README linked. Disk: 57 GB free, above the
  55 GB floor; text-only run, ~31 KB added; the untracked pre-existing
  draft in docs/ was left untouched and uncommitted.
  Push status: see verification commit below.
  Push verified: remote main
  99a96522e757f15c00a1c6582de0410b57eeb7e5, message/date match
  local commit 095b5e7; file confirmed on main via contents API
  (docs/joint-position-sensing.md, 31,255 bytes).

- **2026-12-19 (Sat)** — Added
  `docs/safety-standards-status-2026-12-19.md`: the landscape &
  safety backlog was complete, so this is a dated status check
  closing/narrowing gaps G2/G3/G5/G11 of the Dec 5 safety note.
  Headline change: the EU Machinery Regulation harmonised-standards
  list was adopted 16 Dec 2026 (~800 standards, OJ publication
  scheduled 31 Dec 2026 as OJ L, 2026/2813 per the preliminary
  list; Regulation applies 20 Jan 2027) — EN ISO 13482:2014 (entry
  386, the 2014 edition), EN ISO 10218-1/-2:2011 + :2025 (2011
  editions run to 7 Sep 2028, correcting the Dec 5 note), EN ISO
  12100:2010, and new CENELEC EN 50742:2026 machinery-cybersecurity
  standard; the robot standards carry restrictions excluding
  Annex III 1.1.9 (corruption) and 1.2.1(f)/self-evolving-control
  points, so the learned-controller hole survives with clause-level
  precision. G3 closed: EN ISO 13482:2014 is cited under Directive
  2006/42/EC (Decision (EU) 2023/1586 entry 419; 10218:2025 added
  by Decision (EU) 2026/2015 rows 223a/224a). ISO 13482 edition 2
  still stage 60.00 under publication — abstract widens scope to
  personal + professional/commercial service robots with added
  functional-safety information, but names no robot types, so
  person-carrier inclusion stays unverified (G2 narrowed, not
  closed). ISO/CD 25785-1 still 30.60 and explicitly excludes
  non-industrial use — it will not cover a personal body.
  ISO/DIS 12100.3 at 40.60 close of voting (G11 stage verified,
  content open). UL 3300:2026 unchanged, price verified at
  462 USD (G5 half-closed; numeric limits still in the paid text).
  EU AI Act high-risk dates added from Regulation (EU) 2026/1744:
  2 Dec 2027 (Annex III) / 2 Aug 2028 (Annex I), classification
  unassessed. 15 sources cited, all primary (ISO catalogue,
  EUR-Lex, Commission, ANSI) and opened/read; parent spot-checked
  the Commission adoption announcement and the ISO 13482 catalogue
  page live (stage 60.00, abstract scope) — both match. No code
  changed; tests run anyway: `python3 -m unittest discover -s
  tests` — 82 tests, OK. README linked. Disk:
  56 GB free, above the 55 GB floor; text-only run, ~15 KB added;
  the untracked pre-existing draft in docs/ was left untouched and
  uncommitted.
  Push verified: remote main
  284ce68b2c90a59873113ee31da6085affb84ea8, message/date match
  local commit 76d2996; file confirmed on main via contents API
  (docs/safety-standards-status-2026-12-19.md, 14,701 bytes).

- **2026-12-20 (Sun, build & verify — landscape & safety)** — Built
  the safety note's §4 as executable code: new `safety/` package
  (`contact.py`, `__init__.py`, `__main__.py`) carrying the
  29-location ISO/TS 15066 Annex A force/pressure table (secondary-
  source reproduction, warning carried into the code) and the
  9-region body model — reduced mass, effective robot mass,
  v = F/√(μk), E = F²/(2k), force+pressure contact checks naming
  the binding limit — plus `tests/test_safety.py` (33 tests) and a
  model note `docs/contact-force-limits-model.md` with a doc-number
  vs model-output validation table. All of §4's arithmetic
  reproduces at the note's rounding: the full speed table at
  m_R = 12 kg (1.35 hands … 0.33 lower legs), all nine energy
  limits, the 2× transient multiplier with the three head/face
  rows at 1×. Four derived findings quantified from the note's own
  table/formulas: (1) the crossover patch area F/p spans only
  0.47–1.31 cm² over all 29 locations — padding a contact past
  ~1.3 cm² buys nothing under the table (force binds), a sub-0.5 cm²
  point contact is pressure-bound everywhere; (2) robot mass costs
  speed only where the person is heavy — at m_R = 50 kg (100 kg
  body's M/2) chest falls 0.58 → 0.38 m/s and lower legs
  0.33 → 0.19, hands barely move 1.35 → 1.33, and every region has
  an infinite-mass floor (chest 0.28, lower legs 0.12) because μ
  saturates at m_H; (3) resting weight busts quasi-static limits at
  zero speed — sternum 140 N = 14.3 kg of resting load (14% of a
  100 kg body's weight), abdomen 110 N = 11.2 kg, face 65 N =
  6.6 kg — so leaning needs active unloading, not a speed cap;
  (4) robot-side padding in series with the body spring is a speed
  lever priced in travel: chest padding at 25 N/mm raises the
  allowed speed ×1.41 but doubles compression at the limit
  (11.2 → 22.4 mm) and only until it bottoms out; whether the
  series-spring argument would be credited is unverified. 0 new
  external sources (all inputs are the note's, re-verified
  arithmetically; its Sources section carries the citations).
  Tests: `python3 -m unittest discover -s tests` — 115 tests
  (21 braid + 32 thermal + 29 sensing + 33 safety), OK; pytest is
  not installed on this VM, the stdlib runner is the repo standard.
  `python -m safety` prints the tables and findings. No backlog item
  checked off — the landscape & safety backlog is already complete;
  this is the Sunday build serving that workstream (next Sunday
  rotates back to artificial muscles). README linked. Disk: 56 GB
  free, above the 55 GB floor; text/code only, ~45 KB added; the
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted. Push status: see verification commit below.
  Push verified: remote main
  51a8fdc343d2d43997afcfad45d5ff55d14d249f, message/date match
  local commit a4e3d50; file confirmed on main via contents API
  (docs/contact-force-limits-model.md, 9,011 bytes).

- **2026-12-21 (Mon)** — Added `docs/tendon-drive.md`: the tendon-drive
  backlog item, the whole-body transmission note the hand and sensing
  notes defer to. Cable mass turns out not to be the decision at knee
  force: at 4,348 N with a factor of ~4–5 on spliced strength the
  options are 5 mm UHMWPE (15 g/m), 4 mm Vectran (13 g/m), 6 mm aramid,
  or 4.76 mm 7×19 stainless (~80 g/m computed; even steel is <50 g
  over a 0.6 m route). Creep, bend fatigue, termination, temperature,
  and pulley packaging decide instead. UHMWPE creep forces oversizing:
  DSM's modelled 20%-of-break, 16 °C case creeps 0.5%/yr (SK78) vs
  2.3%/yr (SK75), and the 5 mm knee tendon peaks at ~20.2% of break, so
  standing load fraction governs. Routing friction is an exponential
  wrap budget: Spectra–Teflon μ = 0.055 costs ×1.19 at 180° of sliding
  bend, steel–steel μ = 0.15 costs ×1.60 (×2.03 at 270°). Proximal
  placement cuts swing inertia ~42× in the worked case (1.5 kg at
  0.65 m vs 0.10 m). The cable alone is a stiff spring — knee tendon
  ≈2,190 Nm/rad at the joint vs 500–700 Nm/rad published humanoid leg
  SEA springs (DLR C-Runner; a later configuration reports
  451/560/423) — so deliberate softness needs a discrete spring.
  Terminations set real strength: splice ~90%, knot ~40% HMPE/LCP and
  ~30% aramid; knots prohibited in primary load paths. Phase 1
  recommendation: arm first, 2.5–3 mm SK78-class UHMWPE spliced eyes
  with one Vectran comparison tendon, pulleys for turns over ~30°,
  sliding wrap under 180° per tendon, D/d ≥ 10, motors proximal by one
  segment, discrete sensed series spring per joint, antagonistic
  pairs. 31 sources cited (research via subagent); parent recomputed
  the capstan table, inertia examples, elbow/knee sizing, stretch,
  motor-side forces, and series-spring arithmetic independently (all
  match after three rounding corrections and one citation fix —
  stainless density was misattributed to the Vectran brochure, now
  labelled assumed; an unsourced knee-width figure was removed), and
  spot-checked Yale Vectrus, Marlow knot/splice guidance, SERKA
  friction values, and Roboy core live. Flagged in-doc: Agrawal
  cable-conduit values provisional (full text not opened), DLR finger
  paper abstract-level, gaps G1–G9 and bench experiments E1–E6. No
  code changed; tests run anyway: `python3 -m unittest discover -s
  tests` — 115 tests, OK. README linked. Disk: 58 GB free, above the
  55 GB floor; text-only run, ~54 KB added; the untracked pre-existing
  draft in docs/ was left untouched and uncommitted.
  Push verified: remote main
  c55eaf8011c2d7cbdc14344711da89ee27769951, message/date match
  local commit 1d175b9; file confirmed on main via contents API
  (docs/tendon-drive.md, 53,983 bytes).

- **2026-12-22 (Tue)** — Added `docs/spine-and-torso.md`: the spine &
  torso backlog item, the targeted non-arXiv pass the Nov 28 sweep
  asked for. The waist turns out to be a hip-class joint: at the
  100 kg / 1.8 m reference, ~49 kg sits above an L5/S1-equivalent
  waist with CoM 0.34 m above it, a 45° bow needs 116 Nm of pitch
  torque, and bowing with 10 kg at arm's length needs 185–196 Nm —
  the same bracket as the 200 Nm knee anchor, corroborated by the
  only vendor waist torque found anywhere, Unitree's ~220 Nm H1-2
  rating. Every working machine surveyed uses 1–3 waist DOF in a
  rigid torso (Valkyrie/HRP-5P/Justin/COMAN/iCub 3, TORO/Robonaut 2
  1, 1X NEO spine 2); the variation is range — HRP-5P 300° yaw,
  Atlas continuous rotation — not count. Multi-vertebra spines stay
  research-only and are bought with actuator count (Kenta 10 joints
  / 40 muscles, Kenshiro 11 spine DOF / 76 trunk muscles, ECCE
  four-vertebra chain); the one recent load-bearing compliant
  column, Flexinoid (2025, five tensegrity vertebrae, 2 motors,
  −30°/+65° flexion), is a ~15 kg payload demonstration with
  locomotion explicitly out of scope. Two couplings get numbers:
  a tendon routed 80 mm from the spine axis changes length ~63 mm
  over a 45° bend, so waist crossings belong at the neutral axis or
  in symmetric pairs; and a 12 kg battery moved pelvis→chest raises
  CoM 48 mm and adds 1.92 kg·m² (~30% of HAT pitch inertia), so
  heavy mass belongs low. Tendon-driven waist pitch re-imports
  human-style compression (3,920 N at a 50 mm offset for the
  bow-and-carry case) that a rotary actuator with a brake avoids.
  Recommendation: rigid pelvis + rigid chest, actuated pitch+yaw
  waist (≥250 Nm pitch peak), passive damped lockable roll flexure,
  battery and hip motors in the pelvis, lattice shell as pinch
  cover only, breathing as a separate shell actuator; compliant
  column demoted to a Phase 2 bench track gated on three
  measurements. 42 sources cited, all opened/read (research via
  subagent); parent recomputed the segment first moment, bow/carry
  torques, extensor compression, tendon excursion, battery
  CoM/inertia, bearing couple, pinch force, fall energy, and
  scaling table independently (all match), verified every source
  is cited in the body, ran a PII scan (clean), and spot-checked
  Unitree's waist torque, the Flexinoid paper, and 1X NEO's spine
  DOF live. Flagged in-doc: waist DOF/torque unpublished for
  Figure 02/Optimus/Digit/Atlas and for most research humanoids,
  Apollo torso ranges are MuJoCo model limits not hardware,
  thoracic/cervical ROM and ISO/TS 15066 trunk limits are
  secondary reproductions, gaps G1–G8 and bench experiments E1–E6.
  No code changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 115 tests, OK. README linked. Disk: 59 GB free, above
  the 55 GB floor; text-only run, ~60 KB added; the untracked
  pre-existing draft in docs/ was left untouched and uncommitted.
  Push status: see verification commit below.
  Push verified: remote main
  a1258af8c211e992172802e99615815c487c6c33, message/date match
  local commit c443fd6; file confirmed on main via contents API
  (docs/spine-and-torso.md, 60,124 bytes). Note: a first push
  attempt passed an empty remote-parent sha (truncated JSON
  parse) and was refused 422 not-a-fast-forward — main never
  moved; the retry with the regex-extracted head landed.

- **2026-12-23 (Wed)** — Built the carrier schedule emitter: the code
  stage (steps 1–5 of §7) of the 2026-12-02 design note, taken because
  the braiding backlog was fully checked off. New `braid/schedule.py`
  (pure helpers, strict machine-profile loader, emitter, V1–V10
  validator that re-audits a document alone, `python -m braid.schedule`
  CLI), shipped placeholder profile `machines/diy-8gear-ring.json`
  (limits explicitly uncharacterised, no safety functions declared,
  tension null), and the §4.3 golden file
  `examples/round-yarn-tube-sleeve.schedule.json`. The worked table
  reproduces at its stated precision — take-ups 592.2 / 414.7 /
  290.4 mm/min at 35°/45°/55°, picks/min 96.0 in every segment,
  1,000 mm in 2.47 min, 23.1 m yarn, 237 picks — and a failed schedule
  is refused by `write_schedule` rather than written. Two rounding
  notes pinned by test: yarn per carrier is 1,441.4 mm unrounded
  (the design table's 1,442 mm sums segment-rounded figures), and the
  §7 jammed case (N = 48, f = 1.080) predates the centreline
  convention — at 1.0 mm thickness f falls to 0.982 and does not jam,
  so the test pins the no-thickness form. 0 new external sources (all
  numbers are the design note's own, re-verified arithmetically; its
  Sources section carries the citations). Tests:
  `python3 -m unittest discover -s tests` — 139 tests (115 prior +
  24 schedule), OK; pytest is not installed on this VM, the stdlib
  runner is the repo standard. `braid` package version 0.3.0; spec
  stays v0. README and `docs/braid-spec.md` linked/sectioned; design
  note addendum records what landed and what (step 6, Q1–Q8) did not.
  Disk: 58 GB free, above the 55 GB floor; text/code only. The
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted. Push status: see verification commit below.
  Push verified: remote main
  c07be025980948dfed9aed0a0af3abd21cc502a0, message/date match
  local commit 49a074f; file confirmed on main via contents API
  (braid/schedule.py, 29,779 bytes).

- **2026-12-24 (Thu)** — Added `docs/evaporative-skin-hot-room.md`:
  the skin/power/thermal backlog was complete, so this takes the
  evaporative-skin / hot-climate open question from §5 of the
  power-thermal budget. The job is narrower than "sweating body":
  passive dry rejection at 37 °C skin falls from 237 W at 21 °C
  room to 104 W at 30 °C and 74 W at 32 °C, so against the
  ~235 W reference draw the evaporative booster only owes
  50–200 W, and only in warm rooms — off is the normal state.
  Water arithmetic corrected: latent heat at skin temperature is
  2,426 kJ/kg (Gagnon et al. calorimetry), not the budget note's
  boiling-point 2,257, so 100 W costs 0.148 kg/h and a 1–2 L
  reservoir covers a hot day. Flux is not the limit — need is
  0.005–0.05 W/cm² vs ~0.9 W/cm² cited for Kengoro's porous
  skeleton and 0.375 W/cm² heater density in a 2026 gated cooler
  — but vapour-pressure gradient is, so humid heat collapses the
  mechanism and load-shedding behaviour is the fallback.
  Architecture verdict: hidden zoned wick panels fed by the
  coolant loop, dry touch skin, active gating (published
  autonomic materials trigger at 30 °C / 35.7 °C, at or below
  skin service temperature, so they would sweat whenever warm),
  hydrogel buffers only for joint peak-shaving. Hygiene is a
  design constraint, not an afterthought: the network lives at
  30–37 °C, inside CDC's 25–42 °C Legionella growth range, so
  no aerosol, drainable/dryable, replaceable wet parts, no dead
  legs. 10 sources cited, all opened/read (two 2026 papers
  abstract-level, flagged); worked arithmetic recomputed
  independently. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 139 tests, OK. README
  linked. Disk: 58 GB free, above the 55 GB floor; text-only
  run, ~21 KB added; the untracked pre-existing draft in docs/
  was left untouched and uncommitted. Push status: see
  verification commit below.  Push verified: remote main
  0dcd83b4e4f7c63aa5d96ce23e39ba971449032b, message/date match
  local commit 633e134; file confirmed on main via contents API
  (docs/evaporative-skin-hot-room.md, 21,149 bytes).

- **2026-12-25 (Fri)** — Added
  `docs/imu-vestibular-balance-sensing.md`: the sensing & control
  backlog was complete, so this takes the uncovered inertial gap —
  no prior note covers balance sensing. Headline: balance needs low
  latency, honest calibration, and contact correction every step,
  not navigation grade — at a 0.32 s unstable time constant
  (√(L/g), L ≈ 1 m) an 8 °/hr bias-instability gyro drifts only
  ~0.0009° per 0.4 s step, while an uncalibrated ±0.5 °/s zero-rate
  offset drifts 0.2°. Best consumer MEMS (2.8 mdps/√Hz gyro,
  60–70 µg/√Hz accel) already sit below the balance noise floor;
  what calibrated modules sell is printed bias stability
  (ADIS16545-1: 0.5 °/hr), alignment, and temperature/vibration
  characterisation. One pelvis IMU is the published humanoid norm
  (Atlas research version: tactical pelvis IMU, 333 Hz estimator;
  Berkeley: torso cellphone-grade part); feet IMUs earn their place
  on contact timing, head IMU on gaze; iCub's head compass was
  reported noisy and of scarce utility — no magnetometer in the
  balance path. Estimator verdict: contact-aided invariant EKF as
  the state of the art, Pronto-style EKF as the deployed pattern,
  Mahony-class filter as an independent sanity layer. Foot force
  beats IMU-only contact detection (98.44% sim vs 77.12% hardware
  for a momentum observer); pressure insoles give CoP to ~3–8 mm
  RMSE with 20–60 ms event errors. Soft-tissue mounting is
  disqualifying for the balance IMU (25–50 Hz mount resonance sits
  in the control band) — rigid skeleton mount required. Worked
  capture-point error budget ~1.9 cm RSS; costed five-IMU set
  ~US$165 consumer-tier. 43 sources cited, all opened/read
  (research via subagent; parent recomputed the time constants,
  drift figures, and RSS budget independently, verified every
  source is cited in the body, ran a PII scan (clean), and
  spot-checked the ICM-42688-P noise figures live against the
  datasheet). Unverified items flagged in-doc: IMU model/rate for
  current commercial humanoids (vendors do not publish them),
  several bias-stability figures, two estimator-code licences;
  gaps G1–G8, bench experiments E1–E9. No code changed; tests run
  anyway: `python3 -m unittest discover -s tests` — 139 tests, OK.
  README linked. Disk: 58 GB free, above the 55 GB floor;
  text-only run, ~46 KB added; the untracked pre-existing draft
  in docs/ was left untouched and uncommitted.
  Push verified: remote main
  3be89223f66d3f7c41b3e896f712e3945b80b438, message/date match
  local commit 59f7fed; file confirmed on main via contents API
  (docs/imu-vestibular-balance-sensing.md, 45,501 bytes).

- **2026-12-26 (Sat)** — Added
  `docs/cybersecurity-protection-against-corruption.md`: the
  landscape & safety backlog was complete, so this closes the
  EN 50742:2026 scope gap the Dec 19 status check left open.
  From a catalogue preview of the prEN text (flagged as draft
  evidence, ratified text unread): scope covers hardware
  interfaces, software, and data that could influence safety,
  across the full lifecycle; Approach A stands alone, Approach B
  builds on EN IEC 62443-3-3/-4-1/-4-2; threat assessment after
  the ISO 12100 risk assessment, eliminate-then-mitigate-then-
  compensate, target likelihood explicitly irrelevant; SRSL0–3
  per safety function; intervention evidence with five-year,
  tamper-protected, automatically collected tracing logs.
  Machinery Regulation Annex III 1.1.9/1.2.1 read in full on
  EUR-Lex (connection must not create a hazard, identified and
  protected compliance-critical software, intervention evidence,
  five-year tracing log, one-year self-evolving decision
  records); CRA dates (reporting from 11 Sep 2026, full
  application 11 Dec 2027), ISO 10218-1:2025 threat-assessment
  clause via manufacturer summary, IEC 62443 SL1–SL4, and the
  FCC's 28 Jul 2026 Covered List addition for foreign-produced
  advanced robotic devices mapped alongside. Exploit record as
  the threat baseline: UniPwn (hardcoded fleet BLE keys, shell
  injection via Wi-Fi fields, root, wormable — Sep 2025), G1
  static-key encryption and undisclosed telemetry, and
  CVE-2026-27509 unauthenticated DDS publishing arbitrary Python
  executed as root (Feb 2026). Worked SRSL table for the
  reference body (envelope limits, thermal ceilings, mode
  selection, BMS parameters at SRSL3; calibration and log
  integrity at SRSL2; learned-controller outputs need no SRSL
  if the envelope boundary holds) and twelve design rules
  (separate safety compute, per-device identity, signed
  everything, SROS2 Enforce, telemetry off by default, debug
  interfaces dead at manufacture, disclosure process with a
  clock). 15 sources cited, all opened/read; gaps G1–G6 and
  bench experiments E1–E5 flagged, incl. OJ citation
  restrictions unchecked until after 31 Dec 2026. No code
  changed; tests run anyway: `python3 -m unittest discover
  -s tests` — 139 tests, OK. README linked. Disk: 55 GB free,
  at the 55 GB floor — text-only run, ~29 KB added; the
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted. Push status: see verification commit below.
  Push verified: remote main
  29f4d22761bba3bf216da7ba97d2c847b546b25f, message/date match
  local commit a6b48d1; file confirmed on main via contents API
  (docs/cybersecurity-protection-against-corruption.md, 28,545
  bytes).

- **2026-12-27 (Sun, build & verify — artificial muscles)** — Built
  the knee-extensor note as executable code: new `actuators/`
  package (`knee.py`, `__init__.py`, `__main__.py`) computing every
  arithmetic figure in `docs/knee-extensor-problem.md` from the
  same inputs — demand conversions, stroke-filter rest lengths,
  per-class unit counts (electric, hydraulic `F = P·A`, McKibben,
  HASEL, DEA, TCP, SMA), and the §4 summary table with counts
  computed, not typed — plus `tests/test_actuators.py` (23 tests)
  and a model note `docs/knee-extensor-model.md` with a
  note-number vs model-output validation table. Every worked
  figure in the note reproduces; the only systematic offset is
  excursion rounding (note 96 mm, model 96.3 mm; rest lengths
  <0.5% apart, no verdict moves). Four derived findings from the
  note's own inputs: (1) at the flexed MRI moment arm (36.2 mm at
  60°) the reference force rises 27% to 5,525 N — DEA 50 → 64
  units, HASEL 172 → 219, SMA 125 → 158 wires, and one DMSP-40's
  margin falls 38% → 9%, so tendon designs must size at the
  flexed arm or hold the arm near 46 mm as a stated requirement;
  (2) at the measured DMSP derating (235/630 N = 37%, extrapolated
  to the DMSP-40 and labelled as such) one muscle gives ~103 Nm,
  so the honest McKibben planning count is 2 units at ~3% margin,
  not 1 at 38% — the mid-stroke curve is the decisive measurement;
  (3) lever penalty in a 400 mm package priced: TCP ×1.15 (×1.02
  even at 450 mm — "borderline" made exact), DEA ×2.19, HASEL
  ×2.41, SMA ×6.02, McKibben ×1.00; levered counts 110 / 414 / 748;
  (4) body-mass ceilings at 2.0 Nm/kg: 4× AK10-9 peak caps at
  106 kg, one DMSP-40 at 138 kg (109 kg at the flexed arm). 0 new
  external sources (all inputs are the note's, re-verified
  arithmetically; its Sources section carries the citations).
  Tests: `python3 -m unittest discover -s tests` — 162 tests
  (139 existing + 23 new), OK. `python -m actuators` prints the
  tables and findings. No backlog item checked off — the
  artificial-muscles backlog's one open item (LT-PAM data sheet)
  is a Monday research item; this is the Sunday build serving
  that workstream (next Sunday rotates to the 3D body plan).
  README linked. Disk: 84 GB free, above the 55 GB floor;
  text/code only, ~35 KB added; the untracked pre-existing draft
  in docs/ was left untouched and uncommitted.
  Push verified: remote main
  1b6967ca09e21c61972b3b8b50f0f27b41213079, message/date match
  local commit 8e9aa22; file confirmed on main via contents API
  (docs/knee-extensor-model.md, 6,179 bytes).

- **2026-12-28 (Mon)** — Added
  `docs/lt-pam-replication-data-sheet.md`: the LT-PAM backlog item,
  closing the artificial-muscles backlog. Naniwa et al. HardwareX
  27 (2026) e00824 read in full; Zenodo record checked live (v3,
  nine files, CERN-OHL-P-2.0 design files + CC BY 4.0 docs).
  Headline correction: the quotable 600–800 N rupture / ≈400 N
  working load are tensile limits of the actuator body, not
  generated force — the paper tabulates no blocked-force number,
  and the Chou–Hannaford model at the measured θ₀ = 32°,
  D = 10 mm gives ≈194 N blocked at 0.6 MPa falling to ≈129 N at
  9.5% contraction and ≈36 N at 25% (upper-bound estimate,
  friction/bladder losses omitted; consistent with the paper's
  200 N cyclic operating point). Loaded stroke is ≈14.6 mm
  (≈9.7% of the 150 mm reference), not the unloaded 25%; >9,000
  cycles is a censored test with endpoint drift +28%/+14%, not a
  lifetime. Cost audited: ¥605 metered material vs the ≈¥800/US$5
  headline; first-build purchase units ¥2,029 plus ¥2,290 crimper,
  printer, regulator, and 0.8 MPa air. Knee bundle recount with
  the right column: 34 units at 129 N for 4,348 N (not 11 at
  400 N), ≈990 mm contractile length for 96 mm excursion at the
  loaded stroke fraction, litre-scale free air per full stroke —
  air supply, not muscle cost, is the scaling budget. Gaps
  G1–G8 flagged, incl. no tabulated generated force, no unit
  mass, single-fabricator reproducibility, untested bundles.
  5 sources cited, all opened/read. No code changed; tests run
  anyway: `python3 -m unittest discover -s tests` — 162 tests, OK.
  README linked. Disk: 83 GB free, above the 55 GB floor;
  text-only run; the untracked pre-existing draft in docs/ was
  left untouched and uncommitted. Push status: see verification
  commit below.  Push verified: remote main
  76d4e6b2aedda1c3db1d2c573706db17c00ba843, message/date match
  local commit 274ae0d; file confirmed on main via contents API
  (docs/lt-pam-replication-data-sheet.md, 15,924 bytes).

- **2026-12-29 (Tue)** — Added `docs/head-and-face.md`: the head &
  face backlog item, answering the research map §2.10 questions.
  Human demand is ~30 muscle-based FACS action units (44 total),
  not one motor per muscle; published expressive heads cluster at
  15–36 face/head channels (Kismet 15, Affetto 16 deformation
  units, Emo 26 actuators, Ameca 27 head DOF, Sophia ~36 head+neck
  on inconsistent secondary totals). Measured ceiling (Schwarz et
  al. 2026, n=40, Ameca): surprise recognised by 65% and fear
  57.5%, but anger 12.5% and disgust 22.5% against 65%/60% for the
  human originals — wrinkle/press expressions fail on skin
  coupling, not channel count; speech plus motion rescues
  recognition. Blink duty is a fatigue specification: 15–20/min
  is 5.26–7.01M cycles/year at 16 h/day, and no vendor or paper
  found publishes eyelid/face actuator life or skin fold fatigue
  (gap G1). Jaw splits in two: speech needs 1 pitch DOF plus lip
  channels (Columbia 2026 spends 10 DOF on lips+jaw and still
  struggles with closure), chewing is 100–300 N at the molars —
  biting jaw explicitly deferred. Ears: 2 DOF/side (swivel +
  tilt-flatten) captures the readable signal on animal-form heads;
  ball-pivot loosening under gravity is the documented failure.
  Noise barely published: ≤30 dB(A) cable-driven head is the solid
  anchor. Worked sizing at 1.8 m / 100 kg: head+neck budget
  6.94 kg, Phase 1 allocation ≈5.35 kg; neck static pitch ≤5.89 Nm
  human-form, muzzle offset 4.91 Nm continuous animal-form;
  proposed neck peaks 20/12/8 Nm pitch/roll/yaw; 18 skin channels
  + 3 gaze + 4 ears + 3 neck = 28 actuated DOF; face power ~12 W
  peak expression, smart-servo standby (0.48 W × 18 ≈ 8.6 W)
  would dominate if chosen. Recommendation: micro servos in skull
  + linkage levers + magnetic replaceable silicone skin (Emo
  pattern) with cast-in fold lines, 3-channel gaze with eye
  cameras, per-unit face calibration, six bench experiments from
  the single-expression coupon. 65 sources cited; 5 read as full
  text/page (FACS PMC, Schwarz 2026 PMC, Engineered Arts specs,
  Ishihara 2021 PMC, iCub3 arXiv), ~15 abstract/record, rest
  search-extract/secondary — weaker read depth than recent notes,
  flagged in place where load-bearing. Parent spot-checked live:
  Ameca specs (61 DOF total, head 27, neck 5, 8 MP eye cameras,
  400 W) and Schwarz recognition percentages match exactly;
  citation integrity verified (65 listed, all cited, none dangling);
  §8 arithmetic recomputed independently (blink cycles, neck
  torques, inertia, mass/power sums all match); two internal
  inconsistencies corrected before filing (key-finding channel
  list now matches §8.3; §8.2 actuator-class wording). Gaps
  G1–G10 flagged, incl. Hanson/Frubber figures unverified
  (vendor site returned nothing; secondary totals inconsistent)
  and InMoov CC BY-NC licence from secondary summary, not a
  LICENSE file. No code changed; tests run anyway:
  `python3 -m unittest discover -s tests` — 162 tests, OK.
  README linked. Disk: 80 GB free, above the 55 GB floor;
  text-only run, ~71 KB added; the untracked pre-existing draft
  in docs/ was left untouched and uncommitted. Push status: see
  verification commit below.
  Push verified: remote main
  1ea86115ec75c548010c12dcee587de2977b93e6, message/date match
  local commit a944fab; file confirmed on main via contents API
  (docs/head-and-face.md, 71,001 bytes).

- **2026-12-30 (Wed)** — Added
  `docs/braid-termination-end-finishing.md`: the braid-termination
  backlog item, closing the braiding backlog. Finishing (whipping,
  seizing, lock-stitching, heat-seal, tape, heat-shrink — no axial
  load) kept apart from termination (splice, clamp/crimp/swage over a
  plug, potted socket, capstan wrap — measured by efficiency).
  Tendons: splice first (Samson Class II 90–100%, Marlow ~90%),
  knots derate to ~50% PET/nylon, ~40% HMPE/LCP, ~30% aramid; bury
  length at 21× diameter per fid can exceed a finger tendon's whole
  run, and lock stitching is mandatory against slack creep. Sleeves:
  Festo crimps a reinforced sheath with integrated adapters and
  defines nominal length between connections; hose clamps cut
  bladders at the sealing edge (RoboSoft 2024 self-sealing end-cap
  held 620 kPa over 8 h leak-free — a seal result, not pull-out);
  swaging distributes clamp pressure for fatigue life. Worked at the
  4,348 N knee reference: a 40 mm sleeve clamped over 25 mm needs
  13.8 MPa mean radial pressure at μ=0.1 (4.6 MPa at μ=0.3), falling
  to 3.5/1.2 MPa at 100 mm — lengthen before tightening, react
  against a rigid plug. Potting: wire-rope resin sockets rate 100%
  efficiency, but that figure does not transfer to UHMWPE, whose
  inert surface bonds poorly to epoxy (plasma raised interfacial
  shear 143–181% in 2025 microbond tests); required mean shear is
  modest (0.35–1.38 MPa for a 40 mm sleeve at 25–100 mm) if resin
  reaches every yarn, so fanning/cleaning procedure decides. Capstan
  wrap as the adjustable termination: ~2 turns at μ=0.3, ~6 at
  μ=0.1, ~12 at μ=0.05 to hold 4,348 N on a 100 N tail clamp. Five
  bench tests specified (clamp pull-out, potted pull-out, home
  splice efficiency, finish flex durability, clamp-edge bladder
  damage) and `.braid` v1 termination fields proposed (type, finish,
  termination vs active length, efficiency with basis, proof load).
  16 sources cited; manufacturer pages and the RoboSoft paper opened
  and read, rest search-extract/abstract. No code changed; tests run
  anyway: `python3 -m unittest discover -s tests` — 162 tests, OK.
  README linked. Disk: 77 GB free, above the 55 GB floor; text-only
  run; the untracked pre-existing draft in docs/ was left untouched
  and uncommitted. Push verified: remote main
  a2b6a8e76f9fde6f813bf87baa1e44472954ccf7, message/date match
  local commit 541f3be; file confirmed on main via contents API
  (docs/braid-termination-end-finishing.md, 18,851 bytes).

- **2026-12-30 (Wed, service standard)** — Added and then revised
  `docs/open-body-service-standard.md` as draft v0.1: owner- and
  independent-repairer serviceability for synthetic bodies, stated
  as numbered requirements with verification methods. Coverage:
  removable panels/skin/armour and access paths; named standard
  fasteners, torque/preload, threadlocker/adhesive rules, and
  stripped-fastener extraction; published interfaces, modular
  boundaries, manufacturing packages, BOMs, materials, tolerances,
  substitutes, and fabrication files; repair manuals with routing,
  pinouts, calibration, and reassembly checks; plain-language fault
  legibility at the time of failure, fail-soft load shedding,
  drift/uncertainty logging, and controlled power-loss behaviour;
  offline diagnostics, firmware rollback/recovery, and owner-held
  keys; parts availability, consumables, inspection intervals, and
  reject criteria; battery/high-voltage/pressure/thermal/stored-
  energy controls without technician-only trapdoors; S1–S3 service
  classes with depot-only S4 rejected for serviceable parts; a
  documentation-package checklist; and a failure-case template with
  seven normative cases and acceptance tests — muscle-bundle
  rupture under load, power loss mid-stand/step, sensor drift or
  tendon stretch, connector/cable/fastener failure, actuator
  thermal runaway, stale post-repair calibration, and armour/skin
  damage. External factual context is limited to three opened
  sources on first home-humanoid deliveries and listed pricing;
  the requirements themselves are normative project requirements,
  and unsettled parameters remain marked open. README linked and
  backlog item checked. Doc-only change; no code changed and no
  code tests were run. Checks: finished document read back,
  Markdown links in the changed files resolved, `git diff --check`
  passed, and the standard was scanned for private names and
  placeholder text. Disk: 77 GB free, above the 55 GB floor; the
  untracked pre-existing draft in docs/ was left untouched and
  uncommitted. Push verified: remote main
  fe142915fb5a1bff479ab048ec4c8e0fb7a1312b, tree
  b05d932eb5695a9d7e081678428b01ec3c9858bb, message/date match
  local commit 5516d77; file confirmed on main at
  `docs/open-body-service-standard.md` (39,639 bytes).

- **2026-12-30 (Wed, service standard v0.2)** — Revised
  `docs/open-body-service-standard.md` from draft v0.1 to v0.2 after
  review against the seven normative failure cases. The review found
  the cases faithful but identified circular pass criteria as the
  main weakness: a manufacturer could publish lax limits and pass
  only itself. V0.2 adds §0 anti-circularity floors by body class
  (B1 partial, B2 human-scale mobile, B3 large/load-bearing) with
  units and test conditions; caps degraded mode under OBS-4.7
  (≤50% rated continuous force/speed, ≤7 days and ≤10 power-ups,
  re-warning at each power-up, logged confirmations, no silent
  renewal); anti-gerrymanders S3 hazard-controlled unit swaps with
  hazard-justified boundaries and published mass/price fractions
  against a 10% presumptive ceiling; makes per-bundle/group thermal
  sensing the default with a coupling-argument exception and
  dead-sensor unknown-and-derated behaviour; gives parts/licence
  terms teeth (ten-year parts/support floor from last sale,
  manufacturing-package escrow released on discontinuation,
  insolvency, support expiry, supply failure, or abandonment,
  irrevocable royalty-free repair manufacture, patent non-assert,
  third-party spares allowed, openness substitution only where it
  genuinely removes dependence); shapes drift requirements
  (physical units, derating curve not cliff, detection within three
  qualifying reference contacts, lifetime history); requires
  consumable life to state duty profile, load, environment,
  counting method, end-of-life criterion, and percentile; and adds
  §12 conformance evidence (witnessed or independently reproducible
  evidence for FC-1/FC-2/FC-5/FC-6, every-unit self-test/fault-path
  checks, per-batch fault-injection sampling). Smaller fixes:
  access-panel cycle life tied to expected service frequency;
  certificate/licence/subscription expiry cannot defeat offline
  operation or repair; fault legibility includes non-visual and
  non-speech channels; FC-8 added for total sensor loss or false
  contact; spares-basket price published at sale. README summary
  and backlog item updated to v0.2/eight cases. Doc-only change; no
  code changed and no code tests were run. Push status: see
  verification entry below.
  Push verified: remote main
  2ffd4d787f312ed5b87cd73c7b35ad5faab92356, tree
  6e80e54537a0945078005bf45a5b317af2a837be, message/date match
  local commit 5249f9a; file confirmed on main at
  `docs/open-body-service-standard.md` (60,216 bytes). Checks:
  revised document read back, Markdown links in changed files
  resolved, `git diff --check` passed, added lines scanned for
  private names and placeholder text, disk 77 GB free, and the
  untracked pre-existing draft in docs/ left untouched and
  uncommitted.

- **2026-12-30 (Wed, service standard v0.3)** — Revised
  `docs/open-body-service-standard.md` from draft v0.2 to v0.3 after
  review diffing v0.2 against v0.1. The review confirmed the
  anti-circularity spine (limits fixed before testing, failures kept,
  worst unit not hidden by averages) and identified remaining gaming
  routes. V0.3 anchors rated continuous force and rated speed
  (OBS-0.5–OBS-0.7): sustainable indefinitely without derating at the
  highest stated operating ambient, rated speed under a stated
  reference load, steady-state test conditions published before
  testing, and every percentage-of-rated ceiling using those anchored
  denominators rather than peak, stall, no-load, or
  favourable-condition figures. Aggregate S3 dependence is bounded
  (OBS-8.1–OBS-8.3): aggregate mass/price fractions over all fitted
  S3 units against a 25% draft presumptive ceiling, routine-repair
  S3 crossing counts for common repairs, and an anti-slicing rule so
  one depot assembly cannot be divided into nominal S3 units.
  Degraded-mode renewal now requires changed physical state, a repair
  attempt, or recalibration with evidence; paperwork-only renewal
  fails, total degraded days per fault are draft-capped at 21 per
  rolling 12 months, and renewals escalate warning/inspection. §0
  states plainly where body class changes numbers and where it does
  not yet; B3 draft values are stricter first for degraded force/
  speed/duration, dead-sensor derating, collapse evidence, and
  witnessed evidence. Escrow must be named, funded/insolvency-proof,
  periodically completeness-audited against OBS-2.5, and releasable
  without court action; unfunded or unaudited escrow is
  non-conformance. The spares basket gains a minimum composition
  (highest-wear consumables, one most-expensive S3 unit, battery,
  FC-1–FC-8 repair parts) with validity and labour/shipping/tax/
  tooling/consumable exclusions in a table. Witness independence
  exclusions/disclosure and raw-data retention for the support period
  are required. README and backlog updated to v0.3. Doc-only change;
  no code changed and no code tests were run.
  Push verified: remote main
  176486debcd058611ca3f39f07b9424c1f098ea6, tree
  5365f35fa379c19cb411d217239a5c37a3e5e117, message/date match
  local commit 8256f03; file confirmed on main at
  `docs/open-body-service-standard.md` (72,825 bytes). Checks:
  revised document read back, Markdown links in changed files
  resolved, `git diff --check` passed, added lines scanned for
  private names and placeholder text, disk 77 GB free, and the
  untracked pre-existing draft in docs/ left untouched and
  uncommitted.

- **2026-12-30 (Wed, service standard v0.4 + reference body)** —
  Revised `docs/open-body-service-standard.md` from draft v0.3 to
  v0.4 after review diffing v0.3 and identifying remaining
  denominator gaming, and added
  `docs/reference-body-service-walkthrough.md`, a paper exercise
  with invented, labelled numbers instead of another prose-only
  pass. V0.4 defines fraction denominators (OBS-0.8): body-only
  transaction price unbundled from services/accessories/
  subscriptions, functional mass excluding packaging and
  non-functional padding while counting declared stability
  ballast, all fractions against a named versioned reference
  configuration with the lower denominator governing buyer
  claims. Steady state gains a floor shape (OBS-0.9): draft
  60-minute hold after equilibrium, hottest point changing
  ≤1 °C over the final 30 minutes, delivered force/speed within
  ±2%, ambient measured at the body, and supply state
  representing sold operation. Provisional status expires
  (OBS-0.10): every provisional excess/deviation/escrow
  deficiency is registered with extent, evidence, cure plan,
  and expiry at the earlier of a date or named revision, after
  which claims drop to non-conforming. The B3 degraded cap is
  paired with a maker parts duty (OBS-4.7): supply failure
  inside the window extends the cap day-for-day at maker cost,
  logged against the maker and not charged to the wearer's
  annual allowance, safety ceiling unchanged. Escrow audit
  cadence is deposit, each revision, and at least every two
  years, draft 30-day cure then provisional expiry, pooled
  escrow only with per-model segregation (OBS-6.8). The
  walkthrough defines invented B3 reference body RB-1/R1
  (112.0 kg functional mass, $48,000 body-only price, aggregate
  S3 21.0% by mass and exactly 25.0% by price, spares basket
  $10,525 = 21.9% of body-only price), walks FC-1–FC-8 with
  behaviour/report/repair/calibration/degraded accounting/
  evidence/verdict, and records twelve requirement collisions;
  clear fixes (basket double-counting, denominator padding,
  ballast, supply-state testing, distrusted drift references,
  provisional-revision delay) were fed back into v0.4, while
  combined FC-1→FC-5 thermal sequencing, B3 extension limits,
  basket validity/indexation, and witness/batch administration
  remain open. README and backlog updated to v0.4. Doc-only
  change; no code changed and no code tests were run.
  Push verified: remote main
  ebe2e2fcd130258fff35cd6bfebe49313e90738f, tree
  f41e73e42cb75c0f3787878f3d41d463c2876ad0, message/date match
  local commit 680aa75; files confirmed on main at
  `docs/open-body-service-standard.md` (84,225 bytes) and
  `docs/reference-body-service-walkthrough.md` (22,680 bytes).
  Checks: revised standard and walkthrough read back, Markdown
  links in changed files resolved, `git diff --check` passed,
  added lines scanned for private names and placeholder text,
  walkthrough arithmetic checked (mass, S3 fractions, spares
  basket, degraded ceilings), disk 77 GB free, and the
  untracked pre-existing draft in docs/ left untouched and
  uncommitted.

- **2026-12-30 (Wed, service standard v0.5 + C13)** — Revised
  `docs/open-body-service-standard.md` from draft v0.4 to v0.5 and
  updated `docs/reference-body-service-walkthrough.md` after review
  verified the walkthrough arithmetic, found denominators mostly
  closed, and identified missing collision C13: degraded ceiling
  versus minimum safe function. V0.5 pairs every degraded ceiling
  with a published minimum safe-function floor by body class,
  joint/subsystem, posture, and load (OBS-4.10); if the ceiling is
  below the standing/stepping floor, the body transitions to a
  supported safe state (seated, braced, lowered, externally
  supported, or summon-help) rather than standing/stepping below
  the floor or exceeding the ceiling for ordinary operation, and
  any safety-manoeuvre allowance must be explicit, bounded, logged,
  and tested or it is prohibited. FC-1 and FC-6 acceptance tests
  now include load-bearing posture at the degraded ceiling and
  transition to/holding of the supported safe state. Fault-episode
  identity is defined by part/subsystem plus failure mode with
  anti-splitting rules and per-subsystem annual caps (OBS-4.11);
  simultaneous faults take the most restrictive ceiling, accrue
  calendar time once for the body while every episode/subsystem
  cap accrues, report every fault with the combined limit, and
  escalate to a supported safe state below the floor (OBS-4.12).
  Reference-configuration ageing is governed by OBS-0.11:
  conformance fractions assessed at sale and revision, buyer-claim
  and disclosure denominators distinguished, spares basket indexed
  by a stated method after validity, general inflation alone not
  retroactive failure, and maker increases beyond index disclosed
  and restated rather than hidden. OBS-6.7 now requires a plain
  buyer sentence stating basket price, percentage of body-only
  price, validity/indexation, and exclusions together without
  softening. Walkthrough updates use invented labelled numbers:
  RB-1 knee degraded ceiling 147 N·m against invented standing
  floor 165 N·m, stepping floor 210 N·m, transition-to-seated/
  braced floor 120 N·m, and seated/braced hold floor 60 N·m, so
  RB-1 is seated/braced only in degraded mode and fails on paper
  if claimed as standing/stepping degraded; basket buyer sentence
  states $10,525 = 21.9% of the $48,000 body-only price, more than
  one fifth again, with invented validity/exclusions; ageing,
  episode-identity, and simultaneous-fault examples added; C13
  added to the collision table (thirteen collisions), with C4, C7,
  and C10 resolutions updated. README and backlog updated to v0.5.
  Doc-only change; no code changed and no code tests were run.
  Push verified: remote main
  575cfcc5d32ec0eede1b82e260ad3761c7728ae9, tree
  fdb4c62abb45099124562a0fb2438b3ef9f89a29, message/date match
  local commit 964f9f51; files confirmed on main at
  `docs/open-body-service-standard.md` (98,254 bytes) and
  `docs/reference-body-service-walkthrough.md` (29,176 bytes),
  blob SHAs matching the local commit. Checks: revised standard
  and walkthrough sections read back, Markdown links in changed
  files resolved, `git diff --check` passed, added lines scanned
  for private names and placeholder text, walkthrough arithmetic
  checked (degraded ceiling against safe-function floors, basket
  percentage and indexation), disk 76 GB free, and the untracked
  pre-existing draft in docs/ left untouched and uncommitted.

- **2026-12-30 (Wed, service standard v0.6 + knee bench protocol)** —
  Revised `docs/open-body-service-standard.md` from draft v0.5 to
  v0.6, updated `docs/reference-body-service-walkthrough.md`, and
  added `docs/knee-bundle-bench-protocol.md` after review judged
  C13 closed in shape with values open, OBS-4.11/OBS-4.12 clean,
  structural holes done, and calibration questions remaining —
  prose having done what prose can, the next step is bench numbers
  for one subsystem. V0.6 closes three description-substitutes:
  OBS-4.13 requires every safe-function floor value to ship with
  its derivation model (posture geometry, body mass/distribution,
  carried load, surface/support assumptions, joint angles, moment
  arms, friction, uncertainty margins, sensitivity to largest
  inputs) in enough detail for independent recomputation, a floor
  without derivation failing as another denominator; OBS-4.14
  requires supported safe states specified and tested for
  no-chair, uneven-surface, and wearer-unable-to-assist cases,
  with hold duration, contact-pressure and thermal limits in
  shape with units and measurement points, summon-help
  power/communications endurance, and stated end-of-endurance
  behaviour; OBS-4.15 caps any safety-manoeuvre allowance in
  repetitions per fault episode and per rolling 12 months in
  addition to force/speed/duration bounds, requires plain-language
  wearer reporting of every use (a log entry alone is not a
  report), escalation with repetition, and degraded-accounting
  treatment. Conformance checklist grows to 25 items; §14 gains
  floor-derivation, safe-state endurance, safety-manoeuvre, and
  bench-calibration open parameters. The new knee-bundle bench
  protocol defines thermal-plus-drift measurement for one knee
  actuator/muscle-bundle subsystem: test-article definition,
  instrumentation accuracy/resolution/calibration, fixture and
  load path, ambient at the bundle, stored-energy/heat/load
  safety controls and abort criteria; thermal sequence (rated
  hold to steady state, derating curve, per-bundle detection,
  shared-sensor coupling, dead/implausible sensor injection,
  neighbour heating after FC-1 load shedding into FC-5, cooldown
  and repeatability); drift sequence (qualifying reference
  contacts, known offsets/length changes, drift under
  load/temperature/time, derating with uncertainty, owner
  recalibration without a proprietary jig, distrusted-contact
  handling, lifetime-history fields); safe-function floor bench
  inputs; data-sheet template with raw-data fields, units,
  timestamps, ambient, supply state, sensor identities,
  calibration state, fault injections, and retention; calculation
  rules (steady-state trend, derating percentages against anchored
  ratings, drift in physical units, uncertainty propagation,
  worst-unit reporting, pass/provisional/fail without circular
  limits); a worked example with invented labelled numbers only,
  explicitly not measured data; and prioritised open calibration
  questions. Walkthrough verdicts updated: RB-1 remains
  seated/braced only in degraded mode and is additionally
  provisional on floor derivation and safe-state environment
  specification. README and backlog updated to v0.6. Doc-only
  change; no code changed and no code tests were run.
  Push verified: remote main
  4e8f597f08a980aeb388b47e4c658307252e62b3, tree
  5b8e57db9838f5b6b0397de2f65d23585cbf2487, message/date match
  local commit 5ab5ab77; files confirmed on main at
  `docs/open-body-service-standard.md` (111,232 bytes),
  `docs/reference-body-service-walkthrough.md` (30,826 bytes), and
  `docs/knee-bundle-bench-protocol.md` (25,244 bytes), blob SHA
  matching the local commit. Checks: revised standard, walkthrough,
  and protocol sections read back, Markdown links in changed files
  resolved, `git diff --check` passed, added lines scanned for
  private names and placeholder text, worked-example arithmetic
  checked programmatically, disk 76 GB free, and the untracked
  pre-existing draft in docs/ left untouched and uncommitted.

- **2026-12-30 (Wed, service standard v0.7 + bench protocol
  amendments)** — Revised `docs/open-body-service-standard.md` from
  draft v0.6 to v0.7, revised `docs/knee-bundle-bench-protocol.md` to
  protocol v0.7 implementing standard v0.7, and updated
  `docs/reference-body-service-walkthrough.md` after review judged the
  three description-substitutes closed in shape, the protocol able to
  produce real numbers, and five protocol gaps remaining before
  hardware. V0.7 closes them: OBS-12.7 sets bench sample floors by
  claim type (draft five production-representative units for
  rating/floor claims, three for curve/shape claims, spanning lots
  where production exists, serial/lot recorded, selection and
  exclusions fixed before testing, worst unit governing) with n=1
  supporting provisional claims only, never full conformance for a
  population claim; the protocol adds a dynamic gait duty-cycle
  profile beside the static hold (torque/speed/angle versus time,
  cadence, stance/swing, rest, load, surface, ambient, supply),
  tied to OBS-6.2 consumable duty, with gait heating/drift reported
  against anchored ratings; OBS-12.9 requires a mandatory
  pre-registered trend-fit method with minimum samples/interval,
  instrument accuracy/resolution/repeatability distinguished,
  uncertainty propagated through the fit, dropout/outlier rules
  fixed before testing, and draft combined uncertainty at most one
  third of the tolerance judged or the trend claim is provisional;
  OBS-12.10 plus protocol step 4.11 add an ageing/cycle leg
  (thermal cycles, mechanical/gait cycles, calendar ageing where
  feasible, consumable wear state, pre/post thermal and drift
  measurements) with claims scoped to the age/cycle state tested
  and aged-hardware claims provisional without it; OBS-12.8
  requires timestamped pre-registration of criteria, sample
  selection, exclusions, fit methods, and pass/provisional/fail
  rules before first data, with cryptographic hash and escrow or
  equivalent tamper-evident deposit, amendments versioned and
  justified with dual-criteria reporting where verdicts could
  change. Worked example gains invented labelled sample-basis,
  gait RMS, trend-fit uncertainty, and ageing arithmetic; no
  measured data fabricated. Conformance checklist item 23 expanded;
  §14 gains sample-floor, pre-registration, trend-fit, gait-profile,
  and ageing-leg open parameters. README and backlog updated to
  v0.7. Doc-only change; no code changed and no code tests were run.
  Next step is hardware: first real knee numbers under the amended
  protocol.
  Push verified: remote main
  282daf01d48ee3669fd61835b5d073bce2b4dc21, tree
  516435451475acb99ab5ba0d6b645565f274697d, message/date match
  local commit c516ba56; files confirmed on main at
  `docs/open-body-service-standard.md` (118,447 bytes) and
  `docs/knee-bundle-bench-protocol.md` (36,104 bytes), blob SHAs
  matching the local commit. Checks: revised standard, protocol,
  and walkthrough sections read back, Markdown links in changed
  files resolved, `git diff --check` passed, added lines scanned
  for private names and placeholder text, worked-example arithmetic
  checked programmatically, disk 76 GB free, and the untracked
  pre-existing draft in docs/ left untouched and uncommitted.

- **2026-12-30 (Wed, service standard v0.8 + bench operational
  locks)** — Revised `docs/open-body-service-standard.md` from
  draft v0.7 to v0.8, revised `docs/knee-bundle-bench-protocol.md` to
  protocol v0.8 implementing standard v0.8, and updated
  `docs/reference-body-service-walkthrough.md` after review judged the
  standard and protocol ready for hardware, with an operational warning
  to encode before any real run. V0.8 adds OBS-12.11 shakedown: one
  exploratory unit runs the full sequence to prove fixture,
  instrumentation, timestamping, data pipeline, and abort behaviour
  before any claim-bearing sample is touched; shakedown data are
  excluded from conformance/rating/population claims, never count
  toward sample floors, and are kept in the record with anomalies
  reported on a new template (anomaly, sequence step, raw-data
  reference, fixture/instrumentation/pipeline/abort implication,
  disposition, protocol amendment, whether claim testing may proceed);
  claim testing starts only after anomalies are dispositioned, in the
  order shakedown, disposition, pre-registration, claim sample (draft
  five for rating/floor claims). OBS-12.12 freezes firmware, limit
  table, calibration constants, and safety thresholds across the
  claim-bearing sample, versions and hashes recorded per unit and run;
  a mid-sample change invalidates pooling and restarts
  pre-registration unless a pre-registered equivalence rule applies
  and is evidenced. OBS-12.13 sequences destructive or life-consuming
  steps — bundle release/cut, ageing/cycle leg, thermal abuse — last
  or on sacrificial units designated by serial in the
  pre-registration, with no silent replacement. Protocol gains the
  run-order locks, deliberate-abort shakedown proof, data-sheet run
  class/freeze/sacrificial fields, and calculation accounting for
  shakedown exclusion and freeze pooling. Stated prediction recorded
  without attribution: the first §14 open parameter expected to move
  from real knee numbers is neighbour-heating rate after load
  shedding, framed as a prediction to test, not a result.
  Conformance checklist gains item 26; §14 gains shakedown,
  equivalence, and sacrificial-provisioning open practice. README and
  backlog updated to v0.8. Doc-only change; no code changed and no
  code tests were run. Next step is hardware in the locked order:
  shakedown unit, anomaly disposition, pre-registration, then the
  claim-bearing sample.
  Push verified: remote main
  17060f03a55f8eea4af99b1318f685b3cad96901, tree
  15c177c9fe961a6cab677df17c2f14a048e02ae7, message/date match
  local commit 54ec3ce1; files confirmed on main at
  `docs/open-body-service-standard.md` (124,552 bytes) and
  `docs/knee-bundle-bench-protocol.md` (43,048 bytes), blob SHAs
  matching the local commit. Checks: revised standard, protocol,
  and walkthrough sections read back, Markdown links in changed
  files resolved, `git diff --check` passed, added lines scanned
  for private names and placeholder text, disk 76 GB free, and the
  untracked pre-existing draft in docs/ left untouched, unread, and
  uncommitted.

- **2026-12-31 (Thu)** — Added
  `docs/phase-change-thermal-buffer.md`. The skin/power/thermal
  backlog was fully checked off, so this took the next gap in the
  workstream: the materials update's flag that the power-thermal
  budget contains no phase-change material anywhere. Headline
  findings: PCM is a thermal capacitor, not a radiator — at an
  installed planning figure of 140 kJ/kg (240 kJ/kg pure HC grade
  derated for packaging, expansion void, and incomplete melting),
  absorbing the 100 W hot-room shortfall for one hour costs
  ~2.6 kg of torso buffer, and carrying the 27 °C-room shortfall
  all day would cost ~17.9 kg, so PCM covers hot intervals, not
  hot days. Recharge is the binding specification: a 28 °C bank
  can never refreeze in a 30 °C room, so the melt point must be
  chosen for the recharge environment (35 °C class plus docked
  cold plate). Pure paraffin at 0.2 W/(m·K) cannot ingest 100 W
  through a 6.4 mm packet (~47 W at a 3 K gradient over 0.5 m²),
  forcing thin pouches or graphite composites — which trade
  latent heat down to ~113 kJ/kg for 6.0 W/(m·K). Salt hydrates
  offer ~1.8× the volumetric density but carry incongruent-
  melting, supercooling, and cycling degradation. Microencapsulated
  PCM fabric (6.3 J/g at 8 wt% loading) buffers ~36 seconds of
  100 W excess at whole-body scale: touch-feel only, budgeted at
  zero cooling watts. Kilograms of paraffin in a soft body are a
  fuel load; expandable-graphite coating data (LOI 18.7% → 31.8%,
  peak heat release cut ~65%) bounds the mitigation. 9 sources
  cited, all opened/read. Doc-only change; no code changed, no
  tests to run. README linked. Push status: see verification
  entry below.
  Push verified: remote main
  9dee797c07f1741711d02f772bb267ce62b47bc3, message/date match
  local commit baefc65. Checks: `git diff --check` passed, disk
  72 GB free, and the untracked pre-existing draft in docs/ left
  untouched and uncommitted.

- **2027-01-01 (Fri)** — Added `docs/thermal-sensing-skin.md`.
  The sensing & control backlog was fully checked off, so this
  took the next gap in the workstream: thermal sensing is in the
  queue scope and assumed by the skin-heater note (element-bonded
  sensor, 39 °C software limit) but was never specified.
  Headline findings: one sensor per zone cannot serve both
  heater control and contact perception, because 3 mm of
  silicone is an ~84 s diffusion lag and a 0.8–2.3 K gradient
  at working fluxes, so the design is two NTCs per zone at two
  depths (element + ≤1 mm under the surface), which also makes
  heat flux and sensor-detach faults observable. Excitation
  must be pulsed or high-series-resistance: a stiff 3.3 V/10 kΩ
  divider dissipates ~260 µW in the thermistor, while 47 kΩ
  series gives ~25 µW at −12.7 mV/K. Lead resistance decides
  the field technology — 2 Ω of harness is 0.008 K on a 10 kΩ
  NTC but 0.5 K on a Pt1000 (3.9 Ω/K) — so platinum RTDs and
  ±0.1 °C digital ICs (TMP117/STS35 class, 2–4 I²C addresses
  per bus) become sparse reference nodes for in-place
  recalibration, not the field. Infrared is rejected for skin
  control: emissivity error alone misreads a 36 °C surface by
  0.3–2.1 K. Error budget after calibration ≈0.25–0.45 K,
  dominated by sensor depth, not part accuracy. 7 sources
  cited, all opened/read. Doc-only change; no code changed, no
  tests to run. README linked. Push status: see verification
  entry below.
  Push verified: remote main
  54daf84aa9314d844c41705ce321fabead484f42, message/date match
  local commit 7c644473; file confirmed on main at
  `docs/thermal-sensing-skin.md` (18,988 bytes). Checks:
  `git diff --check` passed, added lines scanned for private
  names, internal doc links resolved, disk 71 GB free, and the
  untracked pre-existing draft in docs/ left untouched and
  uncommitted.

- **2027-01-02 (Sat)** — Added
  `docs/eu-machinery-standards-list-2027-01-02.md`. The landscape &
  safety backlog was fully checked off, so this closed the open
  item the Dec 19 status note left: the final Official Journal
  text. Decision (EU) 2026/2813 was published 31 Dec 2026 and
  applies 20 Jan 2027 with Regulation (EU) 2023/1230; the
  Directive-era list does not carry over. Published-list shape
  (secondary counts of the annex, EUR-Lex fetch failed this
  session and that limit is stated in the doc): 793 references
  (1 type-A, 93 type-B, 699 type-C), 553 restricted, 388
  excluding Annex III 1.1.9 protection against corruption, 354
  excluding parts of 1.2.1 (tracing log + self-evolving control),
  236 excluding 1.2.6 power/communication failure, 59 already
  carrying withdrawal dates. Robot rows: EN ISO 13482:2014 cited
  (row 386, restricted on 1.1.9/1.2.1) while ISO 13482 edition 2
  was re-checked live and remains stage 60.00 under publication
  (© ISO 2027) — so the Jan 20 presumption route runs through
  the 2014 edition plus EN 50742:2026 (row 83, unrestricted) for
  corruption; EN ISO 10218-1/-2:2025 restricted, 2011 editions
  withdrawn 7 Sep 2028; no humanoid/legged entry anywhere, and
  the home-humanoid machinery-vs-appliance classification stays
  officially unresolved. Design-in-now: organise the technical
  file by Annex III point, build the five-year tracing log, keep
  the safety envelope outside any self-evolving controller, and
  evidence loss-of-power behaviour directly. 5 sources cited,
  all opened/read. Doc-only change; no code changed, no tests
  to run. README linked. Disk: 68 GB free, above the 55 GB
  floor. Push status: see verification entry below.
  Push verified: remote main
  b990b13db031084dcfe1f6c59a16c7bd11239111, message/date match
  local commit 3006ada; file confirmed on main via contents API
  (docs/eu-machinery-standards-list-2027-01-02.md, 11,146 bytes).
  Note: remote main had moved since the Jan 1 push (merged PRs
  #1/#2, head c96201d3); local history was synced first
  (55efa35, tree verified identical to remote) so the push did
  not revert the merged audit work. Checks: `git diff --check`
  passed, added lines scanned for private names, untracked
  pre-existing draft in docs/ left untouched and uncommitted.
