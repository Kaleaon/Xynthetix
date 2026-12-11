# Tendon Force Sensing — Measuring Tension in a Tendon-Driven Body

**Date:** 2026-12-11
**Status:** Research doc v1.0 — companion to
`sensing-proprioception-survey.md` (closes its gap **G4**: tendon force
sensing under-specified), `sensor-readout-electronics.md`,
`knee-extensor-problem.md`, and `safety-standards-personal-robots.md`
**Scope:** How to measure tendon tension in a synthetic body, worked at two
scales — a finger tendon (~50 N full scale) and the knee-extensor tendon
(4,348 N reference peak, ~6 kN sensor full scale). Methods compared from
primary sources: inline load cells, series-elastic deflection, bonded strain
gauges on flexures, fiber Bragg gratings (FBG), capacitive/piezoresistive
inline sensors, motor-current estimation, pulley/axle sensing, and
magnetic/Hall deflection readout. Prices are public list prices read
2026-12-11 where a vendor publishes one; where no price could be verified,
that is said plainly instead of estimated.

## Key findings (up front)

1. **Tendon tension is a control signal, not a diagnostic.** Every mature
   tendon-driven system found in this survey closes a loop on measured
   tension: the Shadow Dexterous Hand puts a force sensor on each tendon
   pair, resolves about 30 mN, and uses it locally for torque control [1];
   Tokyo's musculoskeletal humanoids (Kojiro/Kenshiro/Kengoro lineage) built
   their muscle modules around a load cell per tendon [3][4]; a 2025
   proprioceptive tendon actuator exists precisely because tension + length
   feedback is what makes the module controllable [3]. Biology agrees: the
   Golgi tendon organ sits in series with muscle fibres and encodes muscle
   force across the whole physiological range, not only at overload [27].
   A body without per-tendon tension sensing is flying its force control
   open-loop.
2. **The two scales want different sensors, and the knee is the easy one.**
   A finger tendon needs ~50 N full scale with ~0.05 N resolution in a
   few millimetres — that is the hard packaging problem, and the best
   published answer is a miniature flexure whose deflection is read
   optically or magnetically (13 × 7 × 6.5 mm, 200 N range, 9.9 mN
   resolution, 0.455 N RMSE [2]). The knee tendon needs ~6 kN full scale
   with ~6 N resolution (0.1% FS) — ordinary industrial tension load cells
   do this off the shelf at 0.1–0.25% nonlinearity [12][13], and there is
   room in a thigh to mount one. Nobody publishes kN-scale tendon tension
   sensing for humanoids (gap G1, §8) because at that scale it stops being
   a research problem and becomes a procurement problem.
3. **Where the sensor sits changes what it measures, by a factor friction
   controls.** Tendon–sheath friction follows a capstan law,
   T_distal ≈ T_proximal · e^(−μθ) while sliding [22][23]. At an assumed
   μ = 0.1 and a total wrap of π rad, only 73% of proximal tension reaches
   the joint; at μ = 0.2 and 2π rad, 28%. A proximal (motor-end) sensor
   therefore measures actuator effort; a distal (joint-end) sensor measures
   what the joint actually receives. They are different instruments
   answering different questions (§7), and a design that needs both answers
   needs either two sensors or one sensor plus a friction model whose
   published accuracy is ~7% of full scale under fixed-shape conditions
   [22].
4. **FBG-in-tendon is real, multiplexes beautifully, and is priced out by
   its interrogator — for now.** A bare grating shifts ~1.2 pm/µε and
   ~10 pm/°C [8]. Designed for 1,000 µε at full scale, that is 24 pm/N on a
   50 N finger tendon (temperature error ≈ 0.42 N/°C uncompensated) but only
   0.2 pm/N on a 6 kN knee tendon (temperature error ≈ 50 N/°C
   uncompensated) *[computed, §5.4]*. Yi et al. demonstrated the tendon
   itself as the sensor in a gripper [6], and one interrogator can read
   dozens of gratings on one fiber at up to 1,000 S/s [9] — but that
   interrogator is a 4.5 kg, 155 × 125 × 275 mm industrial instrument [9],
   not a body part. FBG is the right answer the day a gram-scale
   interrogator exists; today it is a bench instrument.
5. **Motor current is a cross-check, not a measurement — unless the
   transmission is quasi-direct-drive.** With high gear ratios or Bowden
   routing, friction and hysteresis sit between current and tendon tension;
   published distal-force estimation from proximal sensing alone reaches
   ~7% FS error only when sheath shape is fixed [22]. Low-ratio
   quasi-direct-drive actuators are the exception the field is converging
   on for exactly this reason: current stays a usable torque proxy when
   there is little transmission to hide behind [25] *(secondary source;
   treat the mechanism as established, the numbers as unverified)*. For a
   tendon body with pulleys and guides, current estimation should be
   budgeted at percent-to-tens-of-percent error and used for redundancy and
   fault detection, not as the primary loop.
6. **Whole-body cost is decided by per-channel price × tendon count, and
   the spread is 50×.** At 60 tendons: calibrated miniature load buttons at
   $515 each [12] total $30,900 in sensors alone; generic strain-gauge
   cells plus HX711-class readout at roughly $9–10 per channel *(dated
   listing prices, §5.1)* total under $600 — but cap the loop at 80
   samples/s [17] and do not fit in a finger. The middle path — a custom
   flexure per tendon with a shared multi-channel bridge ADC (one
   ADS124S08-class part, 12 inputs, 4 kSPS, $7.68 [18]) — is where a
   body-scale design actually lands (§8).
7. **Bandwidth, not accuracy, eliminates most cheap options.** Force loops
   in published hands run at hundreds of Hz to kHz (Shadow: force data at
   500 Hz in the Dec 2024 specification [1]; Kim et al.: 5 kHz sampling
   [2]). An HX711 at 10/80 SPS [17] cannot close such a loop; it can log,
   tare, and detect slack. Specifying the readout before the loop rate is
   how a design ends up with precise, useless numbers.

---

## 1. Why tendon tension sensing matters

### 1.1 Force control needs a measured force

Position-controlled tendons pushing on a stiff world produce force spikes
proportional to environment stiffness; the standard cure is to control
tension directly and let position be the outcome. The published systems
all do this: Shadow's Smart Motor units implement PID force control on the
tendons at the motor end, with the option to run at zero force so a joint
is back-drivable [1]; the SDIMM muscle module was designed for "flexible
tension control" with high-tension measurability as a headline feature
[4]; the 2025 modular actuator pairs feedforward (current ∝ tension in
steady state) with PID on measured tension, and shows the feedback term is
what removes steady-state error and creep effects above 200 N [3]. The
2026 EPFL self-sensing hand makes the same point from the other side: its
series springs are read by potentiometers so the hand can estimate finger
forces and switch from position mapping to finger-level force control on
contact — without any fingertip sensors [21].

### 1.2 Friction compensation is unobservable without it

Tendon routing friction (pulleys, guides, Bowden sheaths) is
direction-dependent: it subtracts from tension while pulling and adds
while releasing, producing hysteresis and backlash-like behaviour [22].
Compensating it requires knowing tension on at least one side of the
friction, and estimating the other side is a modelling exercise with
published error ~7% FS when sheath shape is held fixed and buckling is
negligible [22]. In a body, sheath shape changes with posture, so that
figure is a floor, not a budget. Tension sensing is what turns friction
from an unmodelled disturbance into a measurable, compensable one — and
the difference between proximal and distal tension, if both are measured,
*is* the friction, observable in real time.

### 1.3 Safety ceilings are force ceilings

The safety survey's binding numbers are contact-force limits: face 65 N,
abdomen 110 N, chest and palm 140 N quasi-static (ISO/TS 15066 Annex A
values as reproduced there; see `safety-standards-personal-robots.md` §4).
A tendon sensor does not measure contact force directly — fingertip force
is tendon tension scaled by the ratio of tendon moment arm to fingertip
moment arm, summed over joints — but it bounds it. A finger tendon capped
at 50 N cannot produce an unbounded squeeze, and a tension loop that
enforces a ceiling is a safety function that works even when tactile
sensing fails. Conversely, the knee tendon at 4,348 N peak
(`knee-extensor-problem.md`: 200 Nm at a measured ~46 mm moment arm) is
two orders of magnitude above any contact limit; there, tension sensing is
about not destroying the body itself — tendon, anchor, and joint structure
all need overload protection that only a measured tension can trigger
before something yields.

### 1.4 Slack detection

A tendon can only pull. Antagonistic pairs and underactuated fingers depend
on pretension; when tension falls to zero the joint is uncontrolled until
the slack is taken up, and re-tensioning across slack produces impact
loading. The 2025 actuator paper's open-loop tests show the practical
consequence: manual pre-tensioning introduced a random 100–500 ms delay
before tension responded at all [3]. A tension sensor detects slack
directly (reading ≈ 0 while the motor moves) and lets the controller
maintain a minimum pretension — a few newtons on a finger tendon, tens of
newtons on a knee tendon *[design targets, §4]* — instead of discovering
slack from joint behaviour.

### 1.5 Antagonist co-contraction

Joint stiffness in an antagonistic tendon pair is set by co-contraction:
raise both tensions together and the joint stiffens without moving. The
controlled variables are the *difference* (net torque) and the *sum*
(stiffness/pretension), and neither is observable from motor position or
current alone once friction differs between the two routings. Per-tendon
tension measurement is the only direct way to servo both. This is the
musculoskeletal-humanoid design centre: Kenshiro's "tension controlled
muscle" units treat load-cell tension data as muscle tension for compliant
whole-body control [3][4].


---

## 2. The two design points

| Quantity | Finger tendon | Knee-extensor tendon |
|---|---|---|
| Peak working tension | tens of N (task brief; cf. BairClaw 0–111 N range [5], Kim et al. 200 N design target for grippers [2]) | **4,348 N** (200 Nm ÷ 46 mm, `knee-extensor-problem.md`) |
| Sensor full scale (FS) | **50 N** | **6,000 N** (covers 4,348 N peak with 38% headroom; near-maximal 300 Nm = 6,522 N would saturate — see §4.2) |
| Resolution target | 0.05 N (0.1% FS); Shadow achieves ~30 mN [1] | 6 N (0.1% FS) = 0.28 Nm at 46 mm *[computed]* |
| Accuracy target | ±0.25 N (0.5% FS) | ±30 N (0.5% FS) = ±1.4 Nm *[computed]* |
| Overload survival | ≥150 N (3× FS; dropped-object snatch) | ≥9,000 N (1.5× FS) without zero shift; ultimate ≥12,000 N |
| Package | ≤ ~15 × 8 × 7 mm in/near finger or forearm motor box | tens of mm acceptable in thigh |
| Mass budget | ≤ 5 g per channel at the finger; more if forearm-mounted | ≤ 200 g |
| Loop rate | 500 Hz sampling minimum, 1–5 kHz preferred [1][2] | 200–500 Hz (gait is slow; impact/slip events are not) |

The asymmetry is the whole story: the finger problem is *miniaturisation
at speed*; the knee problem is *overload survival and wiring*. Sections
5–6 score every method against both.

---

## 3. Requirements, worked

### 3.1 Bandwidth

Three different rates are often conflated:

- **Sensor mechanical bandwidth** — set by the sensing element's natural
  frequency. Load cells are fast: Futek's LSB200 family spans 140 Hz
  (10 g capacity) to 4,600 Hz (100 lb) natural frequency across its range
  [10]; the LLB250 load button claims 33.0–41.7 kHz [11]. Mechanics rarely
  limits a tendon loop; electronics does.
- **Sampling rate** — set by the readout. Published practice: Shadow force
  data at 500 Hz (Dec 2024 spec; an older spec revision lists 5,000 Hz —
  discrepancy flagged, §8) with the torque loop closed inside the motor
  unit at 5 kHz [1]; Kim et al. sample at up to 5 kHz over CAN-FD [2];
  FBG interrogators reach 1,000 S/s for up to 80 sensors total [9].
  At the other end, an HX711 gives 10 or 80 SPS [17] — a logging rate,
  not a control rate.
- **Force-loop bandwidth** — what the closed loop achieves. It is bounded
  by sampling (a working rule is sampling ≥10× loop bandwidth
  *[engineering rule of thumb, not a sourced constant]*) and, for
  series-elastic designs, by spring stiffness: softer spring, finer force
  resolution, lower bandwidth [19]. A 50 Hz force loop — already fast for
  grasp regulation and gait — wants ≥500 Hz sampling. That single
  inequality eliminates HX711-class readout from the control path and
  admits bridge ADCs of the ADS124S08 class (4 kSPS, multiplexed [18]:
  six channels ≈ 667 SPS each before settling losses *[computed]*) or
  per-channel amplifiers.

Impact is the other bandwidth driver. A heel-strike or a fingertip
collision is a millisecond-scale event; a sensor sampled at 80 SPS sees
at most one sample of it. If tension data is to trigger protective
reflexes (yield, release, stiffen), sampling in the high hundreds of Hz
is the floor, and the reflex itself must run locally — a body bus round
trip is not in the loop.

### 3.2 Resolution vs accuracy

Resolution (smallest detectable change) and accuracy (closeness to true
tension) differ by an order of magnitude in most published devices, and
conflating them overstates every method:

- Kim et al.: 9.9 mN resolution, 0.455 N RMSE on a 200 N range — resolution
  is 46× finer than accuracy [2].
- Shadow: ~30 mN resolution, sensors "zeroed but not calibrated" — a
  reading of zero means zero *difference* between tendon pair, by design
  [1]. Differential accuracy is what their controller needs; absolute
  accuracy is explicitly not claimed.
- Load cells specify nonlinearity/hysteresis/nonrepeatability as % of
  rated output: ±0.1%/±0.1%/±0.05% for the LSB200 [10], 0.25%/0.25%/0.1%
  for Transducer Techniques' SLB buttons and TLL tension cells [12][13].

For control, resolution and repeatability matter most; for safety
ceilings and health monitoring, absolute accuracy matters. Budget both:
the §2 targets (0.1% FS resolution, 0.5% FS accuracy) are achievable by
load-cell-class devices at both scales, marginal for flexure+optical at
finger scale (0.455 N RMSE is 0.9% of a 50 N FS *[computed from [2]]*),
and not achievable by FSR-class piezoresistive film (hysteresis <4.5% FS,
drift <5% per log-time decade [16]).

### 3.3 Overload

Tendons see snatch loads: a caught fall, a dropped mass arrested by one
finger, a foot catching a step edge. Sensor survival must exceed tendon
working load by the same margin the structure does, or the sensor becomes
the fuse — and a yielded sensor reads wrong forever after, silently.
Published safe-overload figures: LSB200 up to 1,000% of rated output for
low capacities, 200% tension-only at 50–100 lb [10]; SLB buttons and TLL
tension cells 150% [12][13]; generic scale cells 150% [26]. The LSB200's
integrated overload stops are the design pattern to copy in a custom
flexure: a mechanical stop that engages before the sensing element yields,
so overload survival is set by the stop, not the gauge.

### 3.4 Mass, wiring, and cost at body scale

At 40-80 tendons *[assumption for arithmetic]*, a 4-wire bridge per tendon is 160-320 conductors before shielding; 60 channels x 500 Hz x 16 bit is only 480 kbit/s raw *[computed]*. Data is not the constraint - harness mass and connector count are, which is why published systems digitise at the motor box [1][3][4][21] or multiplex optically [6][9]. At 5 g per finger channel, 40 hand tendons add 200 g *[computed]*: acceptable in forearms, not fingers.



| Route | Per channel | 60 tendons | Source / caveat |
|---|---|---|---|
| Calibrated miniature load button (SLB) | $515 | $30,900 | Vendor list price [12] |
| Inline tension load cell (TLL, 500–3,000 lb) | $505–545 | $30,300–32,700 | Vendor list price [13] |
| Generic bar cell + HX711 board | ~$9–10 | ~$540–600 | Dated secondary listings ($6.95 cell, ~$2.50 board) — **unverified current pricing** [26]; 80 SPS ceiling [17] |
| Custom flexure + shared bridge ADC | flexure fabrication + ~$1.28 ADC share ($7.68/6 ch) | dominated by fabrication, not silicon | ADC price [18]; flexure cost not sourced — gap G5 |
| FBG gratings + interrogator | grating cost unverified + one interrogator | interrogator-dominated | Interrogator is 4.5 kg industrial unit [9]; a €2,750 entry price is claimed by a secondary source only — **unverified** [28] |
| Motor current only | $0 marginal | $0 | Accuracy is the cost (§5.6) |

The 50× spread between rows 1 and 3 is the central procurement fact of
this doc. A research body can afford row 1 for a handful of reference
channels and must use row 4 (custom flexure, shared electronics) for the
rest; row 3 is for bench rigs and slack detection, not control.

---

## 4. Placement: proximal, distal, or both

Friction makes placement a measurement choice, not a packaging detail.
While sliding, tension decays along the routing as
T_out = T_in · e^(−μθ), θ the total wrap/guide angle in radians [22][23]
*[computed table]*:

| μ (assumed) | θ = π/2 | θ = π | θ = 2π |
|---|---|---|---|
| 0.05 | 0.924 | 0.855 | 0.730 |
| 0.10 | 0.855 | 0.730 | 0.533 |
| 0.20 | 0.730 | 0.533 | 0.285 |
| 0.30 | 0.624 | 0.390 | 0.152 |

Caveats, all load-bearing: μ here is an *effective* coefficient for the
whole routing, not a material constant; at rest or on reversal, friction
supports a *range* of tension ratios (the hysteresis band between the two
sliding limits), so no single exponential describes a stationary tendon
[22][23]; and pulley bearings replace sliding friction with much smaller
rolling losses, which is why tendon robots prefer pulleys to sliding
guides wherever space allows — the 2025 actuator's move from a
three-pulley to a single-pulley tension path is explicitly a friction
reduction [3], and SDIMM's three-pulley load-cell mechanism is criticised
in the same paper for friction loss [3][4].

Design consequences:

- **Proximal (motor-end) sensing** is easy to package, wire, and service,
  and measures actuator effort — the right signal for motor protection,
  pretension control, and co-contraction servoing. It overstates joint
  torque while pulling and understates it while releasing.
- **Distal (joint-end) sensing** measures what the joint receives — the
  right signal for contact-force ceilings and joint torque estimation.
  ECCE's actuator put the tension sensor at the tendon end for exactly
  this accuracy, at the cost of integration difficulty [3]. Wiring must
  cross moving joints; mass sits at the extremity.
- **Both** makes friction observable and calibratable online, at double
  channel cost. A pragmatic body design: proximal sensing everywhere,
  distal sensing on a few reference tendons (index finger, knee) to
  identify the friction model the rest of the body relies on.
- **In-tendon sensing** (FBG [6], or a flexure spliced into the tendon)
  measures local tension wherever it is spliced — placement freedom the
  other methods do not have, paid for in interrogation or wiring.

---

## 5. Methods compared

### 5.1 Inline miniature load cells (S-beam, button, tension link)

The reference method: a machined metal element, foil strain gauges in a
Wheatstone bridge, mV/V output. Everything else in this doc is measured
against it.

| Device | Range | Accuracy (nonlin./hyst.) | Size / mass | Overload | Price |
|---|---|---|---|---|---|
| Futek LSB200 S-beam Jr. [10] | 10 g – 100 lb (0.1–445 N) | ±0.1% / ±0.1% RO; nonrepeat. ±0.05% | ~19.1 × 17.5 × 6.7 mm; 19.3 g (≤10 lb), 24.7 g (25–100 lb) | 1,000% RO (low cap.); 200% tension (50–100 lb) | **unverified** — no vendor list price found |
| Futek LLB250 load button [11] | 100–250 lb compression (445–1,112 N) | nonlinearity from 0.5% | Ø12.7 × 3.9 mm; deflection 0.013 mm; natural freq. 33.0–41.7 kHz | not stated in source read | **unverified** |
| Transducer Techniques SLB button [12] | 25–1,000 lb compression (111–4,448 N) | 0.25% / 0.25% RO; nonrepeat. 0.1% | Ø9.5–19 mm × 6.35 mm tall | 150% RO | **$515** list |
| Transducer Techniques TLL tension link [13] | 500–3,000 lb tension (2,224–13,345 N) | 0.25% / 0.25% RO; nonrepeat. 0.1% | Ø19–31.8 mm × 38–51 mm; 14–28 g | 150% RO | **$505–545** list |
| ATO subminiature button [14] | 3–100 kg compression (29–981 N) | 0.5% FS combined | Ø8 mm; IP66 | 150% FS | not verified in source read |
| Loadstar RES2 S-beam Jr. [15] | 5/10/50 kg (49/98/490 N) | ±0.5% FS each term | <25 × <25 × ~6 mm | 150% safe, 300% ultimate | not verified in source read |
| Generic bar/disc scale cell + HX711 [26][17] | e.g. 10–50 kg | ~0.03% FS terms claimed for one 50 kg half-bridge cell *(secondary listing)* | bar ~80 mm class; disc Ø20 mm | 150% | ~$6.95 cell *(dated listing)* |

Reading the table against §2: the **knee** is covered by the TLL-1K
(4,448 N — too close to the 4,348 N peak) or TLL-2K (8,896 N, 150%
overload = 13,345 N survival) at $505, Ø22 mm × 44 mm, 20 g [13]
*[conversions computed]*. That is a solved procurement. The **finger**
is covered on range by the LSB200 (10 lb = 44.5 N, 25 lb = 111 N [10])
at 19 g — too heavy and too large to live in a finger, fine in a forearm
motor box — at an unverified price that the $515 button suggests will be
hundreds of dollars, not tens. Button cells measure compression only
[11][12][14]; using one for tendon tension means a pulley or lever
converts tension to compression on the button (§5.7), adding the friction
the measurement was meant to observe.

Electrical reality: bridge output is ~2 mV/V [12][13][15] — 10 mV full
scale at 5 V excitation. Readout must be a bridge ADC or instrumentation
amplifier at the sensor; running 10 mV analog signals down a limb past
motor drive wiring is not a design. HX711-class parts integrate this
(gain 128, ±20 mV FS at 5 V, 50 nV RMS noise at 10 SPS, 90 nV at 80 SPS
[17]) but cap sampling at 80 SPS. ADS124S08-class parts (24-bit, PGA to
128, 19 nV RMS at gain 128, 2.5 SPS–4 kSPS, 12 inputs, $7.68 [18]) are
the control-grade option; one per limb segment, multiplexed across that
segment's tendons, is the cost-effective pattern (§8).

*Interface Inc. and Strain Measurement Devices miniature lines were
searched for this doc; no model-level specification could be verified
from primary pages in this pass, so none is quoted (gap G6).*

### 5.2 Series-elastic deflection sensing (spring + encoder/Hall/potentiometer)

Put a calibrated spring in series with the tendon and measure its
deflection: F = k·x. Pratt & Williamson's 1995 series-elastic actuator
( SEA ) made this the force sensor, shock absorber, and impedance setter
in one part [19]. NASA's Robonaut 2 uses rotary SEAs with torsion springs
read by two absolute position sensors per joint, plus patented tendon
tension sensing in the hand/forearm system [20]. Valkyrie's SEAs read
spring twist with optical encoders, with load cells as redundant force
measurement on the linear SEAs *(secondary summary [19])*.

The design trade is one equation: resolution = k × displacement-sensor
resolution, and excursion tax = F_max/k of extra tendon travel the motor
must supply *[computed examples]*:

| Scale | Spring choice | Deflection at peak | Resolution with 10 µm displacement sensing |
|---|---|---|---|
| Finger, 50 N | k = 50 kN/m | 1 mm | 0.5 N |
| Finger, 50 N | k = 10 kN/m | 5 mm | 0.1 N |
| Knee, 4,348 N | k = 2.17 MN/m | 2 mm | 21.7 N |
| Knee, 4,348 N | k = 0.87 MN/m | 5 mm | 8.7 N |

Softer is finer and gentler but costs stroke and force-loop bandwidth
[19]; stiffer is faster and coarser. The displacement readout is the
cheap part — encoder, Hall sensor, or potentiometer. The 2026 EPFL hand
reads series springs with potentiometers in the forearm box and estimates
joint state and finger force from them [21]; MYOROBOTICS' MYO-muscle
measured tension through deformation of an integrated elastic element via
a pulley system [3]. Note what SEA sensing does *not* need: a bridge,
excitation, or mV-level analog wiring. The signal is displacement,
readable with digital sensors that already exist for joint angle.

For a tendon body the spring is often already there — pretension springs,
compliant terminations, the tendon itself. BairClaw used a spring-loaded
pulley for passive compliance and a separate strain-gauged cantilever for
tension [5]; combining the two functions into one calibrated element is
the SEA move. The risk is calibration drift: spring rate changes with
temperature, fatigue, and (for elastomers) creep and hysteresis. Metal
springs and machined flexures are the stable choice; elastomer deflection
sensing inherits elastomer problems.

### 5.3 Strain gauges bonded to tendon anchor or flexure (DIY load cell)

A load cell is a flexure plus gauges; building the flexure into the tendon
anchor makes the anchor the sensor. Foil gauges have gauge factor ~2.0
[29], so 1,000 µε gives ΔR/R = 0.2%, read by a bridge exactly as in
§5.1. BairClaw is the published tendon example: each tendon runs over a
pulley on a cantilever beam cut into the motor plate, base instrumented
with strain gauges in a half bridge with temperature-compensation
reference gauges, amplified and sampled locally, 0–111 N range, 0.11 N
resolution, 200 Hz sampling [5]. The cable-driven-parallel-robot
literature likewise builds custom strain-gauge cable-tension devices
because commercial devices miss on range, resolution, or latency [24].

Sizing a cantilever flexure is elementary beam theory
(ε = 6FL/(E·b·t²), tip deflection δ = 4FL³/(E·b·t³)) *[computed]*:

- **Finger:** aluminium (E = 71.7 GPa, the alloy figure used by Kim et
  al. [2]), L = 20 mm, b = 10 mm, t = 2 mm, F = 50 N → 2,092 µε surface
  strain, 0.28 mm tip deflection. That strain is comfortable for foil
  gauges and gives a full-bridge output around 4 mV/V class *[computed
  from GF ≈ 2 [29]; verify against chosen gauge]*.
- **Knee:** steel (E = 200 GPa *[assumed standard value, verify]*),
  L = 50 mm, b = 30 mm, t = 15 mm, F = 6,000 N → 1,333 µε, 267 MPa
  surface stress *[computed]*. The stress, not the strain, is the
  constraint: the alloy's yield and fatigue limit must clear 267 MPa at
  full scale with margin for the 1.5× overload case (400 MPa) — this is
  a materials selection exercise, and it is why commercial knee-scale
  cells are steel, heat-treated, and $505 [13].

DIY flexures win on integration (the anchor *is* the sensor, no extra
length in the tendon path) and per-channel cost at volume; they lose on
calibration labour, temperature compensation design, and overload-stop
design — all solved problems inside a purchased cell. The honest split:
buy reference channels, build the rest once the flexure design is proven
against the references (experiment E2, §9).

### 5.4 Fiber Bragg grating in/on the tendon

An FBG is a periodic refractive-index grating in an optical fiber; strain
and temperature shift its reflected wavelength. At 1,550 nm, sensitivity
is ~1.2 pm/µε and ~10 pm/°C, so 1 °C masquerades as ~8.3 µε [8]
*[ratio computed]*. Yi et al. made the active tendon itself a
single-mode fiber with an embedded FBG, inspired by Golgi tendon organs,
and controlled grasp force from wavelength shift [6]. A 2025 flexible
FBG contact sensor (not a tendon, but the same transduction) reports
1,169 pm/N sensitivity over a 4.69 N range, 0.12 N RMSE, 4.83% maximum
hysteresis, and temperature compensation cutting error from 0.23 N to
0.01 N over 11 °C [7] — note the sensitivity is achieved by mechanical
amplification in a soft structure, which is also where the hysteresis
comes from.

Sensitivity in pm/N is a *design* choice, set by how much strain full
scale produces *[computed]*: at 1,000 µε FS (1,200 pm total shift), a
50 N finger tendon gives 24 pm/N and a 6,000 N knee tendon gives
0.2 pm/N. Consequences:

- **Resolution:** an interrogator with <1.5 pm resolution/repeatability
  [9] resolves 0.063 N on the finger design and 7.5 N on the knee design
  — both near the §2 targets. Interrogator stability/reproducibility of
  5 pm [9] is the accuracy floor: 0.21 N / 25 N respectively.
- **Temperature:** uncompensated, 10 pm/°C [8] is 0.42 N/°C (finger) and
  50 N/°C (knee). A reference grating that sees temperature but not strain
  is mandatory, not optional — Yi et al.'s follow-up work and Lai et
  al.'s dual-FBG design both build it in [6][7] *(follow-up details via
  survey §3.4)*.
- **Multiplexing:** gratings at different wavelengths share one fiber.
  The HBK FS22DI reads up to 31 peaks per optical connector at
  1,000 S/s, 80 sensors total at that rate, over a 100 nm range
  (1,500–1,600 nm) [9]. Wavelength budget: 1.2 nm strain excursion plus
  temperature excursion plus guard band per sensor is why ~30 per fiber
  is the practical density *[computed from [9]]*.
- **The interrogator is the problem:** 155 × 125 × 275 mm, 4.5 kg,
  8 W nominal consumption [9]. That is bench equipment. Grating cost per
  tendon could not be verified in this pass (gap G4), and no gram-scale
  interrogator was found. FBG also brings genuine advantages nothing
  else has: total EMI immunity next to motor/HV wiring, one hair-thin
  fiber replacing a harness, and the sensor *is* a yarn-gauge element
  that routes with the tendon [6].
- **Load sharing warning:** a bare 125 µm silica fiber has axial stiffness
  EA ≈ 884 N per unit strain (E = 72 GPa *[assumed]*, area from diameter)
  *[computed]* — it cannot carry a 50 N finger tendon at 1,000 µε
  (that would need EA = 50,000 N). FBG tendons work because the fiber
  carries a small, designed share of load in parallel with structure, or
  the tendon force itself is small [6]. Bonding a grating to a structural
  tendon makes sensitivity depend on the tendon's EA and bond quality —
  a calibration, not a constant.

Verdict: FBG is the best *architecture* (multiplexed, EMI-immune,
in-tendon) attached to the worst *interrogator* (kilograms, bench-bound).
Revisit when interrogators shrink; use on the bench now as a reference
instrument (experiment E5).

### 5.5 Capacitive and piezoresistive inline sensors

No commercial capacitive *inline tendon tension* sensor was found in this
survey (gap G3). Capacitive sensing enters tendon systems two other ways:
as displacement readout for a series spring (capacitance changes with
plate gap — the same F = k·x as §5.2 with a capacitive x-sensor), and as
contact/pressure sensing at fingertips, which is tactile sensing, not
tension sensing. A capacitive deflection readout is attractive (no
contact, no wear, digital CDC parts exist) but every number would come
from a custom design; there is no published tendon device to cite.

Piezoresistive film (FlexiForce A201 class) measures compression between
surfaces: ranges 4.4/111/445 N, linearity <±3% FS, repeatability
<±2.5%, hysteresis <4.5% FS, drift <5% per log-time decade, temperature
sensitivity 0.36%/°C, ≥3 million actuations at 22 N [16]. Placed under a
pulley axle or between anchor plates it can report tendon tension
indirectly, but 4.5% hysteresis and 5% drift fail the §2 accuracy target
by an order of magnitude, and drift under sustained load is exactly the
failure mode a pretension servo cannot tolerate. Legitimate uses: slack
detection, overload trip, contact detection — binary/threshold jobs
where drift does not matter. Not a control sensor.

### 5.6 Motor-current-based tension estimation

Motor torque is proportional to torque-producing current through the
motor's torque constant; tendon tension follows through gear ratio and
spool radius — *if* transmission friction is negligible or modelled.
The 2025 actuator uses exactly this as feedforward and shows it is not
sufficient alone: feedback on measured tension removes the steady-state
error feedforward leaves, especially where tendon creep appears above
200 N [3]. Tendon–sheath analysis estimating distal force from proximal
force+position reaches ~7% FS maximum error with fixed sheath shape
[22]; current-only estimation adds gearbox friction, motor constant
temperature drift, and cogging on top of that.

The exception is quasi-direct-drive: low gear ratio (single digits to
~10:1) keeps friction and reflected inertia small enough that current
remains a usable torque proxy — "proprioceptive" actuation [25]
*(secondary source)*. A tendon body is usually the opposite: small
motors, high reduction, pulleys, guides. Budget current estimation at
percent-to-tens-of-percent error *[inference from [3][22], not a measured
constant]* and assign it the jobs that tolerate that: redundancy,
plausibility checking against the real sensor, fault detection, and
feedforward. The one unforgivable use is as the sole input to a safety
ceiling.

### 5.7 Pulley / axle torque sensing

Route the tendon over a pulley and measure the axle load. Radial axle
force is 2T·sin(θ/2) for wrap angle θ *[computed]*: 1.414T at 90°,
2T at 180°. Variants:

- **Three-pulley (deflection) sensing:** two fixed pulleys, one central
  pulley offset so the tendon deflects; central pulley force ≈ 2T·sin α
  for deflection angle α, read by a load cell. This is SDIMM's mechanism
  [4] and a patented tendon-tension apparatus geometry [30]. Small α
  scales force down (a small cell measures a large tension) at the cost
  of sensitivity to geometry and added friction at three contact points
  — the criticism the 2025 single-pulley design answers [3].
- **Instrumented axle / cantilever pulley:** BairClaw's pulley-on-
  cantilever with base strain gauges [5] — pulley and sensor in one,
  0–111 N, 0.11 N resolution, 200 Hz.
- **Single direction-change pulley on a load cell:** the 2025 modular
  actuator's simplified mechanism, with a miniature load cell
  (Ø13 × 11 mm, 100 g as reported) and local instrumentation amplifier
  [3]. Fewer contacts, less friction, direct reading.
- **Winch/spool torque sensing:** measure spool shaft torque; tension =
  torque/radius. Radius changes as tendon layers build up on the spool —
  a known, compensable error if layer count is tracked, a silent one if
  not. Cable-robot literature taxonomises pulley, winch-integrated, and
  three-pulley sensing and notes commercial devices often miss on range,
  resolution, or latency, hence custom builds [24].

Pulley sensing's structural advantage: the tendon path is barely
interrupted, the sensor sits on structure (not in the moving tendon),
and force scaling via geometry lets one cell size cover many tendons.
Its tax is bearing friction and alignment sensitivity — the measurement
includes whatever the pulley bearing eats.

### 5.8 Magnetic / Hall deflection sensors

Read spring/flexure deflection magnetically: a magnet moves with the
deflecting element, a Hall sensor (or magnetometer array) reads field
change. No contact, no wear, sealed against contamination, and the
readout is a low-impedance voltage or digital value — none of the bridge
problems of §5.1. Published tendon-adjacent practice: Shadow reads joint
angle with Hall sensors at 0.2° typical resolution [1] (angle, not
tension); the 2025 actuator uses a 3D Hall sensor for tendon *length*
(spool angle) while a load cell does tension [3]; MYOROBOTICS-adjacent
MISA actuators integrate permanent magnets as the elastic element itself
[3]. A Hall-read flexure for tension is a straightforward composition of
§5.2/§5.3 mechanics with magnetic readout, but no published device with
verified tension accuracy was found in this pass (gap G3) — the numbers
would be ours to measure (experiment E3). Watch items: magnet temperature
coefficient, stray fields from motors (the sensor lives next to the
strongest field source in the body), and the nonlinear field-vs-gap
curve, which calibration must absorb.

Optical deflection readout belongs in this family too and currently has
the best published finger-scale numbers: Kim et al.'s photo-reflector
(VCNT2020) reading a flexure-hinge elastomer, 13 × 7 × 6.5 mm, 200 N,
9.9 mN resolution, 0.455 N RMSE, 5 kHz sampling via CAN-FD, force-control
RMSE as low as 0.073 N with a twisted-string actuator [2]. That is the
device to beat at finger scale, and its bill of materials (flexure +
photo-reflector + ADC) is body-affordable in a way load buttons are not.

---

## 6. Comparison matrix

Scored against §2 targets. ● meets, ◐ marginal/conditional, ○ fails.
Costs are per channel at body scale (§3.5).

| Method | Finger 50 N | Knee 6 kN | Bandwidth | Accuracy | Wiring | Cost/ch |
|---|---|---|---|---|---|---|
| Inline load cell [10][13] | ◐ range yes, 19 g, price unverified | ● TLL-2K, $505 | ● cell kHz; readout decides | ● 0.1–0.25% | 4-wire bridge → local ADC | $505+ calibrated; ~$10 generic (80 SPS) |
| SEA spring + encoder/Hall/pot [19][21] | ● if stroke tax acceptable | ◐ 5 mm deflection, 8.7 N res. *[computed]* | ◐ stiffness-limited | ◐ spring calibration | digital, shared with joint sensing | low (spring + existing encoder) |
| Bonded gauges on anchor flexure [5][24] | ● BairClaw precedent, 0.11 N res. | ◐ stress/fatigue design (§5.3) | ● with bridge ADC | ● bridge-class if compensated | 4-wire → local ADC | fabrication + ADC share |
| FBG in tendon [6][8][9] | ◐ sensing ●, interrogator ○ (4.5 kg) | ◐ 50 N/°C uncompensated *[computed]* | ● 1,000 S/s [9] | ◐ 5 pm stability floor [9] | ● one fiber, dozens of sensors | interrogator-dominated, unverified |
| Capacitive inline | ○ no published device found | ○ | — | — | — | — |
| Piezoresistive film under pulley [16] | ○ 4.5% hysteresis, 5% drift | ○ | ● <5 µs response [16] | ○ | 2-wire | low |
| Motor current [3][22][25] | ◐ feedforward/cross-check | ◐ same | ● current loop rate | ○ ~7% FS best-case model [22] | ● none | $0 |
| Pulley/axle sensing [3][5][24] | ● BairClaw / single-pulley precedent | ◐ bearing loads at 2T = 12 kN radial *[computed]* | ● | ●/◐ bearing friction tax | bridge → local ADC | cell + pulley |
| Hall/magnetic deflection | ◐ no verified tension device found | ◐ | ● | ◐ calibration-absorbed nonlinearity | 3-wire/digital | low |
| Optical photo-reflector flexure [2] | ● 9.9 mN res., 0.455 N RMSE, 5 kHz | ○ 200 N design; scaling unverified | ● 5 kHz [2] | ◐ 0.9% of 50 N FS *[computed]* | digital CAN-FD [2] | low (flexure + sensor + ADC) |

## 7. Recommendation per scale

### 7.1 Finger / hand tendons (~50 N FS)

**Primary: miniature flexure with optical or Hall deflection readout,
proximal in the forearm motor box.** Kim et al. prove the form factor and
resolution [2]; Shadow proves proximal per-tendon sensing at hand scale
with ~30 mN resolution closing torque loops locally [1]; EPFL proves
forearm-box series-spring readout estimating finger force without
fingertip sensors [21]. Design targets: 50 N FS (100 N variant for thumb),
≤0.05 N resolution, ≥500 Hz sampling, mechanical overload stop at
~150 N, digital output on the limb bus. Accept ~0.5% FS accuracy;
calibrate zero at every power-up against known slack (tension = 0 is a
free, exact calibration point no other force sensor gets).

**Reference channels:** one or two purchased miniature load cells
(LSB200-class [10], price to be quoted) on index/thumb tendons to
calibrate the flexures and identify routing friction (§4). **Distal
sensing** only if contact-force ceilings must be enforced from tendon
data alone — prefer fingertip tactile sensing for that job and keep
tendon sensing proximal. **FBG** stays on the bench until interrogators
shrink (§5.4). **Current estimation** runs in parallel as plausibility
check; disagreement beyond a threshold flags friction change or sensor
fault.

### 7.2 Knee-extensor tendon (~6 kN FS)

**Primary: purchased inline tension load cell, TLL-2K class** (8,896 N
capacity, 0.25% nonlinearity/hysteresis, 150% safe overload, $505,
Ø22 × 44 mm, 20 g [13]), mounted proximal in the thigh where the tendon
path is straight, read by a bridge ADC at ≥500 Hz. At 4,348 N peak it
runs at 49% of capacity *[computed]* — good fatigue territory — and its
150% overload (13,345 N) clears snatch loads. Resolution with a
24-bit bridge ADC is electronics-noise-limited, far below the 6 N target
[18]. Do not build this one: §5.3's stress arithmetic shows why the
purchased, heat-treated, calibrated article is worth $505 exactly once
per leg.

**Secondary:** motor-current estimation as redundancy; a series-elastic
element if impact compliance is wanted for gait, sized at ~5 mm
deflection at peak (8.7 N resolution with 10 µm sensing *[computed]*) —
but note the knee already has 96 mm of tendon excursion to manage
(`knee-extensor-problem.md`); adding compliance is a gait-design
decision, not a sensing necessity. **Safety interlock:** hardware
comparator trip at a set tension (e.g. 7,500 N, the 350 Nm
maximal-voluntary equivalent) independent of software — the sensor that
protects the structure should not depend on the controller it protects
against.

### 7.3 Architecture (whole body)

1. **Digitise at the motor box.** Every tendon sensor — flexure, cell,
   or spring readout — terminates in electronics within centimetres;
   only digital data crosses joints. This is the universal published
   pattern [1][3][4][21] and matches the sensor-layer spec.
2. **One bridge ADC per limb segment** (ADS124S08-class: 12 inputs,
   4 kSPS, $7.68 [18]) multiplexed across that segment's bridge sensors;
   optical/Hall channels report digitally. Sample tension at 500 Hz
   nominal, faster on impact-triggered burst if the front end allows.
3. **Proximal everywhere, distal on reference tendons** (§4): identify
   per-routing friction (effective μθ and hysteresis band) from the
   reference pair, apply as feedforward compensation elsewhere, re-identify
   continuously as tendons wear.
4. **Zero is free:** every slack event and every power-up is a zero
   calibration. Design the pretension servo to visit known-slack states
   periodically so drift never accumulates unobserved.
5. **Fuse, don't choose:** tension sensor (primary), motor current
   (plausibility), joint encoder + tendon length (kinematic consistency).
   Disagreement is diagnostic information , not noise to average
   away.

## 8. Gaps — could not be verified in this pass

- **G1. No 2024–2026 kN-scale tendon tension literature.** Recent work is
  hand/gripper scale [2][3][7][21]. Knee-scale recommendations rest on
  industrial load-cell datasheets [13], not humanoid practice.
- **G2. Futek pricing.** LSB200 and LLB250 specifications are verified
  [10][11]; list prices are not published on the pages read and no
  trustworthy third-party price was found. Budget by analogy to the $515
  SLB [12] only as an order of magnitude, labelled as such.
- **G3. Capacitive inline and Hall-deflection tension devices.** No
  published device with verified tension accuracy found for either;
  §5.5/§5.8 are design compositions, not citations.
- **G4. FBG grating cost and small interrogators.** Interrogator specs
  verified [9]; price (€2,750 entry claim) is secondary-source only
  [28]; per-grating cost and any sub-kg interrogator unverified.
- **G5. Custom flexure fabrication cost** at body scale (machining,
  gauging, calibration labour per channel) — the number that decides
  §3.5's middle row. Needs a quote or a timed build (E2).
- **G6. Interface Inc. / Strain Measurement Devices** miniature lines:
  no model-level specs verified from primary pages; omitted rather than
  paraphrased from aggregators.
- **G7. Shadow force update rate discrepancy:** 500 Hz (Dec 2024 spec
  table [1]) vs 5,000 Hz (older revision, secondary copies). The torque
  loop rate (5 kHz, inside the motor unit) is consistent across sources.
- **G8. Long-term drift/fatigue of miniature flexure sensors** at
  10⁶–10⁷ cycles under tendon duty. Kim et al. report calibration
  performance [2], not cycle life. FSR film is rated ≥3M actuations at
  22 N [16]; metal flexures should exceed that, but "should" is not data.
- **G9. Effective friction coefficients for body routings.** The capstan
  table (§4) uses assumed μ. Real μθ for braided-body tendon paths
  (pulleys vs guides vs sheath) is unmeasured — experiment E4.

## 9. Bench experiments (cheap, decisive)

- **E1. HX711 vs bridge-ADC loop test.** One generic cell, one HX711
  (80 SPS [17]), one ADS124S08-class ADC [18], same tendon rig, step and
  impact loads. Measure achievable force-loop bandwidth and noise floor
  at 500 Hz. Decides whether any HX711 channel may close a loop.
  Cost: tens of dollars.
- **E2. DIY flexure build-and-calibrate.** Machine the §5.3 finger
  flexure, bond a full bridge, calibrate against a purchased reference
  cell over 0–50 N, thermal cycle 15–40 °C, 10⁵ cycles. Record build
  time (answers G5), hysteresis, zero drift, and whether overload stops
  hold zero after 150 N. Cost: one reference cell + gauges.
- **E3. Optical vs Hall readout on the same flexure.** Replicate Kim et
  al.'s photo-reflector geometry [2] and a Hall-sensor variant on one
  flexure; compare resolution, RMSE, temperature drift, and stray-field
  sensitivity next to a running motor. Decides §7.1's readout. Cost:
  sensor samples + flexure from E2.
- **E4. Routing friction identification.** One tendon, two reference
  cells (proximal + distal), pulley vs sliding-guide vs Bowden routings,
  wrap angles π/2–2π, pull/release cycles. Fit effective μθ and
  hysteresis band; test the capstan model [22][23] against data.
  Answers G9 and sizes the proximal/distal error budget. Cost: two
  cells, one rig.
- **E5. FBG bench reference.** One grating bonded to a structural tendon
  segment plus a strain-free reference grating, read by any available
  interrogator, against a reference cell. Verify pm/N, temperature
  compensation residual, and bond repeatability. Keeps the FBG option
  warm without committing the body to a 4.5 kg interrogator [9].
  Cost: gratings + interrogator access (borrow/rent).
- **E6. Slack and pretension servo demo.** Antagonistic pair, tension
  feedback maintaining 2 N pretension through posture changes; log
  slack events with and without the servo. Validates §1.4/§1.5 claims
  on the actual control stack. Cost: uses E2/E4 hardware.

## Sources

1. Shadow Robot — Dexterous Hand Technical Specification, Dec 2024. https://shadowrobot.com/wp-content/uploads/2024/12/shadow_dexterous_hand_e_technical_specification_20241204.pdf
2. Kim & Kim — Miniature High-Resolution Tension Sensor Based on a Photo-Reflector, arXiv:2507.00464 (2025). https://arxiv.org/abs/2507.00464
3. Design and Control of a Proprioceptive Modular Actuator for Tendon-Driven Robots, Actuators 2025, 14, 278. https://www.mdpi.com/2076-0825/14/6/278
4. Asano et al. — Sensor-Driver Integrated Muscle Module, IROS 2015. http://www.cs.cmu.edu/~cga/c/0572.pdf
5. BairClaw robot hand testbed, Frontiers in Human Neuroscience 2015. https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2015.00026/full
6. Yi et al. — Underactuated Robotic Gripper With Fiber-Optic Force Sensing Tendons, IEEE RA-L 2023. http://bearlab.skku.edu/assets/pub/RAL_FBG.pdf
7. Lai et al. — Flexible FBG-Based Contact Force Sensor, arXiv:2502.03914 (2025). https://arxiv.org/abs/2502.03914
8. Fatigue Performance of Type I FBG Strain Sensors, PMC6720692. https://pmc.ncbi.nlm.nih.gov/articles/PMC6720692/
9. HBK FiberSensing — FS22DI Industrial BraggMETER data sheet B04202. https://www.hbm.com/fileadmin/mediapool/hbmdoc/technical/B04202.pdf
10. Futek — LSB200 Miniature S-Beam Jr. datasheet. https://media.futek.com/content/futek/files/pdf/productdrawings/fsh03873.pdf
11. Futek — LLB250 Miniature Load Button. https://www.futek.com/store/load-cells/load-button/miniature-load-button-llb250
12. Transducer Techniques — SLB subminiature load button ($515 list). https://www.transducertechniques.com/slb-load-cell.aspx
13. Transducer Techniques — TLL tension load cells ($505-545 list). https://www.transducertechniques.com/tll-load-cell.aspx
14. ATO — Subminiature button load cell. https://www.ato.com/subminiature-load-cell-3kg-to-100kg
15. Loadstar Sensors — RES2 S-Beam Jr. https://www.loadstarsensors.com/res2.html
16. Tekscan — FlexiForce A201. https://www.tekscan.com/products-solutions/force-sensors/flexiforce-a201-sensor
17. HX711 datasheet values via Flux application guide. https://www.flux.ai/kicad-part-library/hx711~na6/files/hx711-application-and-usage-guide~gv
18. Texas Instruments — ADS124S08. https://www.ti.com/product/ADS124S08
19. Series-elastic actuator summaries (Pratt & Williamson 1995; Valkyrie) — secondary. https://humanoid.guide/series-elastic-actuators-humanoid-robots/
20. NASA — Advanced Humanoid Robotic Arm Technologies (Robonaut 2 SEA, tendon tension sensing). https://technology.nasa.gov/patent/MSC-TOPS-101
21. Wang et al. — Self-Sensing Compliant Anthropomorphic Hand, arXiv:2611.32937 (2026). https://arxiv.org/abs/2611.32937
22. Tendon Sheath Analysis for Estimation of Distal End Force and Elongation, IEEE/ASME AIM 2009. https://my.vanderbilt.edu/stormlab/wp-content/uploads/sites/823/2013/01/CAIM2009.pdf
23. Capstan/Bowden friction model summary — secondary, cross-checked against [22]. https://inlineloadcell.com/resources/tendon-tension-bowden-friction
24. New Sensor Device to Accurately Measure Cable Tension in Cable-Driven Parallel Robots, Sensors 2021. https://www.mdpi.com/1424-8220/21/11/3604/xml
25. Quasi-direct-drive torque transparency — secondary, mechanism only. http://aiwiki.ai/wiki/quasi_direct_drive
26. Generic HX711-class cells — secondary/dated pricing, unverified current. https://mikroelectron.com/product/me-415
27. Golgi tendon organ — secondary physiology background. https://www.physio-pedia.com/w/index.php?title=Golgi_Tendon_Organ&diff=prev&oldid=356076
28. FBG interrogation overview incl. Sentea price claim — secondary, price unverified. https://www.edgepedia.org/fiber-bragg-grating-interrogation
29. Foil strain-gauge basics — secondary. https://www.wevolver.com/article/what-is-a-strain-gauge-working-types-and-selection
30. WO/2021/028803 — tendon tension sensing apparatus (three-pulley). http://patentscope.wipo.int/search/en/WO2021028803

Companion docs: sensing-proprioception-survey.md §3.4/§5 (gap G4), sensor-readout-electronics.md, knee-extensor-problem.md (4,348 N, 46 mm, 96 mm excursion), safety-standards-personal-robots.md §4 (PFL ceilings 65/110/140 N).
