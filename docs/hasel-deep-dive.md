# HASEL Deep Dive — Hydraulically Amplified Self-Healing Electrostatic Actuators

**Date:** 2026-12-14 (Monday — artificial muscles)
**Status:** research note, sourced. Artificial-muscles workstream backlog item:
"HASEL actuators: published performance, drive electronics, self-sensing
claims, replicability." Companion to
[artificial-muscle-landscape.md](artificial-muscle-landscape.md) (§4) and
[knee-extensor-problem.md](knee-extensor-problem.md); it deepens the HASEL
rows of both and does not repeat them. Every quantitative claim below is
cited to a source that was opened and read for this note; back-of-envelope
arithmetic is labelled *[computed]*, with its assumptions stated. Where the
literature disagrees with itself — or with this repo — the disagreement is
reported, not smoothed over.

**Headline:** HASEL is the strongest *buyable electrostatic* soft muscle in this survey
and the best-documented self-sensing one, and it still does not move a
human-scale knee. The commercial state of the art moved since the
landscape doc was written: Artimus Robotics' current catalogue lists a
160 N contracting unit, and its February 2026 generation claims more than
twice the previous mechanical output [16][17]. That is real progress at
hand/forearm scale. At knee scale the force–stroke curve, not the
blocking force, is the killer: a 2026 triple-stacked Peano-HASEL falls
from 26.1 N to 0.8 N over 8.5 mm of contraction [14]. Design to the
mid-stroke force or do not design with HASEL at all.

## 1. Principle and geometries

A HASEL actuator is a sealed polymer pouch filled with a liquid dielectric
and partially covered by flexible electrodes. Applied voltage creates a
Maxwell stress (p ∝ εE²) that squeezes liquid out from between the
electrodes into the rest of the pouch; the resulting hydraulic pressure
deforms the shell. Because the dielectric that breaks down is a liquid,
it reflows and re-insulates after a breakdown event instead of leaving a
permanent conducting path [1]. Two actuation regimes matter:

- **Pull-in (elastomeric shells).** With thick elastomer shells and
  parallel electrodes, little happens until a threshold voltage, then the
  electrodes snap together — a pull-in instability. Acome et al. report a
  minimum field of ~2.7 kV/mm to trigger pull-in and fields up to
  ~33 kV/mm applied [1].
- **Zipping (thin-film shells).** With thin inextensible film and tapered
  electrode geometry, the electrodes "zip" progressively from a
  high-field initiation site, giving continuous, controllable response
  from ~2 kV in the dimpled-donut design [3]. Zipping is what makes
  Peano-HASEL and all modern thin-film variants work at single-digit
  kilovolts instead of >15 kV [3].

### 1.1 Geometry catalogue

| Geometry | Motion | How it works | Force/strain character |
|---|---|---|---|
| Donut (elastomeric) | Expands (thickness) | Central electrodes displace liquid to the rim; disc becomes torus [1] | 40–50% free strain, blocking force only 2.5–3.9 N at 21 kV [8] |
| Planar (elastomeric) | Expands in-plane | Electrodes cover most of the shell; lateral prestretch directs expansion along the load [1] | Highest strain/stress records (79–124%, 0.3 MPa) but needs a rigid prestretch frame [1][8] |
| Peano-HASEL | **Contracts** linearly | Rectangular pouches in series; zipping displaces liquid to pouch ends, shortening the unit [2] | ~10% contraction, 900%/s, 50 Hz, lifts >200× own weight [2]; later units 9–15% strain, up to ~60 N blocking [8] |
| HS-Peano | Contracts, more strain | Electrodes moved to pouch sides so less length is dead electrode [8] | ~24% free strain, blocking force falls to 18 N [8] |
| Quadrant donut | Expands, stackable | Shell segmented into four quadrants, four zipping sites; stacks transmit force/stroke far better than single-dimple donuts [3] | Stack of three: 118% strain at 12 kV under 1 N, blocking force >60 N, 121 W/kg peak [3] |
| Folded modular stack | Expands | Strip of pouches heat-sealed in one step, screen-printed electrodes, zigzag-folded [3] | 110% strain, 33 N max force at 8 kV (8-unit stack) [3] |
| Curling / twisting / spiral | Bend, twist, curl | Corrugated or Fibonacci-spiral heat-seal pathways with a strain-limiting layer [3] | Curling tip velocity 1,987°/s, blocked tip force 550 mN [3] — expression-scale, not joint-scale |
| SES hinge / HEXEL | Rotation, then linear | Rigid lever on a Peano pouch (SES: ~70°, 70 mN·m, 230 W/kg); multiple SES joints combined into a hexagonal linear actuator (HEXEL) [8] | HEXEL contracts 47.7% with 37.6 N blocking — but only 12 N at 1% strain [8] |
| HAXEL (annular taxel) | Out-of-plane push + shear | Inverted donut; fluid displaced through a central channel [8] | 60% strain, 0.1–0.8 N at 2 kV — a haptic taxel, not a muscle [8] |
| HALVE | Contracts, low voltage | Peano geometry with electrodes facing inward across a 5 µm high-permittivity PVDF-TrFE-CTFE layer [8][9] | ~9% strain, 5 N blocking at 1.1 kV; 50.5 W/kg average [9] |
| Electro-ribbon / reservoir variants | Contracts / pumps | Droplet instead of pouch (electro-ribbon, >99% strain, ~0.17 N load); pouch + external reservoir (EBM, BAM) [8] | Strain records at trivial force; interesting physics, not body muscles [8] |

### 1.2 The force–stroke curve is the design object

Every HASEL geometry trades force against stroke, and the trade is
steep. Three primary-source quantifications:

1. **Electrode-area trade (donut).** Larger electrodes displace more
   liquid (more strain, less force); smaller electrodes give less strain
   and more force, because the same hydraulic pressure acts over a larger
   area [1]. Measured: shrinking the electrode took free strain from
   ~50% to ~40% and raised blocking load from 250 g to 400 g [8].
2. **Peano force collapse with contraction (2026 hand).** At 5.5 kV, a
   two-stack Peano-HASEL produced **25.3 N at the initial position
   falling to 2.0 N at 6 mm contraction**; the three-stack produced
   **26.1 N falling to 0.8 N at 8.5 mm** [14]. That is a 92–97% force
   loss across the working stroke *[computed from [14]]*. The authors
   state the consequence plainly: limited force reserve near full
   excursion, visible as reduced range of motion in the hand [14].
3. **HEXEL's blocking-force illusion.** 37.6 N blocking, but 12 N at
   just 1% strain [8] — two-thirds of the headline force exists only at
   zero displacement.

**Correction to this repo:** [knee-extensor-problem.md](knee-extensor-problem.md)
attributes "25.3 N falling to 2.0 N" to a *triple*-stack and derives
"172 triple-stacks" for the knee. The primary source says 25.3→2.0 N is
the **two-stack** (22 g); the triple-stack (34 g) is 26.1→0.8 N [14].
The knee verdict is unchanged — if anything the triple-stack's end-of-
stroke force is worse — but the unit count should be recomputed from
mid-stroke force, not initial force (§7).

Inhomogeneous zipping is the one published lever on this curve: letting
electrodes zip in patches rather than uniformly, by enlarging electrodes,
raised Peano blocking force by up to 47% and improved force near blocking
[10]. It improves the curve; it does not flatten it. An analytical design
model for Peano-HASEL exists for sizing units before fabrication [4].

## 2. Published performance

Each row is one device from one source. "Blocking force" is force at zero
displacement and "free strain" is strain at zero load; no device delivers
both at once (§1.2).

| Device | Voltage | Strain | Force / stress | Specific work / power | Efficiency | Bandwidth | Cycle life | Source |
|---|---|---|---|---|---|---|---|---|
| Donut, elastomeric (2018) | up to 21 kV | ~50% free; 15% lifting 150 g | 2.5–3.9 N blocking; ~0.75 kPa in cycle test | — | 21% full-cycle | stack response to 20 Hz | >10⁶ cycles at 15% strain, 150 g, no perceivable loss | [1][8] |
| Planar, single unit (2018) | ~22.5 kV | 79% under 250 g; 107% at resonance | ~32 kPa at 250 g; 16% strain under 1.5 kg = 0.3 MPa | — | — | resonance-amplified | ruptured at 158,061 cycles at 358 W/kg avg | [1] |
| Planar, two units (2018) | — | 124% at resonance under 700 g | ~114 kPa | 70 J/kg; 614 W/kg peak | — | resonance | six in parallel lifted ~4 kg at 69% strain | [1] |
| Peano-HASEL (2018) | kV class | up to 10% contraction | lifts >200× own weight; ~160 W/kg class | 4.93 J/kg (three-stack, later tabulation) | ~20% class | 50 Hz; 900%/s strain rate | >20,000 cycles at upper voltage limit (per [15] citing [2]) | [2][8][15] |
| HS-Peano | 10 kV | ~24% free | 18 N blocking | 4.03 J/kg; ~120 W/kg peak | — | 2,146%/s strain rate | — | [8] |
| Quadrant donut, stack of 3 (2019) | 12 kV | 118% under 1 N; ~20% above 100 Hz | >60 N blocking (heat-seal limited) | 121 W/kg peak; 156 W/kg peak for toolkit best | 15.6% (3-stack); 19.4% single; 13.6% 11-stack | roll-off 126 Hz at 25% strain | 10⁴–10⁵ class (review tabulation) | [3][11] |
| Folded modular stack, 8 units (2019) | 8 kV | 110% | 33 N max | — | 15.4% (8-stack); 31.2% single foldable | — | — | [3] |
| HEXEL | 9.5 kV | 47.7% contracting; 113% expanding | 37.6 N blocking; 12 N at 1% strain | 2.3 J/kg; 122 W/kg peak | — | ~15.8 Hz reported in later review | — | [8] |
| HALVE (2024) | 1.1 kV (800 V reliable) | ~9% | 5 N blocking (2% strain held) | 50.5 W/kg average; 971%/s | — | — | breakdowns from 500 V in some units (casting impurities) | [8][9] |
| Peano triple-stack, hand (2026) | 5.5 kV | 8.5 mm excursion | 26.1 N → 0.8 N over stroke; 34 g | — | — | quasi-static characterisation | — | [14] |
| Artimus C-3509-24-12 (current catalogue) | 3–8 kV class | 10 mm free stroke on 270 mm rest length (~3.7% *[computed]*) | **160 N blocking**; 144 g; 270×45×15 mm | — | — | — | not stated on product page | [16] |
| Artimus C-6519-06-06 (current catalogue) | 3–8 kV class | 5 mm free stroke; 169 mm rest | 90 N blocking; 222 g | — | — | — | not stated on product page | [16] |
| Artimus E-series expanding (current) | 3–8 kV class | 0.26–7 mm | 4.5 N (0.2 g) to 40 N (88 g, Ø54×20 mm) | — | — | — | not stated | [16] |

Readings:

- **Specific work collapses as devices become practical.** The 70 J/kg
  planar record needed a prestretch frame and resonance [1]. Contracting
  thin-film devices that a body could actually use report 2.3–4.9 J/kg
  [8] — an order of magnitude below mammalian muscle's 20–70 J/kg
  reference band in the landscape doc. Specific *power* holds up better
  (50–160 W/kg for contracting devices [8]) because HASEL is fast.
- **Efficiency is ~15–21% full-cycle in the founding measurements**
  [1][3], falling as stacks grow (19.4% → 13.6% from 1 to 11 quadrant
  donuts; 31.2% → 15.4% from 1 to 8 folded units [3]) — inter-actuator
  mechanical losses are measurable and grow with unit count. A 2026
  PNAS methods paper, using closed work-conjugate cycles on Peano-HASEL,
  reports maximum efficiency of **63.6%** under favourable voltage/force/
  frequency conditions, explicitly noting efficiency is strongly
  condition-dependent and that no agreed measurement method existed
  before [12]. Both numbers can be true: 63.6% is a best-condition
  cycle efficiency, ~20% is what full actuation cycles delivered in
  2018–2019 hardware. Budget 20% until a system-level measurement at
  working load says otherwise; treat 63.6% as headroom, not a rating.
- **The best newer system result is a leg, not a bigger muscle.** PELE
  (2024) is a 2-DOF musculoskeletal leg with antagonistic Peano-HASEL
  muscle packs (parallel stacks of serial pouches) on tendons: hopping
  at 3 Hz on varied terrain, gait motions beyond 5 Hz, jumps to 40% of
  leg height, cost of transport 0.73–1.79, and ~1.2% of a comparable
  DC-motor leg's energy in a squatting/holding experiment [13]. It is
  the strongest evidence that HASEL muscle *packs* work as antagonistic
  joint actuators — at a leg scale well below a 100 kg body, with four
  bench HV amplifiers [13].
- **No human-scale force demonstration exists.** The largest verified
  single-unit forces are commercial: 160 N blocking [16]. The 2025
  review of 21 electrohydraulic designs across five universities found
  forces up to 60 N in the academic literature [8]. Anyone claiming
  kilonewton HASEL today is extrapolating, not citing.

## 3. Materials, fabrication, replicability

### 3.1 The material stack

- **Shell films.** Elastomeric generation: PDMS (Sylgard 184) and
  Ecoflex 00-30, ~0.3–1 mm thick — the thickness is why those devices
  needed >15 kV [1][3][8]. Thin-film generation: **BOPP
  (biaxially oriented polypropylene), 18 µm** in the toolkit [3],
  18–21 µm across Peano work [8]; BOPET/Mylar (12–12.5 µm) at EPFL and
  in HALVE [8]; PET 15–30 µm in HEXEL [8]; polyimide 25 µm in EBM [8];
  TPU film tried for HS-Peano to reduce out-of-plane deformation [8].
  BOPP's dielectric strength (~700 V/µm) vs the toolkit's operating
  field (~333 V/µm) gives roughly 2× field margin [3]. BOPP's low
  permittivity is its known weakness — it caps electrostatic force per
  volt [8] — which is exactly what HALVE's high-permittivity layer
  attacks [9].
- **Dielectric liquids.** Envirotemp FR3 (vegetable-based transformer
  oil) in both founding papers and the toolkit [1][3]; canola oil named
  as a commodity alternative in toolkit coverage [3][5]; silicone oil in
  electro-ribbon droplets [8]; mineral oil in at least one lab build
  [8]. The liquid must be insulating, low-viscosity enough for speed,
  and chemically compatible with the shell.
- **Electrodes.** Ionic polyacrylamide hydrogels with LiCl (transparent,
  founding papers) [1][3]; carbon paint (brushed, off-the-shelf) and
  screen-printed carbon ink (toolkit) [3]; inkjet-printed carbon [8];
  metallised film, chemically etched (HAXEL) [8]; copper tape leads [3].
  HASEL needs only *flexible* conductors, not stretchable ones — a real
  fabrication advantage over DEA [3]. Electrode resistance matters:
  toolkit electrodes are >1 kΩ, which sets RC speed and limits fault
  current [3].

### 3.2 The open toolkit process (Mitchell et al. 2019)

The toolkit is the replicability reference [3][7]: a programmable three-axis
CNC machine fitted as a heat sealer (extruder tip at 195 °C, 800 mm/min,
Kapton sheets sandwiching the BOPP to spread heat, neoprene base),
CAD-drawn seal patterns converted to G-code, a 2 mm fill port left in
every seal, syringe filling with Envirotemp FR3, air bubbles expelled,
port sealed with a soldering iron at 195 °C, excess film trimmed,
electrodes painted/printed on, copper-tape leads [3]. Modular stacks:
11 quadrant donuts wrapped in an Ecoflex 00-10 skin for restoring force
(~26 g per module); the folded variant cuts module production from
~3 h to ~30 min [3]. Materials cost ≈ $0.10 per actuator; the university
summary puts the whole entry cost at a few hundred dollars with an
inexpensive 3D printer as the sealer base [3][5]. The paper is open access
(CC BY) with full experimental detail including hydrogel recipes and
screen-printing parameters [3].

**What a small lab needs** *[synthesis of [3]]*: CNC/3D-printer gantry
with heated tip, soldering iron, BOPP film, FR3 or equivalent oil,
carbon paint/ink, copper tape, syringes, and a kilovolt supply (§4).
No cleanroom, no spin coater, no prestretch frame. That is genuinely
bench-replicable — the most replicable muscle in this survey after TCP.

**Fabrication failure modes, as reported:** oil between BOPP layers
during sealing compromises seal strength [3]; trapped air bubbles must
be expelled before sealing [3]; stacked dimple donuts distribute liquid
unevenly under load and underperform extrapolation (the reason quadrant
segmentation exists) [3]; dielectric breakdown in BOPP melts small
holes in the film and the liquid leaks — **thin-film HASEL does not
reliably self-heal** the way elastomeric HASEL does [3]; if one actuator
in a folded module breaks, the whole module is replaced, whereas
individually stacked units can be swapped [3]. Yield figures for the
toolkit process are not reported in the paper; Artimus claims >95%
small-scale fabrication yield commercially [18] — vendor claim, not
independently verified.

### 3.3 Is there an open-source HASEL design?

No open-source HASEL *actuator design with a licence* was found in this
pass. What exists: the CC BY toolkit paper with enough detail to
replicate [3]; open-access papers throughout; an open-source HV supply
(Peta-pico-Voltron, GPL v3, §4) [19]; project pages for the ETH hand and
leg [14][13]. Against that: the core geometries are patented (e.g.
HS-Peano, US 11,635,094, granted 2023 [20]; zipping-mechanism patents
cited in [8]), and Artimus's film/oil materials are proprietary [21].
**Working assumption: HASEL is replicable from literature for research,
but it is not an open hardware platform.** A programme building on it
should get its own freedom-to-operate read before selling anything —
that is a legal question this note does not answer.

## 4. Drive electronics

### 4.1 What the load looks like

A HASEL unit is a variable capacitor: tens to hundreds of pF for small
commercial pouches (a two-pouch Artimus unit measured 45 pF min /
536 pF max [21]; a C-5020-15-01 measured 730 pF [22]), up to ~10 nF for
toolkit modular stacks and ~30 nF for a full soft manipulator [3][11].
Charge and stored energy per cycle *[computed]*: 730 pF at 8 kV is
5.8 µC and 23 mJ; 10 nF at 8 kV is 80 µC and 320 mJ. Currents are
sub-milliamp in normal operation (toolkit supply limited to 0.3 mA
charge/discharge [3]); the electronics problem is voltage and channel
count, not power. Operating voltages: 2–10 kV for thin-film devices
[8], 3–8 kV for current Artimus products depending on model [16],
1.1 kV for HALVE [9], >15–22 kV for the original elastomeric devices
[1][8] — do not design around the 2018 voltages.

### 4.2 Amplifier options

- **Commercial:** Artimus PS2 series — 2/4/6/8 channels, up to 10 kV,
  30 W max, 600 g, battery-portable, serial API, programmable waveforms
  and charge/discharge rates [16]. Bench HV amplifiers (Trek class)
  remain the lab standard in papers [3][14]. Prices are not published
  on the product pages checked; sales are quote-based [16][17].
- **Open/DIY:** Peta-pico-Voltron — open-source (GPL v3), up to 5 kV,
  square waves 1 mHz–1 kHz, slew >15 V/µs into 1 pF, ~$420 hardware
  cost, 60 g PCB [19]. The toolkit's portable supply is a modified
  Peta-pico design: 5 W HV amplifier, optocoupler H-bridge for polarity
  reversal, ~100 g with battery, lifted by its own actuator [3].
  A 2024 low-cost design generates 2–10 kV DC for ~$55 including
  microcontroller, claimed at 5% of existing supply cost [23]; a 2025
  multi-channel follow-up drives 0–10 kV from 6 V input at up to
  117.7 kV/s slew [22]. Treat the $55 figure as a parts claim from its
  authors, not a product price.

### 4.3 DC hold, charge retention, decay — verified, with mechanism

Three distinct effects, often conflated:

1. **Charge retention (BOPP).** Toolkit actuators would not fully return
   to rest after cycling unless polarity was reversed each cycle;
   retained charge in the BOPP holds the zip [3]. Drive electronics
   must support bipolar/polarity-reversing waveforms — a real cost and
   complexity adder the authors flag themselves [3].
2. **Displacement decay under constant DC.** A 2024 study models and
   confirms that HASEL displacement declines over time under constant
   DC voltage; AC square-wave drive holds displacement comparatively
   stable, and adding series elasticity + PI feedback smooths the AC
   ripple and removes hysteresis [24]. This verifies the caveat in
   [arxiv-actuators-update-2026-11.md](arxiv-actuators-update-2026-11.md):
   sustained-posture HASEL needs AC drive and series elasticity, or
   force/position sags. Note the tension with the "catch state" claim
   below — holding *position* cheaply and holding it *exactly* are
   different things.
3. **Catch state / leakage.** Electrohydraulic actuators hold position
   under load with only charge-leakage compensation [13]; measured hold
   consumption in the prosthetic-finger study was 0.94–5.6 mW average
   during continuous grip depending on shell film [15]. Artimus markets
   "hold position with almost no power draw" [16] — consistent with
   [13][15] at milliwatt scale, provided decay (effect 2) is managed.

### 4.4 Energy recovery

Mostly potential, not product. PELE's authors calculate an 85% energy
recuperation potential if discharge energy could be captured, cutting
average power from 306 mW to an ideal 43 mW — and state plainly that
the electronics to do it "yet must be designed" [13]. HASEL as a
generator is demonstrated (up to ~5 mJ/cycle from a two-pouch commercial
unit under mechanical cycling [21]), which proves reversibility, not a
recovery drive. No commercial HASEL driver found in this pass claims
charge recovery. Budget zero recovery; revisit if a bidirectional
driver appears.

### 4.5 Safety and discharge

Stored energy is small (tens to hundreds of mJ, §4.1 *[computed]*). The
review's worked example: at 10 kV, accidental discharge through a hand
stays within UL limits if actuator capacitance is below ~80 nF; the
toolkit manipulator at ~30 nF qualified, with supply current limited to
0.3 mA [11]. That is a per-device argument — a body with hundreds of
units in parallel on shared rails sums capacitance and fault energy,
and the safety case must be redone at system scale (§7). Encapsulation
is the commercial answer: current Artimus contracting units are fully
encapsulated with integrated leads [16][17]. Discharge path design
(bleed resistors, defined off-state) is standard HV practice and is
assumed, not documented, in most papers — flag for bench work (E5).

## 5. Self-sensing: what is actually published

The mechanism: capacitance C ∝ A/d changes as electrodes zip and the
pouch deforms, so deformation is readable electrically on the same two
wires, with a small AC probe superimposed on the actuation voltage [1].
Published accuracy and limits:

- **Displacement estimation error <4%** with miniaturised circuitry
  using no HV sensing components, simultaneous sense+actuate, closed-
  loop control of a Peano-HASEL robotic arm (Ly et al. 2020) [25].
- **Frequency limit, and its fix.** Capacitive self-sensing during
  actuation above ~1 Hz with miniature supplies was the standing limit;
  F-HASEL adds a dedicated low-voltage sensing electrode pair and
  demonstrates displacement estimation during actuation **up to 20 Hz**
  and under external loading, with multi-actuator readout in a wearable
  joint-tracking demo [26]. The 2-DOF antagonistic shoulder (2024) uses
  the same decoupled-electrode trick for encoder-free proprioceptive
  trajectory control benchmarked against motion capture [27].
- **Current-only contact sensing.** The 2026 hand skips capacitance
  estimation entirely: under a linear voltage ramp, operating current
  tracks dC/dt, and contact shows up as a distinct downward deviation —
  grasp detection and contact-aware control with no force transducers
  or encoders [14]. This detects *events* (contact, stall), not absolute
  position or force.
- **What it cannot distinguish.** A single capacitance channel measures
  one scalar: electrode overlap geometry. It cannot separate "contracted
  because voltage rose" from "stretched by external load" without a
  model of the drive state, and it does not measure force directly —
  force must be inferred through the force–stroke–voltage map, which
  §1.2 shows is steep and hysteretic. PELE uses capacitance for obstacle
  detection and mode switching, and still carries encoders for
  closed-loop trajectory tracking [13] — an honest statement of the
  current division of labour. Artimus's self-diagnosis work (capacitive
  sensing to predict failure) is a funded development direction, not a
  shipped specification [28].

**Verdict on self-sensing:** real, cheap, and good enough for
proprioception at the few-percent level and for contact/event detection
[14][25][26]. Not a force sensor and not yet an encoder replacement on
a loaded joint. Pair it with tendon tension sensing where force matters.

## 6. Failure modes and lifetime

- **Dielectric breakdown — self-healing, with residue.** Elastomeric
  donut and planar devices self-healed through 50 breakdown events,
  with later breakdown voltages sometimes exceeding the first [1].
  But each event generates gas bubbles (low breakdown strength) and
  leaves holes in elastomer shells that self-seal rather than heal;
  repeated events create regions of lower dielectric strength [11].
  Planar devices trap bubbles between electrodes more easily than
  donuts [1]. In thin BOPP, breakdown melts holes and liquid leaks —
  self-healing is unreliable in the thin-film generation [3]. HALVE's
  high-permittivity layer degrades with each breakdown even though the
  fluid re-insulates [8].
- **Mechanical rupture is the high-power lifetime limit.** A planar
  unit at 358 W/kg average ran to shell rupture at 158,061 cycles [1].
  Quadrant-donut blocking force was limited by heat-seal strength, not
  electrostatics [3] — seals are a structural element, design them as
  such [3][6].
- **Cycle-life numbers, with conditions attached:**
  >10⁶ cycles — elastomeric donut, 15% strain, 150 g, ~0.75 kPa [1]
  (very low stress; do not quote without conditions).
  158,061 cycles to rupture — planar at high specific power [1].
  >20,000 cycles — Peano at upper voltage limit [15].
  10⁴–10⁵ cycles — the old Artimus C-5015 datasheet rating (landscape
  doc). **Current product pages state no lifetime at all** [16].
  1M+ cycles to failure, 50× lifetime improvement, >95% yield —
  Artimus commercialisation claims in conference/marketing material
  [18], with a 2021 failure-modes study reporting >10× lifetime and
  >5× strength improvements for a particular actuator, conditions
  customer-specific [29].
- **The datasheet-vs-marketing gap has changed shape.** In 2021 the gap
  was 10⁴–10⁵ (datasheet) vs 1M+ (marketing). In December 2026 the
  public catalogue lists force/stroke/mass with **no lifetime figure**,
  while 1M+ cycle claims continue in talks [16][18]. Until a current
  datasheet states cycles at stated force/stroke/voltage, design life
  is unrated. That is the single most important commercial unknown in
  this note (G1).
- **Electrode degradation** is comparatively under-reported: carbon
  paint/ink on flexing film, hydrogel drying, and metallised-film
  cracking are plausible mechanisms; this pass found no cycle-counted
  electrode-failure dataset for HASEL. Mark as gap, not as non-issue
  (G4).

## 7. Worked scale checks

Reference demand from [knee-extensor-problem.md](knee-extensor-problem.md):
200 Nm knee torque, **4,348 N** tendon force at 46 mm moment arm,
**96 mm** tendon excursion, ~200 J per extension [30]. All counts below are
*[computed]* from cited unit data; parallel units add force, series
units add stroke, and both multiply mass, volume, and capacitance.

### 7.1 Knee — fails on stroke and mid-stroke force, not blocking force

Using the best commercial unit, Artimus C-3509-24-12 (160 N blocking,
10 mm free stroke, 144 g, 270×45×15 mm [16]):

- Parallel for blocking force: 4,348 / 160 = **28 units** (4.0 kg) —
  *if* blocking force were usable force. It is not (§1.2): at
  mid-stroke, applying the 2026 hand's collapse ratio as an assumption,
  usable force per unit is a small fraction of 160 N, and the parallel
  count rises several-fold. The C-3509's own force–stroke curve is not
  published (G2), so no honest single count exists.
- Series for excursion: 96 / 10 = **10 units in series** — a 2.7 m
  chain of 270 mm units, or a folded/routed equivalent.
- Combined, even at blocking-force optimism: 28 × 10 = **280 units,
  40 kg, ~51 L** of actuator for one knee *[computed]*, before frames,
  tendons, or electronics. HV channels can be shared (parallel units on
  one rail), so channel count is not the blocker; mass, volume, summed
  capacitance (§4.5), and force collapse are.
- Cross-check by stress: 160 N over the unit's 45×15 mm face is
  ~237 kPa *[computed]*, near muscle-like stress — the physics is
  respectable; the *stroke per unit length* (~3.7% free *[computed]*)
  is what destroys the packaging. Peano geometry's ~10% contraction
  [2] is better and still needs ~960 mm of actuator for 96 mm excursion
  (knee note, §2).
- Energy: 200 J mechanical per extension at 20% full-cycle efficiency
  is ~1,000 J electrical per step, ~1 kW average at 1 Hz *[computed
  from [1][3] efficiency]* — before driver losses. Even at the PNAS
  best-condition 63.6% [12] it is ~315 W. A knee is an energy problem
  as well as a force problem.

**Knee verdict stands**, now with commercial units: HASEL does not
drive a 100 kg knee. The gap is no longer "172 lab stacks" — it is
"280 catalogue units and 40 kg at optimistic force", which is the same
answer in buyable form.

### 7.2 Mid-scale joint — where HASEL actually wins

Take an elbow-class joint: 15 Nm at a 40 mm tendon moment arm =
375 N tendon force, 120° range = 84 mm excursion *[computed;
assumptions stated, not sourced anatomy]*.

- With C-3509 units: 3 parallel × 9 series = **27 units, 3.9 kg**
  *[computed]* — still heavy for an elbow, and again at blocking-force
  optimism. The stroke, not the force, drives the count.
- With a pulley/lever trading stroke for force (as the 2026 hand does
  with a 1:2 pulley [14], in reverse), or with longer Peano packs at
  ~10% contraction (840 mm of pack for 84 mm, routable along an upper
  arm *[computed]*), the design becomes plausible but not obviously
  better than a geared motor on mass.
- **The honest win zone is smaller:** fingers and hands (50 N tendon
  force, ~20 mm excursion: one C-3509 exceeds the force; two in series
  cover the stroke at 288 g *[computed from [16]]* — and the 2026 hand
  demonstrates the full system with far smaller units [14]), wrists,
  neck/head trim, ear/face/tail segments, gripper and haptic surfaces
  (E-series, 4.5–40 N [16]), and compliant antagonistic joints where
  backdrivability and silence matter more than torque density (PELE
  [13], shoulder [27]). There, HASEL's compliance, self-sensing, catch
  state, and silence are advantages no geared motor matches.

### 7.3 Energy per cycle, mid-scale

Finger case: 50 N × 20 mm = 1.0 J mechanical per full flexion;
at 20% efficiency ≈ 5 J electrical per cycle, 5 W average at 1 Hz
continuous cycling *[computed]* — and near-zero hold power between
cycles (milliwatts [15]). Elbow case: 15 Nm × 2.09 rad ≈ 31 J
mechanical; ≈157 J electrical per full-range cycle at 20%, 157 W at
1 Hz *[computed]* — a reminder that HASEL's efficiency, not its peak
power, sets the thermal budget at joint scale. Real duty cycles
(intermittent, partial range, catch-state holds) cut both figures
substantially; quote them as full-cycle bounds, not averages.

## 8. Verdict for a synthetic-body programme

1. **Hands, fingers, face, ears, tail, haptics: adopt.** Demonstrated
   systems [14][15], buyable units [16], self-sensing included [25],
   silent, compliant, catch-state holds [13]. This is HASEL's home
   turf and it is not close.
2. **Wrist, elbow-assist, neck, compliant antagonistic joints:
   prototype.** PELE and the shoulder show the architecture works
   [13][27]; mass competitiveness vs geared motors is unproven and
   stroke packaging is the design fight (§7.2).
3. **Knee/hip prime movers: no.** §7.1. Revisit only if a published
   device shows ≥500 N *at mid-stroke* with ≥20% contraction and a
   rated cycle life — none exists in this pass.
4. **Drive electronics are a shared platform investment.** One bipolar
   multi-channel HV driver serves HASEL and DEA; polarity reversal
   (charge retention [3]) and AC-capable waveforms (DC decay [24]) are
   requirements, not options. Buy PS2-class for bench work [16];
   Peta-pico-Voltron [19] is the open reference design.
5. **Design rules that fall out of the literature:** rate force at
   mid-stroke; segment pouches (quadrant lesson [3]); treat heat seals
   as structure [3]; encapsulate and sum capacitance for the safety
   case (§4.5); pair capacitance sensing with tendon tension where
   force matters (§5); never quote the 10⁶-cycle figure without its
   0.75 kPa conditions [1].

### What would change the verdict

A datasheet (not a talk) stating ≥10⁶ cycles at ≥50% of blocking force
and ≥5% strain; a published force–stroke curve for a ≥150 N commercial
unit; a bidirectional driver with demonstrated charge recovery; or a
high-permittivity shell (HALVE direction [9]) at Peano force levels and
≤1 kV. Any one moves HASEL up a joint size; the first two are
information the vendor already has or does not.

## 9. Gaps

- **G1 — No rated lifetime on current commercial units.** Catalogue
  lists force/stroke/mass, no cycles [16]; 1M+ claims are marketing
  [18]. The old 10⁴–10⁵ datasheet figure is superseded but not replaced.
- **G2 — No published force–stroke curve for commercial units.**
  Blocking force + free stroke only [16]; mid-stroke force must be
  assumed from lab devices [14].
- **G3 — No price.** Quote-based sales [16][17]; cost per newton and
  per channel is unknown, which blocks any honest system costing.
- **G4 — Electrode degradation data.** No cycle-counted electrode
  failure dataset found (§6).
- **G5 — Parallel-scaling losses at body-relevant counts.** Efficiency
  falls from 1→11 units [3]; force additivity and failure behaviour at
  10¹–10² units in parallel is unmeasured in the literature found.
- **G6 — DC-decay magnitude at working load.** Decay is modelled and
  confirmed [24], but sag rate vs load/voltage/temperature for design
  use is not tabulated in the sources read.
- **G7 — Self-sensing under simultaneous load + actuation, quantified.**
  <4% displacement error [25] and 20 Hz estimation [26] are separate
  results; error vs external force at fixed voltage is the missing
  curve.
- **G8 — Open hardware / freedom to operate.** No licensed open HASEL
  design found; core patents exist [20]. Legal status unverified.
- **G9 — Environmental limits.** Temperature/humidity derating,
  oil ageing, and shelf life are absent from the sources read — a body
  is a warm, humid, years-long environment.

## 10. Cheap bench experiments

- **E1 — Replicate the toolkit quadrant donut.** BOPP, FR3, carbon
  paint, CNC heat seal per [3]. Success criterion: >40% strain at
  10 kV under 500 g (the paper's single-quadrant figure [3]). Cost:
  film, oil, paint, gantry time. This validates the whole fabrication
  chain before any design work.
- **E2 — Force–stroke curve, honestly.** One replicated unit (or one
  purchased contracting unit) on a load cell + linear stage: force vs
  contraction at 3/5/8 kV. Directly fills G2 for our units and tests
  the collapse ratio [14] on our geometry.
- **E3 — DC decay vs AC drive.** Hold a unit at fixed voltage under
  load for 10 min; log displacement sag. Repeat with AC square wave
  per [24]. Sizes the posture-hold problem for body joints (G6).
- **E4 — Capacitance self-sensing calibration.** Log capacitance vs
  displacement vs external load; report error with and without load
  (G7). Needs only an LCR-capable front end or the Ly et al. circuit
  approach [25].
- **E5 — Discharge and fault behaviour.** Measure stored charge,
  bleed-down time, and breakdown/leak behaviour of BOPP units driven
  to failure; count survivable breakdowns before leak [3]. Feeds the
  system safety case (§4.5).
- **E6 — Cycle-life at working stress.** Run one unit at ≥50% blocking
  force, ≥5% strain, polarity-reversing drive, to failure or 10⁵
  cycles, logging force decay. The dataset G1 says the vendor does not
  publish — originate it.
- **E7 — Parallel additivity.** 1/2/4/8 units in parallel: force,
  efficiency, first-failure mode (G5). Extends the toolkit's stack
  efficiency data [3] to the parallel direction bodies need.

## Sources

All URLs below were opened and read on 2026-12-14 (paper full texts,
abstracts, vendor product pages, or project pages). Figures marked
*[computed]* are arithmetic from cited figures, not measurements.

1. Acome et al. 2018, *Science* 359:61–65, "Hydraulically amplified
   self-healing electrostatic actuators with muscle-like performance"
   (annotated full text) —
   https://www.scienceintheclassroom.org/research-papers/hydraulically-amplified-self-healing-electrostatic-actuators-muscle-performance
2. Kellaris et al. 2018, *Science Robotics* 3(14):eaar3276,
   "Peano-HASEL actuators" — https://pubmed.ncbi.nlm.nih.gov/33141696/
3. Mitchell et al. 2019, *Advanced Science* 6(14):1900178, "An
   Easy-to-Implement Toolkit to Create Versatile and High-Performance
   HASEL Actuators for Untethered Soft Robots" (full text) —
   https://par.nsf.gov/servlets/purl/10119486
4. Kellaris et al. 2019, *Extreme Mechanics Letters* 29:100449, "An
   analytical model for the design of Peano-HASEL actuators" —
   https://par.nsf.gov/servlets/purl/10119485
5. University of Colorado Boulder, toolkit summary (entry cost, canola
   oil, 3D-printer sealer) —
   https://www.colorado.edu/mse/2019/07/16/toolkit-allows-broad-audience-make-artificial-muscles
6. "Artificial Muscles: Electrostatic Actuation and Design Tradeoffs,"
   *Biomimetics* 2026, 11(6):399 (failure/lifetime framing) —
   https://pmc.ncbi.nlm.nih.gov/articles/PMC13297304/
7. Mitchell et al. 2019 toolkit, PubMed record (abstract figures) —
   https://pubmed.ncbi.nlm.nih.gov/31380206/
8. Tynan et al. 2025, *Biomimetics* 10(3):152, "Review of
   Electrohydraulic Actuators Inspired by the HASEL Actuator" —
   https://www.mdpi.com/2313-7673/10/3/152
9. Gravert et al. 2024, *Science Advances* 10(1):eadi9319,
   "Low-voltage electrohydraulic actuators for untethered robotics"
   (HALVE) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10775996/
10. Rothemund, Kellaris & Keplinger 2019, *Extreme Mechanics Letters*
    31:100542, "How inhomogeneous zipping increases the force output
    of Peano-HASEL actuators" — https://par.nsf.gov/servlets/purl/10119487
11. Rothemund et al. 2021, *Advanced Materials* 33(19):2003375, "HASEL
    Artificial Muscles for a New Generation of Lifelike Robots" —
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11469257/
12. "A method to study and enhance the energy efficiency of soft
    electrostatic actuators," *PNAS* 2026 (Peano-HASEL max efficiency
    63.6%) — https://www.pnas.org/doi/abs/10.1073/pnas.2527676123
13. Buchner et al. 2024, *Nature Communications*, "Electrohydraulic
    musculoskeletal robotic leg for agile, adaptive, yet
    energy-efficient locomotion" (PELE) —
    https://www.nature.com/articles/s41467-024-51568-3
14. Sonoda et al. 2026, arXiv:2603.24357, "A Sensorless, Inherently
    Compliant Anthropomorphic Musculoskeletal Hand Driven by
    Electrohydraulic Actuators" (full text read) —
    https://arxiv.org/abs/2603.24357
15. "Design of a High-Speed Prosthetic Finger Driven by Peano-HASEL
    Actuators," *Frontiers in Robotics and AI* 2020 —
    https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.586216/full
16. Artimus Robotics product pages, accessed 2026-12-14: contracting
    actuators https://www.artimusrobotics.com/contracting-actuators ;
    expanding actuators https://www.artimusrobotics.com/expanding-actuators ;
    HV electronics https://www.artimusrobotics.com/high-voltage-electronics ;
    technology https://www.artimusrobotics.com/technology ;
    FAQ (3–8 kV drive) https://www.artimusrobotics.com/faq
17. Artimus Robotics, Feb 2026 next-generation contracting actuators
    announcement (PR Newswire) —
    https://www.prnewswire.com/news-releases/artimus-robotics-is-launching-next-generation-artificial-muscles-and-seeking-partners-to-evaluate-the-technology-in-markets-requiring-dexterous-robotic-manipulation-302689585.html
18. Acome, SEMI Flex Workshop abstract (1M+ cycles, >95% yield claims)
    — https://www.semi.org/en/connect/events/2024-future-of-electronics-speaker-abstract-bio-eric-acome
19. Schlatter & Rosset 2018, *HardwareX* e00039, "Peta-pico-Voltron:
    An open-source high voltage power supply" (GPL v3) —
    https://www.hardware-x.com/article/S2468-0672(18)30053-1/fulltext
20. US Patent 11,635,094, "High strain Peano hydraulically amplified
    self-healing electrostatic (HASEL) transducers" (granted 2023) —
    https://patents.justia.com/patent/11635094
21. Hess et al. 2024, *Energies* 17:6130, "Generating Electricity with
    Hydraulically Amplified Self-Healing Electrostatic (HASEL)
    Transducers" (commercial unit capacitance 45–536 pF) —
    https://www.nlr.gov/docs/fy25osti/91885.pdf
22. "HASEL Actuators Activated with a Multi-Channel Low-Cost High
    Voltage Power Supply," *Actuators* 2025, 14:601 (C-5020-15-01:
    30 N, 18 mm, 730 pF) —
    https://mdpi-res.com/d_attachment/actuators/actuators-14-00601/article_deploy/actuators-14-00601.pdf
23. "Low-Cost High-Voltage Power Supply for Hydraulically Amplified
    Self-Healing Electrostatic Applications," *Machines* 2024, 12:758
    (~$55, 2–10 kV) —
    https://researchers-admin.westernsydney.edu.au/ws/portalfiles/portal/177369768/Low-cost_high-voltage_power_supply_for_hydraulically_amplified.pdf
24. "AC-Driven Series Elastic Electrohydraulic Actuator for Stable
    and Smooth Displacement Output," arXiv:2401.13941 —
    https://arxiv.org/abs/2401.13941
25. Ly et al. 2020, *Soft Robotics*, "Miniaturized Circuitry for
    Capacitive Self-sensing and Closed-loop Control of Soft
    Electrostatic Transducers" (errors <4%) —
    https://arxiv.org/abs/2009.06852
26. Vogt et al. 2024, arXiv:2404.04071, "High-Frequency Capacitive
    Sensing for Electrohydraulic Soft Actuators" (F-HASEL, 20 Hz) —
    https://arxiv.org/abs/2404.04071
27. "Self-Sensing Feedback Control of an Electrohydraulic Robotic
    Shoulder," arXiv:2404.04079 — https://arxiv.org/abs/2404.04079
28. Artimus Robotics SBIR, "Intelligent Soft Actuators with
    Self-Diagnosis Capabilities" (project description) —
    https://www.sbir.gov/portfolio/1642967
29. Artimus Robotics, "Completes Initial Study into the Failure Modes
    of HASEL Actuators. NSF SBIR Phase 1" (2021 study summary) —
    https://www.artimusrobotics.com/post/artimus-robotics-completes-initial-study-into-the-failure-modes-of-hasel-actuators-nsf-sbir-phase-1
30. Repo-internal demand numbers:
    [knee-extensor-problem.md](knee-extensor-problem.md) (200 Nm /
    4,348 N / 96 mm / ~200 J; 46 mm moment arm) and
    [artificial-muscle-landscape.md](artificial-muscle-landscape.md)
    (HASEL survey rows; old C-5015 datasheet rating).
