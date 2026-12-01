# Joint design survey: bearing joints vs ligament / printed compliant joints

**Date:** 2026-12-01 (Tue — 3D body plan rotation)
**Status:** research note, sourced. Answers the joint-design backlog item in
[research-queue.md](research-queue.md) and the open questions in
[body-plan-research-map.md](body-plan-research-map.md) §2.2: for each joint
class, which wins — conventional bearings, printed compliant /
ligament-constrained joints, or a hybrid — and what range of motion each
actually delivers. It builds on the skeleton-materials comparison (which
settled what the links are made of) and the knee-extensor problem (which
settled what torque one knee must carry); it does not repeat either. Where
a number here comes from one of those notes, the note is cited, not
re-derived.

**Scope:** revolute and ball-type joints for human-scale synthetic bodies —
hips, knees, ankles, shoulders, elbows — at the 100 kg reference scale used
elsewhere in this repo. The comparison is between two ways of making a
joint move: a hard pivot (ball bearing, crossed-roller bearing, plain
bushing, usually inside or beside a geared actuator) and a soft constraint
(a printed ligament pattern or flexure that holds two bones together and
defines the motion by its geometry, with no rolling element at all). Series
elasticity and variable-stiffness actuation appear only where they change
what the joint itself must do.

All property values below are typical values from the cited source, not
design minimums. Prices are small-quantity US list prices seen in November
2026 and will move; treat them as order-of-magnitude, not quotes.

## 1. What a joint has to do

A humanoid joint has four jobs at once, and the two joint families split
them differently:

1. **Carry load.** The knee reference peak from
   [knee-extensor-problem.md](knee-extensor-problem.md) is **200 Nm** of
   torque, **4,348 N** of tendon force at a 46 mm patellar-tendon moment arm.
   The joint's pivot must pass that force from shank to thigh without
   yielding, and survive it repeatedly.
2. **Permit motion.** The range of motion (ROM) a body needs is set by the
   human body it imitates. Clinical reference values (American Academy of
   Orthopaedic Surgeons, via Physiopedia) for the major joints [1]:
   shoulder flexion 180°, extension 40–60°, abduction 160–180°, internal
   rotation 70°, external rotation 90°; elbow flexion 140–150°; wrist
   flexion 60–80°, extension 70°; hip flexion 120°, extension 20–30°,
   abduction 40–45°, internal rotation 40°, external rotation 45°; knee
   flexion 135–140°; ankle dorsiflexion 20°, plantarflexion 45–50°. These
   are reference values, not population averages, and they are the bar a
   human-mimetic joint is measured against.
3. **Be backdrivable — or not, deliberately.** Backdrivability is the
   ability of a force at the output to travel backwards through the
   transmission and turn the motor. A backdrivable joint yields on contact
   and lets motor current read as torque; a non-backdrivable joint holds
   position for free but transmits every impact into its gear teeth [2].
   Which one a joint wants depends on where it sits: a knee that must
   absorb footstrikes wants to yield; a finger that must hold a grasp
   wants to stay put.
4. **Survive its own motion.** Wear, fatigue, and backlash growth decide
   whether a joint is a component or a consumable. A joint that needs
   reprinting every 1,000 cycles is a maintenance schedule, not a design.

A bearing joint answers (1) with steel and (2) with geometry: the pivot
is a machined circle, so the ROM is whatever the housings allow, and the
load path is a rolling contact with a catalogued rating. A ligament joint
answers (3) and (4) differently: there is no rolling contact to wear and
no gear to backdrive, because there is no rigid pivot at all — the
constraint is the elasticity of the printed pattern, and the load path is
bone-on-bone contact plus tendon tension, as in a biological joint. The
question is whether that trade survives at human scale and human torque.

## 2. Bearing joints

### 2.1 The three bearing types that matter at humanoid scale

**Deep-groove ball bearings** are the default small pivot: cheap, sealed,
available everywhere. A single 608 (8 mm bore, 22 mm OD, 7 mm wide,
12 g) carries a basic dynamic load rating C of **3.45 kN** and a static
rating C0 of **1.37 kN** [3]. They take radial load well and some axial
load, but one ball bearing alone cannot take a moment load — a joint
built on a single deep-groove bearing needs two of them spaced apart, or
a second support, or it will rock. Their friction is the lowest of any
bearing here: the textbook constant-coefficient estimate for a deep-groove
ball bearing is **μ ≈ 0.0015–0.003**, against 0.001 for self-aligning and
0.0018 for taper/spherical roller types [4]. The simplified catalogue
estimate for frictional torque is M = 0.5·μ·F·d_b, with d_b the bore
diameter — the formula used in the worked example in §6.

**Crossed-roller bearings** are the joint bearing proper. Cylindrical
rollers sit at right angles to their neighbours in a 90° V-groove, so a
single unit takes radial, axial, and moment loads at once; THK states
that one cross-roller ring "receives loads in all directions" and lists
industrial-robot joints and swivel units as the primary application [5].
The RB series (separable outer ring) runs from 20 mm to 350 mm bore; the
RU series adds mounting holes so no presser flange or housing is needed;
the RA series is the thin-ring variant for hands and wrists [6]. Ratings
are large for the size: an **RB 5013** (50 mm bore, 80 mm OD, 13 mm wide,
0.27 kg) is rated C = 16.7 kN dynamic, C0 = 20.9 kN static; an RB 10020
(100 mm bore) reaches C = 33.1 kN, C0 = 50.9 kN [6]. Rigidity is the
selling point — THK claims 3–4× the rigidity of a double-row thin angular
ball bearing of the same envelope [5] — and the cost is precision: the
rings are separable so clearance can be adjusted, and the housing
tolerances matter. THK has since added an RB-H/RE-H/RU-H high-rigidity
line, dimensionally interchangeable with the standard series [7].

**Plain bushings (polymer)** are the cheap, quiet, lubrication-free
option. igus iglide grades are the reference: **iglide G**, the general
grade, runs μ = 0.08–0.15 against steel, a maximum recommended surface
pressure of **80 MPa**, and a dry pv limit of 12,000 psi·fpm [8].
**iglidur H1** (high temperature / media resistance) runs μ = 0.06–0.20,
max pressure 80 MPa, pv 0.8 MPa·m/s, −40 to +200 °C long-term [9].
**iglidur X** (high temperature, high pressure) reaches 150 MPa max
pressure, μ = 0.09–0.27 dry, pv 1.32 MPa·m/s, and igus publishes a wear
figure of **6.30 µm/km** under its test conditions (p = 1 MPa, v =
0.3 m/s, rotating) [10]. **iglidur W300** (the endurance grade) is rated
to 60 MPa max pressure with under 3% deformation at that load, and pv
0.23 MPa·m/s [11]. Two consequences follow from the numbers: friction is
30–100× a ball bearing's, so a bushing joint pays a real torque tax (see
§6), and wear is a distance budget — a bushing that slides a few
centimetres per cycle accumulates kilometres over a service life, and the
wear figure, not the pressure rating, is usually what ends it.

| Bearing type | Friction μ | Load character | Typical joint use | Weakness |
|---|---|---|---|---|
| Deep-groove ball (e.g. 608) | 0.0015–0.003 | Radial + some axial; no moment alone | Small pivots, actuator internals, idlers | Needs pairs for moment; small sizes only |
| Crossed-roller (THK RB/RU/RA) | ~0.001–0.003 (rolling) | Radial + axial + moment in one unit | Hip, knee, shoulder pivots; harmonic-drive output | Cost, housing precision, mass at large bore |
| Polymer bushing (iglide G/H1/X/W300) | 0.06–0.27 | Radial; pressure-limited (60–150 MPa) | Light pivots, tendon guides, low-duty joints | Friction torque, wear distance budget, creep |

### 2.2 Where bearing joints actually sit in open humanoids

The open humanoids in
[open-source-humanoid-inventory.md](open-source-humanoid-inventory.md)
almost all put the bearing *inside the actuator*, not in the joint as a
separate part. The joint is the actuator's output shaft; the bearing is
whoever the actuator vendor chose.

- **Poppy Humanoid (Inria).** 84 cm, 3.5 kg, 25 DOF, SLS polyamide
  structure. The joints *are* Dynamixel servos: 19× MX-28, 4× MX-64, 2×
  AX-12A, bolted into printed housings [12]. The MX-28 stalls at 2.5 Nm
  (12 V), carries a 193:1 metal gear train, quotes **20 arcmin (0.33°) of
  backlash**, and is rated for 30 N radial / 15 N axial load on its output
  [13]; the MX-64 stalls at 6.0 Nm with the same 20 arcmin backlash and
  40 N / 20 N load ratings [14]. The printed structure carries no bearing
  of its own — the servo's internal bearings and its aluminium case are
  the joint. That works at 3.5 kg and 2.5 Nm; it is the reason Poppy's
  architecture does not read across to 100 kg, a point the skeleton
  comparison already made.
- **ROBOTIS OP3.** 51 cm, 3.5 kg, 20 DOF, all joints Dynamixel
  XM430-W350-R [15]. The XM-430 stalls at **4.1 Nm** (12 V, 2.3 A) through
  a 353.5:1 full-metal spur gear train, with **15 arcmin (0.25°)
  backlash** [16]. A 2022 sim-to-real study on the OP3 identified the
  joint friction it had to model: gear backward efficiency 0.6–1.0,
  Coulomb friction 0.01–0.25 Nm per joint [17]. The servo is the joint,
  and its friction is a parameter to identify, not a number to ignore.
- **Berkeley Humanoid Lite.** 0.8 m, 16 kg, 22 DOF, MIT-licensed. The
  joint is a self-contained 3D-printed cycloidal actuator: PLA housing
  and cycloidal disks, a MAD M6C12 drone motor, and an off-the-shelf
  **6811ZZ ball bearing chosen to define the actuator's overall size**
  [18]. Bearings cost $23 per 6512 (leg) actuator in the US BOM ($4 in
  China) against $188 total; the 5010 (arm) actuator's bearings are $18
  [18]. The paper is unusually honest about the wear question: a 60-hour
  durability test (0.5 kg pendulum at 0.5 m, −45° to +90°, 0.5 Hz) showed
  efficiency dipping then recovering, while **backlash grew steadily with
  wear** — and fresh actuators already measured up to **0.0229 rad
  (1.31°) of backlash**, with gear backlash named as the dominant
  steady-state position error [18]. Transmission stiffness measured
  ≈319 Nm/rad for the PLA 6512 unit, against ≈1,468 Nm/rad reported for
  a similar PA-CF printed cycloidal reducer [18]. Mechanical efficiency
  of the gearbox is ≈90% across most conditions [18].
- **Reachy / Orbita (Pollen Robotics).** The Orbita actuator is the one
  open design where the bearing *is* the joint design: a 3-DOF parallel
  ball joint. Every revolute axis carries **two ball bearings on the same
  axis "to get a perfect revolute joint"**, and ball bearings sit between
  the disks to minimise friction [19]. Orbita 3D (neck, wrists) is 75 mm
  diameter, 3 Nm nominal / 15 Nm max (yaw), pitch/roll ±45°, infinite
  yaw, **0.5–1° backlash**, reversible, with a 10 mm hollow axis [20].
  Orbita 2D (shoulders, elbows) is 95 mm diameter, also 0.5–1° backlash
  and reversible, with a 12.5 mm hollow shaft [20]. Reachy 2 is open
  hardware; Orbita is the proof that a bearing-first ball joint can be
  built openly — at 3–15 Nm, not 200.
- **InMoov.** Life-size printed shells, hobby servos (MG995 / HS805BB
  class), nylon fishing-line tendons [21]. The joints are servo horns and
  printed pivots; no separate bearing element is specified in the build
  guides, and the shoulder uses printed worm/pinion gearing (PivWorm,
  PivGear) rather than a bearing-supported pivot [22]. It is the
  zero-bearing end of the spectrum: cheapest to build, and the joint
  slop is whatever the printed plastic and the servo's own play give you.
- **K-Scale Stompy.** The code (kscale, kos, ksim, urdf2mjcf, kinfer) is
  public and MIT-licensed, but the hardware question is open: K-Scale
  sells Stompy as a product and its site was unreachable from this VM,
  so whether the CAD — and with it the joint construction — is open is
  unverified [23]. Do not cite Stompy as a bearing-joint precedent until
  that is settled.

The pattern across all six: **nobody open-sources a 200 Nm bearing
joint.** The bearing joints that exist openly top out at ~20 Nm (Berkeley
6512) or ~15 Nm (Orbita 3D yaw); the 120–700 Nm knees in shipped
humanoids (Unitree H1 360 Nm, JAXON 3-P 700 Nm, BHR8-J1 318 Nm, per the
knee-extensor note) are closed designs whose joint bearings are not
published. The bearing itself is not the secret — a crossed-roller
bearing rated for the load is a catalogue part — but the housing,
preload, sealing, and integration at that torque are unpublished craft.

## 3. The reducer behind the bearing

A bearing joint's backdrivability and backlash are usually set by its
reducer, not its bearing. Four reducer families cover the field:

- **High-ratio spur (Dynamixel MX/XM).** 193:1–353.5:1, 15–20 arcmin
  backlash, not backdrivable in practice. Berkeley's paper states the
  consequence plainly: servos "typically lack backdrivability and
  exhibit high reflected inertia, making them slower and less suitable
  for scaling up to mid-scale or larger humanoid platforms" [18].
- **Harmonic / strain-wave drive.** Zero backlash by construction (the
  flexspline meshes on both tooth flanks at once), ratios 30:1–160:1,
  rated torques from 7 Nm to 475 Nm across the CSF/CSG range [24]. The
  price is stiffness, not backlash: a CSF-40-160 unit (3.5 kg, rated
  294 Nm) needs **46 Nm of backdriving torque** — it effectively does
  not backdrive — and its torsional wind-up at the T2 torque point is
  ≈5.3 arcmin for sizes 20–32, four to five times its lost-motion spec
  [25]. The flexspline is a thin elastic cup; it is the part that fails
  on impact.
- **Cycloidal.** Many teeth in contact at once, so impact spreads across
  a dozen pins instead of one flexing cup; backlash 1–7 arcmin depending
  on build. A miniature 3D-printed cycloidal shoulder gearbox (20:1,
  360 g, NEMA 17 input at 0.45 Nm) reached 8.82 Nm output and is
  described by its authors as backdrivable [26]. A vendor-published
  10:1 quasi-direct-drive cycloidal joint (≈1.40 kg) is quoted at 37.5 Nm
  continuous / 89.9 Nm peak, **1.99 Nm static / 1.36 Nm dynamic
  backdrive torque**, 7 arcmin backlash, and ≈34.3 Hz torque-control
  bandwidth [27] — vendor numbers, not peer-reviewed, but the only
  published backdrive figures found for a cycloidal joint at this scale.
- **Quasi-direct-drive (low-ratio planetary).** The MIT Cheetah lineage:
  a single-stage planetary of just **5.8:1**, chosen because reflected
  inertia grows as N² — at 5.8:1 the reflected inertia was 0.0102 kg·m²,
  against ~300× more at a harmonic-typical 100:1 [2]. The payoff measured
  on the Cheetah actuator: **103.7 Hz force-control bandwidth at the
  foot** (against ≈9 Hz for the series-elastic StarlETH quadruped) and
  static contact forces resolved to **0.25 N from motor current alone**,
  no force sensor [2]. The Mini Cheetah actuator built on this idea is
  quoted at >17 Nm peak, >6 Nm continuous, >38.6 Nm/kg torque density
  [28]. This is the backdrivability benchmark everything else is
  measured against — and it is a *reducer* achievement, not a bearing
  one. The bearing inside a QDD joint is usually a large thin-section
  ball bearing carrying the output; the backdrivability comes from the
  low ratio and low friction upstream of it.

Two older ideas frame the choice. **Series elastic actuation** (Pratt
& Williamson, MIT, 1995) puts a deliberate spring between gearbox and
load: the spring filters shock, lowers output impedance, stores energy,
and turns force control into deflection measurement — at the cost of
force bandwidth [29]. It is still the architecture inside Apptronik's
Apollo and it carried NASA's Valkyrie [30]. **Variable-stiffness
actuators** (reviewed by Vanderborght et al. 2013 and Wolf et al. 2016)
generalise the same idea: stiffness itself becomes a controlled
parameter, via equilibrium-controlled, antagonistic, structure-controlled,
or mechanically-controlled designs [31][32]. Both are answers to the
same problem a ligament joint also answers — the joint should not be a
rigid bar — but they answer it with a steel spring and a second motor,
where the ligament joint answers it with geometry.

## 4. Ligament / printed compliant joints

### 4.1 Kenshiro and Kengoro: ligaments before printing

The University of Tokyo JSK Lab's musculoskeletal humanoids are the
reference for ligament-constrained joints that are *not* printed.
Kenshiro (≈1.58 m, 50 kg, 64 DOF, modelled on a 13–14-year-old boy) has
a knee with **artificial ligaments and a floating patella**, imitating
the human knee's screw-home mechanism [33]. Kengoro (1.7 m, 56 kg, 108
motors, **114 DOF** — 174 including the hands) simplifies the biological
joint into a mechanical one that extracts the functions that matter, and
drives it with 116 sensor-driver-integrated muscle modules: brushless
motor, gearhead, pulley, Dyneema wire, tension sensing to ≈55 kgf per
module [34][35]. The shoulder is an **open spherical joint** with a
scapula gliding over the rib cage, stabilised by redundant deep muscles
rather than by a bearing [36]. The control that makes this work is the
muscle–tendon complex: tension-controlled muscles paired with
**non-linear spring ligaments** (NSL), so that active and passive
compliance combine and the joint follows a human-like trajectory under
external force [37]. The lesson is architectural: in these robots the
ligament is a *spring with a designed non-linearity*, and the joint's
stability comes from redundant muscles pulling against it — not from a
pivot. The cost is paid in modelling: the difference between the
geometric model and the real robot is large, because tendon routing
cannot be fully expressed in the model, and wide-range motion without
accumulating internal tension needed a dedicated control (antagonist
inhibition control, based on reciprocal innervation) [34]. Kengoro's
skeleton is laser-sintered aluminium, including the porous structure
that carries cooling water [38] — the ligament idea sits on a metal
skeleton, not a printed one.

### 4.2 Yoshimura et al. 2026: the printed-ligament leg

The paper this backlog item names is Yoshimura, Kawaharazuka & Okada,
*Advanced Intelligent Systems*, September 2026: "Accelerating
Musculoskeletal Robotics Through Parametric Design and 3D-Printed
Flexible Structures" [39]. It is the first life-sized demonstration of
ligament-constrained joints with **no bearings at all**, and it is worth
reading in full rather than summarising from press coverage, because the
numbers are both encouraging and narrow.

**What they built.** A 0.95 m life-sized leg: four PLA bones (pelvis,
femur, tibia, foot), three joints (hip, knee, ankle), six main muscles,
a cushioning sole pad. Every soft element — muscle, tendon, ligament,
cushioning — is printed from a **single material, TPU 95A**, on a Prusa
XL, with the mechanical behaviour set by lattice geometry, not by
changing material [39]. The design workflow is parametric (Rhino 8 +
Grasshopper, Python scripts): 3D branching lattices fill muscle volumes,
and **2D patterns are projected onto curved joint surfaces to make
ligaments** — unfolding a cylindrical joint surface to a plane, laying
out a pattern, and projecting it back, so that pattern orientation and
density define the constraint directions and the range of motion [39].
A 1-DOF hinge uses directionally oriented patterns; a multi-DOF joint
uses an isotropic lattice; overlapping projections reproduce complex
constraints such as the knee's cruciate ligaments [39]. Bones are PLA,
fixed to muscles and ligaments with insert nuts and screws [39]. Motors
(Maxon EC-4pole with 53:1 gearheads, from earlier JSK work) sit on the
pelvic frame and pull wires through PTFE Bowden cables [39].

**Range of motion — the headline result.** The printed ligament joints
achieved: hip flexion 90° / extension 30° / abduction 60° / adduction
30°; knee flexion **150°**; ankle dorsiflexion 30° / plantarflexion 15°
[39]. Against the human reference values in §1 (hip 120°/20°/40°/25°,
knee 140°, ankle 20°/60°), the hip and knee meet or exceed the human
bar, the hip trades flexion for abduction, and the ankle is badly short
on plantarflexion (15° vs 60°). In motion, the leg demonstrated ≈90°
hip flexion, 30° hip extension, 30° hip abduction, 105° knee flexion,
and 15° ankle plantarflexion under motor command [39][40]. A bipedal
pair stepped with 0.4 m and 0.8 m strides at 1.6 s and 2.4 s periods —
but **under external suspension providing partial body-weight support
and constraining torso roll, pitch, and yaw to ±20°**; autonomous
walking was not demonstrated [39][40].

**What the ligaments can and cannot carry.** The ligament joint's
passive constraint torque is small: the hip joint generated torque
**monotonically within ±1.5 Nm between 90° flexion and 30°
extension** [39]. That is a constraint torque, not a load rating — it
is the torque the ligament pattern itself resists with, and it is more
than 100× below the 200 Nm knee demand in §1. Nothing in the
paper claims the printed ligament carries body weight; the load path is
bone contact plus tendon tension, and the demonstration was
partially weight-supported. Any design that reads "bearing-free joint"
as "joint without a load path" has misread the paper.

**Wear and fatigue — the numbers that decide service life.** All
characterisation used n = 3 specimens per condition [39]:

- **999 loading cycles, no rupture.** Muscle and tendon lattice
  structures completed 999 cycles without rupturing, but stiffness
  drifted: tendon-type elastic modulus fell **2.72 → 1.43 MPa**
  (≈47% drop, condition A; 2.59 → 1.33 MPa condition B), and
  muscle-type compressive modulus retained only **80.9–85.4%** of its
  initial value [39]. The change is concentrated in the first ≈100
  cycles and then converges; the authors recommend preconditioning
  before deployment [39].
- **Joint fatigue.** After 999 reciprocating cycles, the joints kept
  most of their initial constraint torque: **≈87% at 90° hip flexion,
  79% at 135° knee flexion, 94% at 30° ankle dorsiflexion** [39].
- **Creep and stress relaxation.** Under a 1.25 kg constant load for
  ≈120 min, a muscle-type structure crept an additional 3.18 mm in
  compression (on 25.83 mm instantaneous displacement) and 7.60 mm in
  tension; recovery 30 min after unloading was R30 = 0.862–0.906, with
  1.67–2.77 mm residual deformation [39]. A hip joint held at 90°
  flexion for 3 h relaxed to **≈0.8× its initial torque** [39].
- **Rate dependence is modest** (apparent modulus ×1.15–1.19 from 50 to
  300 mm/min), but **printing orientation matters**: muscle-type
  structures showed a ≈1.5× modulus difference between the two tested
  orientations [39].
- **Material baseline.** TPU 95A as printed: Young's modulus 9.8 ± 0.7
  MPa transverse to layers, 7.4 ± 0.6 MPa longitudinal; elongation at
  break 650% transverse, 480% longitudinal [39]. The lattice, not the
  bulk material, sets the behaviour: muscle-type lattices run at
  effective moduli of 0.005–0.01 MPa (cell 15 mm, strut 2 mm), tendon-type
  at 1.07–2.61 MPa, and a single muscle–tendon print grades from 1.3 N/mm
  compressive stiffness (muscle end) to 15 N/mm tensile (tendon end)
  [39].

**Manufacturing reality.** A single life-sized muscle takes **20–40
hours to print** [39][41]. The 3D lattices must be self-supporting (no
internal supports can be removed afterwards), which restricts the
available topologies; the 2D ligament patterns need supports, but they
are accessible from the outside and tree supports work [39]. The design
rules are empirical and hold only for TPU 95A under the tested printing
conditions — there is no generalised analytical model linking lattice
geometry to mechanical properties yet, and the authors state this as
their first limitation [39]. The second limitation is the one that
matters most for this survey: **the prototype has not walked without
external support**, and the flexibility that makes the joints work also
makes the kinematics vary (dynamic moment arms, wire friction), which
complicates control [39].

**Where it sits relative to its neighbours.** The paper positions itself
against two other lattice-leg results: Guan et al.'s tendon-driven
elephant robot (blended lattice topologies in one elastic material) and
Kim et al.'s TPU handed-shearing auxetic legs, which walked untethered
at 0.65 body lengths per second, with a related TPU-origami actuator
reaching 75 N as a human-scale single leg [39]. Yoshimura's contribution
is not the strongest actuator or the fastest walker; it is the unified
fabrication workflow and the anatomically organised, life-sized system
with ligament-defined joints. Note the scale of the force gap: the
strongest lattice actuator in that neighbourhood makes 75 N; the knee
in §1 needs 4,348 N of tendon force.

### 4.3 Printed compliant joints elsewhere: prosthetics

The prosthetics literature is the other place printed compliant joints
have been tested to failure, and it is sobering:

- A Penn State project on 3D-printed prosthetic finger joints tested
  compliant mechanisms — hinge joints, cross-axis flexural pivots,
  rolling-contact joints — specifically because a plain printed flexure
  delaminates at the joint under cyclic flexion/extension [42].
- A TU Delft thesis on FDM bi-material (PLA–TPU and Tough PLA–TPU)
  compliant mechanisms (flexural beams between rigid clamps, three
  interface geometries) found that **four of six groups met the strength
  requirement, but none demonstrated durability in fatigue testing** —
  the mechanisms are feasible to print, not proven to last [43].
- A York University thesis on a TPU compliant finger driven by SMA
  coils characterised the mechanism's force–displacement hysteresis and
  had to predict equilibrium points between two hysteresis curves (actuator
  vs structure) to get the stroke right [44]. A flexure-hinge monolithic
  prosthetic finger (Liu et al. 2018) was built by 3D printing, with the
  hinge designed as a 3D object rather than a 2D one [45].
- A fully actuated realistic finger prosthesis (Formlabs Tough resin,
  Form 2) was fatigue-tested to 1,000 cycles of full flexion/extension:
  **both samples failed before 1,000 cycles — not from joint wear, but
  because the screw holding the joint together came loose** — while
  three-point bending averaged 282.66 N to failure [46]. The failure
  mode is instructive: in a printed joint, the fastener and the
  assembly, not the flexure, is often what lets go first.

The prosthetics evidence converges with Yoshimura: printed compliant
joints work for hundreds to ~1,000 cycles, lose stiffness as they go,
and fail at interfaces and fasteners as often as in the flexure itself.
Nobody in this literature claims 10⁵–10⁶ cycles from a printed TPU
joint. For scale, the Festo DMSP-40 pneumatic muscle — the soft
actuator with the best published lifetime in this repo — is rated at
1M cycles at 6,000 N [47].

## 5. Head-to-head comparison

| Criterion | Bearing joint (crossed-roller / ball) | Plain bushing joint | Printed ligament / compliant joint |
|---|---|---|---|
| Range of motion | Set by housings; full 360° possible on a revolute axis; ball joints need a parallel mechanism (Orbita) for multi-DOF | Same as bearing; limited by bushing wrap | Defined by ligament pattern geometry; Yoshimura hip 90/30/60/30, knee 150°, ankle 30/15 — human-scale on hip/knee, short on ankle plantarflexion |
| Backdrivability | Set by reducer, not bearing: QDD ≈ freely backdrivable (1.4–2.0 Nm breakaway at 90 Nm peak class); harmonic ≈ not (46 Nm to backdrive a 294 Nm unit); Dynamixel ≈ not | Poor: μ 0.06–0.27 gives several Nm of friction torque at knee loads (§6) | Intrinsic: no gears, no rolling contact; joint yields to external force by design; but motion is then unmeasured unless sensed separately |
| Wear / fatigue life | Rolling contact: L10 life in the millions of cycles at rated load (catalogue calc); Berkeley PLA cycloidal showed backlash growth over 60 h of testing | Distance budget: wear µm/km × sliding distance; iglide X 6.30 µm/km at test conditions; clearance grows steadily | 999 cycles demonstrated without rupture; stiffness −13–21% (joints) to −47% (tendon lattice) over those cycles; no data beyond 10³ cycles |
| Torque capacity | RB 5013: 20.9 kN static at 0.27 kg; harmonic CSF-40: 294 Nm rated at 3.5 kg; QDD cycloidal: ~90 Nm peak at 1.4 kg | Pressure-limited: 60–150 MPa × projected area; a 20×15 mm bushing passes 4.3 kN at 14.5 MPa | Constraint torque ±1.5 Nm (hip ligament); load must go through bone contact + tendons — the ligament does not carry it |
| Weight | RB 5013 0.27 kg; 608 ball 12 g; harmonic 3.5 kg at 294 Nm class | Grams; lightest option | Ligament pattern itself is grams of TPU; but the bones, motors, and Bowden system carry the real mass |
| Cost | Crossed-roller: tens of dollars at small bore (price unverified this pass — do not budget from a guess); 608 ball: ~$1; Berkeley bearings $23/actuator (US) | ~$1–5 per bushing; cheapest | Filament cost trivial; machine time 20–40 h per muscle is the cost |
| Repairability | Swap the bearing; needs press tools and housing tolerances; crossed-roller rings are separable for clearance adjustment | Press out, press in; simplest swap of all | Reprint the part (hours); no disassembly of a bearing stack; but reprint means re-preconditioning (≈100 cycles of drift) |
| Manufacturability (small shop) | Needs machined housings (mill/lathe), bearing seats, preload control; crossed-roller wants tight tolerances | Needs a reamed bore and a pin; the most forgiving | Needs only an FDM printer (Prusa XL class) and Rhino/Grasshopper; no machining at all |
| Failure character | Gradual: backlash growth, spalling, noise; then seizure | Gradual: clearance growth, then slop and stick-slip | Gradual stiffness loss, creep, stress relaxation to ~0.8×; then rupture of a strut or delamination |
| Sensing | Encoder on the actuator shaft reads the joint directly | Same as bearing | No rigid shaft to encode; joint angle must be inferred from tendon length, IMU, or external tracking — the Kengoro problem |

## 6. Worked example: one knee, three constructions

Demand side (from
[knee-extensor-problem.md](knee-extensor-problem.md), not re-derived):
**200 Nm** reference peak torque, **4,348 N** tendon force at a 46 mm
moment arm, 96 mm tendon excursion over 0–120° flexion. All three
constructions below must pass the same 4,348 N through the joint; they
differ in what carries it and what it costs in friction.

**A. Crossed-roller bearing knee (THK RB 5013).** Bore 50 mm, C = 16.7
kN dynamic, C0 = 20.9 kN static, mass 0.27 kg [6]. First-pass static
check: the tendon force alone (4.35 kN) is 21% of the static rating —
a safety factor of ≈4.8 on that load, before body-weight share and
dynamic factors are added. Friction torque from the catalogue estimate
M = 0.5·μ·F·d: with μ = 0.002, M = 0.5 × 0.002 × 4,348 N × 0.050 m ≈
**0.22 Nm** (0.16–0.33 Nm across μ = 0.0015–0.003) — about 0.1% of the
200 Nm demand, negligible. (Note: μ here is the deep-groove
ball-bearing guide range from [4], used as a rolling-contact proxy —
THK does not publish a single friction coefficient for the RB series,
so treat 0.22 Nm as an order-of-magnitude estimate, not a catalogue
figure.) Backlash is whatever the reducer behind it
contributes (see §3); the bearing itself contributes essentially none.
This is the honest baseline: the bearing is not the problem at knee
scale. The problem is everything around it — the housing, the reducer,
and the actuator that must produce 200 Nm in the first place.

**B. Polymer bushing knee (iglide G, 20 mm pin × 15 mm wide).** Projected
area 300 mm²; at 4,348 N the surface pressure is 14.5 MPa, well under
the 80 MPa maximum [8]. Friction torque M = μ·F·r with μ = 0.10:
0.10 × 4,348 N × 0.010 m ≈ **4.3 Nm** (3.5–6.5 Nm across μ =
0.08–0.15) — about 2% of demand, and **≈20× the ball bearing's
friction**. That is a permanent torque tax on every motion, and it
fights backdrivability directly: the joint needs ~4 Nm just to move
itself. Wear illustration (not a prediction): one flexion–extension
cycle slides ≈0.042 m at the pin surface; 10⁶ cycles is ≈42 km of
sliding; at iglide X's published 6.30 µm/km that is ≈260 µm of wear —
several times a typical running clearance [10]. The bushing is honest
for light, low-cycle joints (fingers, wrists, tendon guides). At a
200 Nm knee it is a consumable with a friction penalty.

**C. Printed ligament knee (Yoshimura pattern).** The ligament pattern
defines a 150° ROM and holds the joint together without dislocation
under test conditions [39]. Its own constraint torque is of order
**1–1.5 Nm** (measured at the hip; the knee figure is reported as a
retention percentage, 79% at 135° after 999 cycles, not an absolute
torque) [39]. The 200 Nm demand therefore cannot pass through the
ligament at all: it must pass through bone-on-bone contact and tendon
tension, exactly as in the human knee — and the paper's demonstration
was partially weight-supported, so the bone-contact load path at full
body weight is **unproven**. What the ligament buys is the constraint:
no dislocation, no backlash in the bearing sense, no lubrication, no
machining — at the price of a joint whose stiffness drifts −21% in the
first 1,000 cycles, creeps under sustained load, relaxes to ~0.8× after
a 3-hour hold, and needs 20–40 hours of print time per muscle to make.

The three constructions are not three ways of doing the same thing.
A is a load path with a friction bill of 0.2 Nm. B is a load path with
a friction bill of 4 Nm and a wear budget. C is not a load path: it is
a constraint, and the load path has to be designed separately around it.

## 7. Gaps / open questions

1. **No published L10 life for an oscillating humanoid joint.** Bearing
   catalogue life (L10) assumes continuous rotation; a knee oscillates
   ±60° and reverses. The oscillation-adjusted life calculation for a
   crossed-roller bearing at knee duty is not in any source found — the
   worked example in §6 is a static check only.
2. **Crossed-roller prices are unsourced.** No THK list price was
   retrieved for RB/RU sizes; do not budget from a guess. The Berkeley
   BOM ($23 of bearings per $188 actuator) is the only open cost data
   point at joint scale.
3. **Yoshimura leg mass and joint torque are unpublished.** The paper
   reports constraint torques (±1.5 Nm hip) and Bowden efficiencies, but
   not the leg's total mass, the motor torques used, or the joint torque
   the leg actually produced. The load path at full body weight is
   therefore unverified, not merely unbuilt.
4. **No ligament-joint data beyond 10³ cycles.** 999 cycles is the
   longest published run for a printed ligament joint; a body that walks
   needs 10⁶+ cycles per year. The drift curve (fast early change, then
   convergence) suggests preconditioning helps, but the long tail is
   unknown.
5. **Bushing wear at knee duty is unmeasured.** The iglide wear figures
   are for rotating tests at 1 MPa; a knee bushing at 14.5 MPa
   oscillating has no published wear number. The §6 wear illustration
   is arithmetic on a mismatched test condition, flagged as such.
6. **Kengoro-class joint torques and ROM are not tabulated openly.**
   DOF counts (64/114) and muscle-module limits (≈55 kgf tension) are
   published; per-joint torque and ROM tables are not in the sources
   found.
7. **Stompy hardware openness is unverified** (see §2.2 and the
   inventory doc). Do not design against it until the CAD licence is
   confirmed.
8. **Harmonic-drive backdriving torque at knee scale is a vendor
   figure.** The 46 Nm backdrive figure for the CSF-40 comes from a
   distributor-hosted datasheet, not the manufacturer's own catalogue
   page, and should be re-checked against Harmonic Drive's own data
   before designing on it.
9. **No standard test exists for a ligament joint.** Yoshimura's fatigue
   protocol (999 reciprocating cycles + 3 h static hold) is a reasonable
   first standard, but no two groups have run the same protocol on
   different joints yet. The research map's proposed experiment — one
   knee-class joint in two constructions, cycled under a fixed load
   spectrum, logging range, backlash, and wear — is still the right
   next step, and this survey supplies the numbers to size it.

## 8. Recommendation for Xynthetix

**Phase 1 prototypes: bearing joints, with the bearing chosen per
joint, and printed ligaments as constraints — not as pivots.**

1. **Load-bearing joints (knee, hip, ankle, shoulder) get crossed-roller
   or paired ball bearings in aluminium housings** — the architecture
   the skeleton comparison already recommends (aluminium joint blocks +
   carbon spars + printed covers). A crossed-roller RB 5013-class
   bearing passes the knee's static check at ~5× margin for 0.27 kg and
   ~0.2 Nm of friction; no printed joint comes close on load, and the
   bearing is a catalogue part a small shop can buy, not a research
   result to reproduce.
2. **Plain bushings go where the load is light and the cycle count is
   low** — fingers, wrists, tendon guides, sensor mounts. Never at a
   200 Nm knee: the 4 Nm friction tax and the wear-distance budget make
   it a consumable, not a joint.
3. **Printed ligament patterns go on the joint as a secondary constraint
   and range limiter**, the way Yoshimura uses them — not as the pivot.
   The hybrid the research map asked about is the answer: bearing for
   load, ligament for centring and range limits. That hybrid is also the
   cheapest experiment in this survey: print a Yoshimura-style ligament
   sleeve over a bearing knee and measure whether it adds stability
   without adding friction.
4. **Backdrivability is a reducer decision, made per joint.** QDD
   (low-ratio planetary or cycloidal) where the joint must yield and be
   force-sensed through current (knees, ankles); harmonic where the
   joint must hold position precisely under load and never be backdriven
   (wrists, neck, manipulation); Dynamixel-class high-ratio servos only
   below ~10 Nm (fingers, face, small testbeds). Do not put a 353:1
   servo on a leg joint and then wonder why it cannot feel the ground.
5. **Do not build a Phase 1 leg on printed ligament joints alone.**
   Yoshimura's leg is a fabrication breakthrough and a load-path
   unknown: 999 cycles, −21% stiffness drift, 15° ankle plantarflexion
   against a 60° human bar, no full-weight walking, no published leg
   mass or joint torque. Revisit it as a primary joint only when a
   follow-up paper shows full-weight stepping and a cycle count with
   more digits — or when our own test rig (gap 9) produces those
   numbers.
6. **Run the rig first.** Before committing either construction to a
   leg, build the research map's one-joint experiment: a knee-class
   joint in bearing and ligament constructions, cycled under the §6
   load spectrum, logging range, backlash, friction torque, and wear.
   The numbers in this survey size the rig (4,348 N tendon force,
   0–120°, 200 Nm peak); the rig produces the data no paper yet has.

## Sources

All URLs below were opened and read on 2026-12-01. Figures marked
*[computed]* are arithmetic from cited figures, not measurements.

1. Physiopedia — Range of Motion Normative Values (AAOS reference
   values; hip 120° flexion, knee 135–140°, ankle 20°/45–50°, shoulder
   180°). https://www.physio-pedia.com/w/index.php?title=Range_of_Motion_Normative_Values&diff=prev&oldid=384262
2. humanoid.guide — Back-Drivability in Humanoid Robot Joints (Wensing
   et al. 2017 synthesis: 5.8:1 ratio, 0.0102 kg·m² reflected inertia,
   103.7 Hz force bandwidth, 0.25 N static force resolution; secondary
   source). https://humanoid.guide/backdrivability-humanoid-robot-joints/
3. SKF — 608-2Z/C3GJN deep groove ball bearing (C 3.45 kN, C0 1.37 kN,
   8×22×7 mm). https://www.skf.com/group/productinfo/productid-608-2Z%2FC3GJN
4. ScienceDirect Topics — Friction Bearing / Frictional Moment (rolling
   bearing μ: deep groove 0.0015–0.003; M = 0.5·μ·F·d_b estimate).
   https://www.sciencedirect.com/topics/engineering/friction-bearing
   and https://www.sciencedirect.com/topics/engineering/frictional-moment
5. THK — Cross Roller Ring Series catalogue No. 382-3E (single bearing
   takes radial/axial/moment loads; 3–4× rigidity of double-row angular
   ball bearing; robot joints as primary application).
   https://5.imimg.com/data5/SELLER/Doc/2023/3/XZ/HH/HD/94357650/cross-roller-ring-thk.pdf
6. tflbearing.com — Cross Roller Bearing Size Chart: RB, RA, RU, XR,
   CRBH (RB 5013: 50×80×13, C 16.7 kN, C0 20.9 kN, 0.27 kg; RB 10020:
   C 33.1 kN, C0 50.9 kN; secondary, THK-derived).
   https://tflbearing.com/blog/cross-roller-bearing-size-chart.html
7. THK — High Rigidity Series RB-H/RE-H/RU-H added to Cross-Roller
   Ring lineup (91 models, dimensionally interchangeable).
   https://www.thk.com/us/en/news/products/article-23052022-1.html
8. igus — iglide G plain bearing, technical data (μ 0.08–0.15 vs steel;
   max surface pressure 11,603 psi ≈ 80 MPa; pv 12,000 psi·fpm).
   https://toolbox.igus.com/wp-content/uploads/2026/05/iglide-Main-5-Plain-bearings-from-dry-tech-catalog-2021.pdf
9. igus — iglidur H1 plain bearing material data (μ 0.06–0.20; max
   pressure 80 MPa; pv 0.8 MPa·m/s; −40 to +200 °C).
   https://www.igus.eu/plain-bearing/materials/high-media-resistance/iglidur-h1-material-data?C=DE&L=fr
10. igus — iglidur X plain bearing material data (max pressure 150 MPa;
    μ 0.09–0.27 dry; pv 1.32 MPa·m/s; wear 6.30 µm/km at p = 1 MPa,
    v = 0.3 m/s).
    https://www.igus.lt/plain-bearing/materials/high-temperatures/iglidur-x-material-data
11. igus — iglidur W300 plain bearing material data (max pressure
    60 MPa, <3% deformation; pv 0.23 MPa·m/s).
    https://www.igus.eu/plain-bearing/materials/continuous-operation/iglidur-w300-material-data?C=DE&L=fr
12. Poppy Project — Hardware Design and Assembly / 3D Printing and
    Manufacturing (DeepWiki mirror of poppy-project/poppy-humanoid;
    SLS polyamide, Dynamixel mounts, bearing surfaces ±0.05 mm).
    https://deepwiki.com/poppy-project/poppy-humanoid/2.1-hardware-design-and-assembly
13. ROBOTIS Docs — MX-28 (2.0) specifications (2.5 Nm stall at 12 V;
    193:1; backlash 20 arcmin; radial load 30 N, axial 15 N).
    https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-28-2/
14. ROBOTIS Docs — MX-64 specifications (6.0 Nm stall at 12 V; 200:1;
    backlash 20 arcmin; radial load 40 N, axial 20 N).
    https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-64/
15. ROBOTIS Docs — OP3 introduction (51 cm, 3.5 kg, 20 DOF, XM430-W350).
    https://docs.robotis.com/docs/systems/op3/introduction/
16. Dreaming of Robots — DYNAMIXEL servo guide (XM430-W350: 4.1 Nm
    stall, 353.5:1 metal gears, backlash 15 arcmin; secondary, ROBOTIS
    America prices Oct 2026). https://dreamingofrobots.com/servo-guide/dynamixel
17. arXiv 2204.03897 — Sim-to-Real Transfer of Compliant Bipedal
    Locomotion on OP3 (gear backward efficiency 0.6–1.0, joint Coulomb
    friction 0.01–0.25 Nm, identified).
    https://arxiv.org/html/2204.03897v4
18. Chi et al. 2025 — Demonstrating Berkeley Humanoid Lite, arXiv
    2504.17249 (6811ZZ bearing sizes the 6512 actuator; bearings
    $23/unit US; 60 h durability test; backlash max 0.0229 rad fresh,
    growing with wear; stiffness ≈319 Nm/rad; gearbox efficiency ≈90%).
    https://arxiv.org/html/2504.17249v1
19. Pollen Robotics Forum — Orbita presentation (two ball bearings per
    revolute axis; ball bearings between disks).
    https://forum.pollen-robotics.com/t/orbita-presentation/20
20. Pollen Robotics Docs — Motors & Actuators specifications (Orbita 3D:
    75 mm, 3 Nm nominal / 15 Nm max yaw, backlash 0.5–1°, reversible;
    Orbita 2D: 95 mm, backlash 0.5–1°, reversible).
    https://docs.pollen-robotics.com/hardware-guide/specifications/motors-actuators/
21. Wevolver — InMoov 3D Printed Hand and Forearm (servo-driven fingers,
    braided fishing-line tendons, printed parts).
    https://www.wevolver.com/specs/inmoov-3d-printed-hand-and-forarm
22. InMoov — Shoulder and Torso build guide (printed worm/pinion
    shoulder gearing, servo holsters; no bearing element specified).
    https://inmoov.fr/?p=407
23. This repo — open-source-humanoid-inventory.md (Stompy hardware
    openness unverified; K-Scale site unreachable 2026-11-28).
    [open-source-humanoid-inventory.md](open-source-humanoid-inventory.md)
24. Ever-Power — Harmonic Drive Reducer for Robots (CSF/CSG-compatible:
    zero backlash, ratios 50:1–160:1, rated torque 7–475 Nm; secondary,
    aftermarket source). https://www.ever-power.net/product/harmonic-drive-reducer-for-robots/?amp=1
25. TradeBearings — CSF-40-160-2UH-LW technical sheet (rated torque
    294 Nm; backdriving torque 46 Nm; mass 3.5 kg; zero backlash;
    distributor-hosted Harmonic Drive data — re-check against the
    manufacturer's own catalogue before designing on it).
    https://en.tradebearings.com/data/pdf/c2/16/CSF_40_160_2UH_LW-1508153.pdf
26. Chavan et al. 2022 — Magnification of energy transmission ratio using
    miniature cycloidal gear box for humanoids, IOP Conf. Ser.: Mater.
    Sci. Eng. 1272 012017 (20:1, 360 g, 0.45 Nm → 8.82 Nm, backdrivable).
    https://www.researchgate.net/publication/366651204_Magnification_of_energy_transmission_ratio_using_miniature_cycloidal_gear_box_for_humanoids
27. TI5 Robotics — Cycloidal Reducer for Humanoid Joints (10:1 QDD
    cycloidal: 37.5 Nm continuous / 89.9 Nm peak, backdrive 1.99 Nm
    static / 1.36 Nm dynamic, 7 arcmin backlash, 34.3 Hz bandwidth;
    vendor-published, not peer-reviewed).
    https://www.ti5robotics.com/news/xinwen/The-Wobbling-Disc-How-a-Cycloidal-Reducer-Wins-the-Quasi-Direct-Drive-Leg.html
28. Annie RD — Quadruped Actuator Design (Mini Cheetah actuator after
    Katz 2018: peak >17 Nm, continuous >6 Nm, >38.6 Nm/kg; secondary).
    https://www.annierd.com/engineering-a-high-performance-actuator-for-quadrupeds
29. Pratt & Williamson 1995 — Series Elastic Actuators, IROS 1995
    (shock tolerance, lower reflected inertia, stable force control,
    energy storage; cost is lower zero-motion force bandwidth).
    https://fab.cba.mit.edu/classes/865.15/people/rebecca.kleinberger/assets/papers/SEA_Pratt.pdf
30. humanoid.guide — Series Elastic Actuators in Humanoid Robots
    (Valkyrie, Apollo; secondary).
    https://humanoid.guide/series-elastic-actuators-humanoid-robots/
31. Vanderborght et al. 2013 — Variable impedance actuators: A review,
    Robotics and Autonomous Systems (four VSA groups; summary via
    SciProfiles). https://staging.sciprofiles.com/profile/76744
32. Wolf et al. 2016 — Variable Stiffness Actuators: Review on Design
    and Components, IEEE/ASME Trans. Mechatronics 21(5).
    https://ris.utwente.nl/ws/portalfiles/portal/6469937/07330025.pdf
33. New Atlas — World's most anatomically correct musculoskeletal robot
    (Kenshiro: ≈1.58 m, 50 kg, artificial ligaments + floating patella
    in the knee; secondary).
    https://newatlas.com/kenshiro-musculoskeletal-robot/25415/
34. arXiv 2409.00705 — Antagonist Inhibition Control in Redundant
    Tendon-driven Structures (Kengoro: 116 muscle modules, Dyneema wire,
    tension limit ≈55 kgf; open spherical shoulder joint; model error
    problem). https://arxiv.org/html/2409.00705v1
35. Wevolver — Kengoro specs (1.7 m, 56 kg, 108 motors, 114 DOF,
    174 with hands; 100 W motors; porous aluminium skeleton).
    https://www.wevolver.com/specs/kengoro
36. arXiv 2411.06320 — Self-Body Image Acquisition with the
    Musculoskeletal Humanoid Shoulder Complex (scapula gliding, open
    spherical joint, deep-muscle stabilisation).
    https://arxiv.org/pdf/2411.06320
37. Kozuki et al. 2014 — Muscle-Tendon Complex Control by "Tension
    Controlled Muscle" and "Non-linear Spring Ligament" for Kenshiro,
    BioRob 2014 (TCM + NSL; joint trajectory under external force).
    http://vigir.missouri.edu/~gdesouza/Research/Conference_CDs/BioRob_2014/media/files/0243.pdf
38. IEEE Spectrum — This Robot Can Do More Push-Ups Because It Sweats
    (Kengoro porous aluminium skeleton, perspiration cooling; secondary).
    https://spectrum.ieee.org/this-robot-can-do-more-pushups-because-it-sweats
39. Yoshimura, Kawaharazuka & Okada 2026 — Accelerating Musculoskeletal
    Robotics Through Parametric Design and 3D-Printed Flexible
    Structures, Advanced Intelligent Systems, e70537 (all §4.2 figures:
    TPU 95A, Prusa XL, ROM, ±1.5 Nm hip torque, 999-cycle fatigue,
    creep/relaxation, 20–40 h prints, Bowden efficiency).
    https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.70537
40. Yoshimura et al. — project page (ROM summary, stepping conditions,
    999 cycles, no rupture).
    https://ssk-yoshimura.github.io/muscle-leg/
41. 3DPrinting.com — University of Tokyo Team 3D Prints Robot Legs With
    TPU Muscles and Ligaments (print times, supported stepping; secondary).
    https://3dprinting.com/news/university-of-tokyo-team-3d-prints-robot-legs-with-tpu-muscles-and-ligaments/
42. Penn State — Improving Performance & Minimizing Fatigue in 3D-Printed
    Prosthetic Finger Joints (rolling-contact, hinge, cross-axis flexural
    pivot joints; delamination problem).
    https://sites.psu.edu/edog/research/improving-performance-minimizing-fatigue-in-3d-printed-prosthetic-finger-joints/
43. TU Delft — Strength and Fatigue Analysis of FDM-fabricated
    Non-assembly Bi-material Compliant Mechanisms (PLA–TPU: 4/6 groups
    met strength, none demonstrated fatigue durability).
    https://repository.tudelft.nl/record/uuid:d56d1fb2-f863-4c77-bbb4-a406f365e926
44. York University — Design of a Shape Memory Alloy Coil Actuated
    Robotic Finger with Compliant Joint Antagonists (TPU compliant finger;
    hysteresis characterisation).
    https://yorkspace.library.yorku.ca/items/1a33e02e-dae0-40bb-ab4a-20c5a550f79e
45. Liu et al. 2018 — Flexure Hinge Based Fully Compliant Prosthetic
    Finger (Springer; monolithic printed finger, 3D hinge design).
    https://www.springerprofessional.de/en/flexure-hinge-based-fully-compliant-prosthetic-finger/14227050
46. Medical Art Prosthetics — Development of a Fully Actuated Realistic
    Finger Prosthesis (fatigue to 1,000 cycles: both samples failed
    before 1,000 cycles on a loosened screw; 282.66 N mean bending
    failure). https://medicalartprosthetics.com/wp-content/uploads/2018/05/Final_Manuscript-Finger_Prosthetic.pdf
47. This repo — knee-extensor-problem.md (200 Nm / 4,348 N reference
    peak at 46 mm; DMSP-40 1M cycles at 6,000 N).
    [knee-extensor-problem.md](knee-extensor-problem.md)

*Typical values, not design minimums. Verify against the datasheet of
the exact part before designing to any number on this page.*
