# Spine and torso: articulated designs, compliance, and load paths with proximal motor mass

**Date:** 2026-12-22 (Tuesday — 3D body plan rotation)
**Backlog item:** `docs/research-queue.md` → 3D body plan → "Spine & torso:
articulated spine designs, compliance, load paths with proximal motor mass"
**Status:** research note, sourced. Derived numbers are marked *[computed]*
with their arithmetic shown; anything not verified against a source opened
for this note is flagged **unverified** in place and collected in §8.

**Relation to the rest of the repo.** `body-plan-research-map.md` §2.12 posed
the question — rigid torso, 3-DOF waist, or many-vertebra spine — and
`arxiv-body-design-update-2026-11.md` §4 found articulated-spine work nearly
absent from arXiv in 2024–2026, calling it a literature gap. This note is
the targeted non-arXiv pass that sweep asked for: conference and journal
papers, lab pages, and vendor specifications. It reuses the reference body
from `scaling-laws-body-size.md` (1.8 m / 100 kg anchor, knee demand
200 Nm) and the proximal-mass strategy from `tendon-drive.md` §3, and
connects to `joint-design-survey.md` for bearing classes rather than
repeating it. The short version of the arXiv finding survives contact with
the wider literature, with one 2025 exception (§3.3).

**Counting convention.** As in `tendon-driven-hands.md`, three numbers are
kept separate: **kinematic DOF** (freedoms that can move, including passive
and coupled), **actuated DOF** (independently driven channels), and
**motors**. A ten-joint spine with 3 DOF per joint is 30 kinematic DOF; if
eight tendons drive it, it has at most eight actuated DOF. Conflating these
is the commonest error in spine comparisons, and several vendor totals
below cannot be decomposed at all — those are reported as totals only.

## Key findings (up front)

1. **The waist is a hip-class joint, not an accessory.** At the 100 kg /
   1.8 m reference scale, everything above an L5/S1-equivalent waist joint
   masses about 49 kg with its centre of mass (CoM) about 0.34 m above the
   joint *[computed, §1.3]*. Holding a 45° bow takes ≈116 Nm of waist
   pitch torque; bowing 45° while holding 10 kg at arm's length takes
   ≈185–196 Nm — the same bracket as the repo's 200 Nm knee anchor.
   Unitree's published H1-2 waist rating, about 220 Nm, sits exactly in
   this bracket [21]. Any spine architecture that cannot react ~200 Nm
   in pitch at this scale is a posture device, not a load path.
2. **Industry has converged on 1–3 waist DOF in a rigid torso, and the
   variation is in range, not count.** Valkyrie, HRP-5P, COMAN, iCub, and
   DLR Justin all use a 3-DOF waist/torso [12][14][16][17][18]; TORO and
   Robonaut 2 use 1 DOF [13][15]; Unitree sells 1 waist DOF with two more
   as an option [21][22]; 1X lists a 2-DOF spine [38]. What the newest
   machines change is travel: HRP-5P's waist yaws 300° [14], Atlas
   advertises continuous rotation and rotates its torso 180° in
   demonstrations [19][20]. Nobody shipping a working humanoid uses a
   multi-vertebra spine.
3. **Multi-vertebra spines exist only in musculoskeletal research robots,
   and they are bought with actuator count.** Kenta's ten-joint spine
   needed forty tension-sensed muscles [27]; Kenshiro put 76 of its 160
   muscles in the trunk and got 11 spine DOF [29]; ECCEROBOT's four-
   vertebra chain is held up by antagonistic muscle groups on four sides
   [32]. These machines demonstrate posture variety and compliance, not
   load carriage, and none publishes a waist torque rating usable for
   sizing. The one recent load-bearing compliant spine, Flexinoid
   (2025), uses five tensegrity vertebrae and only 2 motors, with
   −30°/+65° flexion and ±30° lateral bending [34] — but at ~15 kg
   payload demonstration scale, with whole-body locomotion explicitly
   out of scope.
4. **Compliance in the torso is mostly bought at the joint, not in the
   column.** Series-elastic waists (Valkyrie [12]), torque-sensed stiff
   waists (Justin, TORO [15][16]), and COMAN's series-elastic joints
   [17] deliver impact absorption and force limiting while keeping a
   rigid, instrumentable load path. A compliant *column* adds three
   specific things a compliant joint does not: distributed curvature
   (natural-looking bending, no single pinch point), shock attenuation
   between pelvis and head, and passive shape change under load. It
   costs state estimation (no single encoder reads the bend), tendon
   length stability (§4.3), and a defined power-loss posture (§6).
5. **Tendon routing across a bending spine is a first-order coupling,
   not a detail.** A tendon routed 80 mm from the spine's neutral axis
   changes length by ≈63 mm over a 45° total bend *[computed, §4.3]* —
   larger than the elastic stretch budget worked in `tendon-drive.md`
   for whole limb tendons. Either tendons cross the spine near the
   neutral axis, or every distal joint needs spine-angle feedforward,
   or antagonistic pairs are routed symmetrically so the coupling
   cancels in differential mode. This single number should decide
   where shoulder and hip motors may sit relative to the waist.
6. **Proximal motor mass belongs low.** Moving a 12 kg battery from
   pelvis height to chest height raises whole-body CoM by ≈48 mm at
   100 kg scale and adds ≈1.9 kg·m² of pitch inertia about the waist
   *[computed, §5.2]*; 8 kg of shoulder motors in the chest instead of
   the pelvis adds ≈1.6 kg·m². The torso battery packs in Figure 02 and
   Optimus (2.25–2.3 kWh, secondary sources [24][25]) are packaging
   decisions that spend balance margin; a pelvis battery spends none
   of it but competes with hip motors for the same volume.
7. **Recommendation (§7):** Phase 1 should build a rigid pelvis and
   rigid chest joined by a 2-DOF actuated waist (pitch + yaw) with a
   passive, damped, lockable roll compliance, sized for 250 Nm pitch
   peak at reference scale, battery and hip motors in the pelvis,
   shoulder motors in the chest only if their tendons cross the waist
   near the neutral axis. A multi-segment compliant column is a
   Phase 2 research track gated on three bench measurements (§7.4),
   not the primary structure.

## 1. The human baseline: what a torso actually carries

### 1.1 Segment masses

The de Leva (1996) adjustments to the Zatsiorsky–Seluyanov segment
parameters give, for males, head 6.94% and trunk 43.46% of body mass, with
upper arm 2.71%, forearm 1.62%, and hand 0.61% per side [1][2]. The trunk
figure includes the pelvis; a widely used model split puts torso at
32.29% and pelvis at 11.17% (summing to the same 43.46%), with head
6.94% [2]. Female values are close: trunk 42.57%, head 6.68% [1].

*[Computed]* at the 100 kg reference mass:

| Segment | Fraction | Mass at 100 kg |
|---|---:|---:|
| Trunk (incl. pelvis) | 43.46% | 43.5 kg |
| — of which torso above pelvis | 32.29% | 32.3 kg |
| — of which pelvis | 11.17% | 11.2 kg |
| Head (incl. neck) | 6.94% | 6.9 kg |
| One arm (upper + forearm + hand) | 2.71+1.62+0.61 = 4.94% | 4.9 kg |
| **Head + arms + torso (HAT, above L5/S1)** | **32.29+6.94+2×4.94 = 49.11%** | **≈49 kg** |

So the waist joint of a human-proportioned 100 kg body carries roughly
half the body mass above it, before any payload, battery, or motor mass
is added. Whole-body CoM height in standing adults is measured at about
57% of stature in males (57.03 ± 0.79% by reaction board in one study)
[11] — *[computed]* 1.03 m at 1.8 m stature, i.e. close to waist height,
which is why waist pitch torque and whole-body balance are so tightly
coupled.

### 1.2 Range of motion by region

Human spine motion is distributed, and the distribution is uneven:
rotation lives in the neck and thorax, flexion in the lumbar spine and
hips, and no single joint does much of anything.

- **Lumbar:** in-vivo stereo radiography in young males found flexion
  plus extension of approximately 14° at each lumbar intervertebral
  joint, about 2° of axial rotation per joint, and lateral bending of
  about 10° at the upper three levels falling to 6° at L4/5 and 3° at
  L5/S1 [5]. Summed over five levels that is roughly 70° of
  flexion–extension, ~10° of axial rotation, and ~39° of lateral
  bending *[computed from per-level values]*. In-vitro whole-lumbar
  measurements give per-level flexion of 5.8–10.0° and extension of
  3.7–7.8° depending on level [6]; a finite-element L1–L5 model
  validated against in-vitro data totals 30.9° flexion–extension,
  29° lateral bending, 13.7° axial rotation under pure-moment loading
  [7] — smaller than voluntary in-vivo totals because the applied
  moments (7.5 Nm class) are submaximal. The honest summary is a
  range, not a constant: lumbar flexion–extension ≈30–70° depending on
  method and effort, axial rotation only ≈10–14°.
- **Thoracic:** the least flexible section in flexion/extension in a
  30-year in-vitro data collection (1,139 functional spinal units;
  pure moments 2.5 Nm cervical, 5 Nm thoracic, 7.5 Nm lumbar), while
  allowing moderate lateral bending and axial rotation [9]. A
  secondary compilation gives thoracic flexion 26°, extension 22°,
  lateral bending 30° per side, axial rotation 47° per side
  (**unverified** against a primary source in this pass) [8].
- **Cervical:** very flexible in flexion/extension, with C1–C2 as
  flexible in axial rotation as the subaxial cervical spine combined
  [9]. The same secondary compilation gives cervical flexion 64°,
  extension 63°, lateral bending 49° per side, axial rotation 85°
  per side (**unverified**) [8].

Two design readings follow. First, a robot waist that yaws ±40° and
pitches −30°/+70° (the human column in iCub's waist specification
table [18]) already covers the human lumbar envelope; HRP-5P's 300°
waist yaw [14] and Atlas's continuous rotation [19] are
superhuman-range choices made for manipulation geometry, not anatomy.
Second, human trunk *twist* is mostly thoracic and cervical, not
lumbar — a single yaw joint at the pelvis is anatomically the wrong
place for twist, and the right place for it (upper chest) is where a
robot's shoulder girdle and head already compete for volume. §7
returns to this.

### 1.3 Trunk bending moments at reference scale

**Stated assumptions** (all *[computed]* results below inherit them):
reference body 100 kg, 1.8 m; waist joint at L5/S1-equivalent height;
segment masses from §1.1 (torso 32.3 kg, head 6.9 kg, arms 9.9 kg
total, HAT = 49.1 kg); segment CoM distances above the waist joint
along the trunk axis: torso 0.28 m, head 0.62 m, arms 0.35 m (arms
hanging). These distances are modelling choices, not sourced anatomy —
flagged as such; the first moment they produce is what matters:

- First moment Σ m·d = 32.3×0.28 + 6.9×0.62 + 9.9×0.35
  = 9.04 + 4.28 + 3.47 = **16.79 kg·m**
- HAT CoM distance = 16.79 / 49.1 = **0.342 m** above the waist joint
- Static pitch torque at trunk angle θ from vertical:
  τ = Σ m·d · g · sin θ = 16.79 × 9.81 × sin θ = 164.7 × sin θ Nm

| Posture | θ | τ *[computed]* |
|---|---:|---:|
| Upright | 0° | 0 Nm (idealised; see below) |
| Slight lean | 10° | 164.7 × 0.174 = 28.6 Nm |
| Lean | 30° | 164.7 × 0.500 = 82.3 Nm |
| Bow | 45° | 164.7 × 0.707 = **116.4 Nm** |
| Deep bow | 60° | 164.7 × 0.866 = 142.6 Nm |
| Trunk horizontal | 90° | 164.7 Nm |
| Lateral bend 20° (roll) | 20° | 164.7 × 0.342 = 56.3 Nm |

Carrying cases *[computed]*:

- **Bow 45° + 10 kg held with load centre 0.70 m horizontally from the
  waist joint:** 116.4 + 10 × 9.81 × 0.70 = 116.4 + 68.7 = **185.1 Nm**
- **Bow 45° + 10 kg at the end of arms extended along the trunk axis**
  (load 1.15 m from waist along trunk; horizontal offset
  1.15 × sin 45° = 0.813 m): 116.4 + 10 × 9.81 × 0.813 = **196.2 Nm**
- **Upright, 10 kg held forward at 0.65 m horizontal offset:**
  10 × 9.81 × 0.65 = **63.8 Nm** (plus the arms' own forward shift,
  neglected here — stated simplification)

Upright τ = 0 is an idealisation: a real trunk CoM sits slightly
forward of the L5/S1 axis and balance corrections are continuous, so
the working upright torque is small but never zero, and its *sign*
flips with sway. The design numbers are the bow cases: **a waist that
must bow and carry at 100 kg scale is a ~200 Nm pitch joint**, before
dynamics, safety factor, or a heavier-than-human torso (battery,
motors) are added. For scale, that equals the repo's 200 Nm knee
anchor at the same body mass.

### 1.4 Spine compressive load, and why robots should not copy the lever

Human lumbar compression is dominated not by body weight but by the
extensor muscles' short moment arm: the erector spinae act roughly
5 cm posterior to the L5/S1 disc centre, a fixed value used across
biomechanical models (with errors up to ~20% against MRI-measured
arms) [10]. *[Computed]* with that 0.05 m arm, the 45° bow above
needs extensor force F = 116.4 / 0.05 = 2,329 N, and disc compression
≈ F + axial weight component = 2,329 + 49.1 × 9.81 × cos 45°
= 2,329 + 341 = **2,670 N**. The bow-plus-10 kg case:
F = 185.1 / 0.05 = 3,702 N; compression ≈ 3,702 + 59.1 × 9.81 × 0.707
= 3,702 + 410 = **4,112 N**.

Against the occupational criteria: the revised NIOSH lifting equation
uses L5/S1 compression of 3.4 kN as the biomechanical criterion
defining increased low-back injury risk [3]. In-vivo intradiscal
pressure at L4–L5 in one 70 kg volunteer was 0.5 MPa relaxed standing,
1.1 MPa standing flexed forward, and 2.3 MPa lifting 20 kg with a
rounded back versus 1.1 MPa holding it close [4] — posture and load
distance, not load alone, set the spinal load.

The robot lesson is inverted from the human one. A human spine is
compression-limited because its actuators pull at 5 cm. A robot waist
with a rotary actuator on the joint axis reacts the same 116–196 Nm
as *torque in a gearbox and bearing*, with axial compression of only
the HAT weight component (341–482 N *[computed]*: 49.1 × 9.81 = 482 N
upright). Copying the human lever — tendon extensors at small offset
behind a compliant column — re-imports kilonewton compression into
the structure for no benefit, unless the offset is made much larger
than anatomy allows. §5.3 quantifies the tendon-spine version.

## 2. Rigid torso + 1–3 DOF waist: the working consensus

### 2.1 Research humanoids

**Valkyrie (NASA R5).** 44 DOF total; the 3-DOF waist is a pair of
parallel linear series-elastic actuators (SEA) providing pitch and
roll, on top of a rotary SEA providing yaw; the torso houses the two
linear waist actuators plus computers and power, the pelvis houses
the waist yaw actuator and two IMUs, and the pelvis is the base frame
[12]. Mass is reported as 300 lb (≈136 kg) at 6 ft 2 in on NASA's fact
sheet, and 129 kg / 1.87 m in the journal paper — version differences,
both sourced [12]. *Transfers:* the waist split across the joint
(linear actuators in the torso, yaw in the pelvis), pelvis-as-base-frame
with IMUs in the pelvis, SEA compliance at the waist itself. *Does
not:* no published waist torque rating was found in this pass (gap
G2).

**Robonaut 2.** 42 independent DOF including a single-DOF waist, 3-DOF
neck, 7-DOF arms; compute in the torso because the head is full of
cameras [13]. A torso-only station robot, so its 1-DOF waist is weak
evidence for a walking body — but it is evidence that manipulation
alone does not demand waist pitch/roll if the arms and base can
compensate.

**HRP-5P (AIST).** 182 cm, 101 kg, 37 DOF with 3 in the waist; waist
rotation range 300° against a stated human equivalent of 80°; joint
torque and speed roughly doubled over the revised HRP-2 via
higher-output motors, drive cooling, and multi-motor joints; handles
~11–13 kg panels with both arms [14]. At almost exactly the repo's
reference mass, this is the closest published analogue: a 3-DOF
waist, superhuman yaw range, and torque bought with motor mass and
cooling in the torso. No absolute waist torque is published (gap G2).

**TORO (DLR).** 1.74 m, 76.4 kg, torque sensors in (almost) all
joints, and a **1-DOF torso** within 39 DOF total (legs 2×6, arms
2×6, hands 2×6, torso 1, neck 1) [15]. A walking, stair-climbing,
multi-contact balancing platform that deliberately spends its DOF
budget elsewhere. *Transfers:* proof that 1 waist DOF does not block
serious bipedal research when joints are torque-controlled.

**DLR Justin.** 3-DOF torso, torque sensors in all joints, 1 kHz
whole-body control, upper body ≈45 kg, nominal load 15 kg [16]. The
conservative industrial reference the body-plan map already cites:
few spine DOF, very well instrumented. Its torso exists to extend
manipulation workspace (floor to ~2 m), which is the honest job
description of most robot waists.

**COMAN (IIT).** Child-sized (94.5 cm, 31.2 kg), 3-DOF waist within
31 DOF in one description (6 per leg, 7 per arm, 3 waist, 2 neck),
14 series-elastic joints, IMU in the waist [17]. Compliance is in
the joints (SEA), not the column; the waist IMU placement is notable
— the sensor sits at the joint whose state the balance controller
most needs.

**iCub.** 3-DOF waist (pitch/roll/yaw) in a ~90 cm, <23 kg open
platform; waist pitch and yaw implemented with a cable differential
for stiffness; specified waist ranges roll ±90°, pitch −10°/+90°,
yaw ±60°, against human comparison values roll ±35°, pitch
−30°/+70°, yaw ±40° [18]. *Transfers:* the cable-differential waist
is a rare published case of tendon transmission *at* the waist
rather than across it, and the range table is a useful
superhuman-but-bounded target. Child scale limits torque transfer.

### 2.2 Commercial humanoids (vendor-stated only)

**Atlas (Boston Dynamics, electric).** Vendor page: 1.9 m, 90 kg,
56 DOF, continuous range of motion, 30 kg sustained / 50 kg instant
weight capacity [19]. Vendor blog: the robot rotates its torso
180°, actuators have infinite rotation achieved by eliminating cables
across joints [20]. Waist DOF count and waist torque are **not
published** in the sources opened; "continuous" range and the 180°
torso rotation are the usable facts. *Transfers:* eliminating cables
across the waist joint is the commercial answer to §4.3's coupling
problem — at the cost of putting actuation and electronics on both
sides of the joint.

**Unitree H1 / H1-2 and G1.** The H1-2 (178 cm, ~70 kg, 27 DOF)
publishes the single most useful waist number in this survey:
**waist joint ultimate torque about 220 Nm**, alongside hip about
220 Nm and knee about 360 Nm, with crossed-roller joint output
bearings [21]. The smaller G1 base model has 1 waist DOF (yaw,
±155°), with two additional waist DOF optional on the EDU version
(secondary source, **unverified** against Unitree's own G1 page in
this pass) [22]. *Transfers:* waist torque in the hip class, sold as
an option ladder — 1 DOF standard, 3 DOF if you pay.

**Apptronik Apollo.** 173 cm, 73 kg, 25 kg payload; total DOF
reported inconsistently across secondary sources (30–71 depending on
counting) [23]. A MuJoCo Menagerie model of Apollo has a 3-DOF torso
(yaw ±0.83 rad ≈ ±47.5°, roll ±0.21 rad ≈ ±12°, pitch −0.31/+1.35
rad ≈ −17.5°/+77.5°) [23] — that is a simulation model's joint
limits, **not** a vendor hardware specification, and is flagged as
such wherever used. The pitch asymmetry (far more forward than back)
matches the human lumbar pattern in §1.2 and iCub's table [18].

**Figure 02, Optimus, Digit.** For these, waist DOF and torque could
not be verified from vendor sources in this pass and are **not**
asserted. What secondary sources consistently report is torso
battery placement: Figure 02 a 2.25 kWh pack integrated into the
torso [24], Optimus a 2.3 kWh torso pack [25]; Digit is a 1.75 m,
65 kg, 28-DOF tote handler in current commercial form [26]. Optimus
torso actuator counts in secondary teardowns disagree with each
other (2 torso actuators in one breakdown [25]); treat all such
numbers as **unverified**. The gap itself is a finding: the newest
commercial machines publish payload and runtime, not waist
kinematics.

**1X NEO.** Vendor order page lists spine 2 DOF (hands 22×2, arms
7×2, neck 3, legs 6×2), 5′6″, 66 lb (≈30 kg), soft body of custom
3D lattice polymer, joints covered so the surface is pinch-proof,
low-inertia tendon drives with 95% backdrivability claimed [38].
At 30 kg this is a different mass class from the 100 kg reference,
but it is the only current commercial machine that names a "spine"
DOF count at all — and the count is two.

### 2.3 What the consensus actually is

Across research and commercial machines that publish the number,
waist/torso actuated DOF is 1, 2, or 3 — never more — in a torso
that is otherwise rigid. The design energy goes into range
(300° yaw, continuous rotation), torque (220 Nm class), sensing
(torque sensors, waist IMU), and cable management across the joint.
That is either a settled optimum or a collective blind spot; §3
examines the machines built to test the alternative.

## 3. Multi-vertebra and compliant-column spines

### 3.1 Musculoskeletal humanoids (University of Tokyo lineage)

**Cla / flexible-spine robot (2001).** Five-jointed flexible spine,
each joint (vertebra) 3 DOF (roll/pitch/yaw) with silicone rubber
disks between ball-and-socket joints — 15 kinematic DOF — controlled
by eight tension-sensed tendons, motors housed in clavicle-like and
pelvis-like end structures [28]. Eight actuators for 15 DOF: the
spine is underactuated by design, posture set by tendon tension
balance.

**Kenta (2002).** Whole-body tendon-driven humanoid; spine of ten
joints with vertebrae, rubber disks, ribs, and forty muscles
equipped with tension sensors, explicitly modelled on the human
spine; joint flexibility controllable via tendon tension [27].
Forty spine muscles is the number to remember: it is more actuators
than most complete commercial humanoids have joints.

**Kenshiro (2012) / Kengoro (2017).** Kenshiro: 158 cm, 50 kg,
160 pulley-like muscles (50 legs, 76 trunk, 12 shoulder, 22 neck),
64 DOF excluding hands, of which 11 in the spine, aluminium bones
including a rib cage, joint torque near human at 70–100°/s joint
speed [29]. Kengoro: 114 DOF (174 including hands), skeleton
mimicking human spine, ribs, and scapula; muscle fidelity 49.1%
excluding hand/foot inner muscles [30]. These are science platforms
for studying human motor control; their spine DOF buys anatomical
fidelity and human-like pose, and their published demonstrations
(chin-ups, push-ups, sit-ups [30]) are posture feats, not payload
carriage. No waist/spine torque rating is published in the sources
opened (gap G2).

**Kojiro / Musashi.** Musashi modularises the musculoskeletal idea:
joint modules that measure joint angle directly, muscle modules
winding Dyneema wire, nonlinear elastic units; 74 muscle modules in
the whole body in one description, spine treated as an underactuated
structure [31]. The modularisation is itself the lesson — Kenshiro/
Kengoro-style integration made maintenance and reconfiguration hard
enough that the successor's headline feature is serviceability.
MusashiOLegs, a legs platform, has 3 DOF in its spine joint [31] —
notably fewer than Kenshiro's 11.

### 3.2 Anthropomimetic torsos (ECCEROBOT lineage)

ECCE-1 (refurbished CRONOS) had 44 tendon-driven actuators; the
torso is held vertical by a chain of four vertebra-like elements
separated by compliant disks, bending in sagittal and coronal
planes, moved by agonist–antagonist muscle groups on all four sides
of the spinal structure plus an additional front actuator to assist
with the heavy static load [32]. Four torsos were built, the last
with detailed spine and shoulder-girdle replicas, mounted on a
mobile base — no legs, no walking, no payload rating [32]. The
extra abdominal actuator is the telling detail: even at torso-only
scale, a compliant column needs help with the static gravity moment
that §1.3 computes. Secondary coverage reports the spinal disks
compressing over a day so the robot had to lie down at night to
recover (**unverified**, single secondary source) — creep in the
compliant element is a real failure mode for this architecture
class, consistent with the tendon-creep analysis in
`tendon-drive.md`.

### 3.3 Continuum, tensegrity, and cable-driven spines (incl. 2024–2026)

**Acroban (2011).** 70 cm, 30 DOF, multi-articulated compliant
vertebral column with 5 DOF, combining mechatronic compliance
(torque-controlled servos) with structural compliance (flexible
materials, springs, elastics); the spine is used for lateral mass
transfer in gait, relieving the hip joints, and for semi-passive
energy accumulation/release with the arms [33]. Small and light,
but the clearest published case of a spine earning its keep in
locomotion dynamics rather than posture.

**Flexinoid (2025).** The one recent load-bearing compliant spine
found. Five vertebrae, each a rigid PETG 3D-printed body with
tensegrity struts (50 mm) and flexible TPU cables (1.75 mm);
per-vertebra motion flexion 25°, lateral bending ±10°, rotation
±0.41°; total spine DOF stated as 12; whole-spine flexion
−30°/+65°, lateral bending ±30°; only 2 motors for multi-directional
movement; stability demonstrated supporting ~15 kg payload [34].
The authors state plainly that whole-system dynamic performance
(full locomotion, disturbance rejection) is outside the study's
scope [34]. *Transfers:* tensegrity pretension gives intrinsic
stability and shock absorption with very few motors; printed
vertebrae are cheap. *Does not yet:* 15 kg payload demonstration
versus the 49 kg HAT mass at reference scale; rotation is
essentially absent (±0.41° per vertebra *[computed]* ≈ ±2° total);
TPU cable creep and fatigue life unreported (gap G4).

**Cable-driven parallel / continuum spine mechanisms (2026).** Two
recent mechanism papers show where continuum-spine work now lives —
component studies, not humanoids. A cable-driven parallel robot
replicating cervical-spine motion achieves 30° maximum bending
under 0–80 N cable tensions with operational stiffness modulated
3900–4700 N/m in simulation [36]. A twisted-string-actuator
variable-stiffness continuum robot in a spine-like configuration
reports stiffness rising from 13.47 N/m to 31.5 N/m and maximum
load from 4.2 N to 13.9 N under a 2 N test load [35]. Both are
orders of magnitude below torso load scale (HAT weight alone is
482 N *[computed]*); they are stiffness-modulation mechanism
evidence, not spine candidates. A 2026 bionic-spine cable-driven
hyper-redundant manipulator reports average stiffness 0.709 N/mm
(= 709 N/m) and repeatability ≤1.6 mm [42] — again manipulator
scale, but a useful stiffness datum: even a "high stiffness"
continuum spine is ~700 N/m, so a 482 N HAT load would deflect it
~0.68 m *[computed: 482/709]* if that stiffness held at torso
scale, which it would not. Continuum columns do not carry torsos;
they carry end-effectors.

### 3.4 Soft and printed compliant torso structures

**1X NEO's lattice body** (§2.2) is the commercial instance: custom
3D lattice polymer wrapping the hardware for cushioning, joints
covered against pinch, 2-DOF spine [38]. The lattice is a *surface
and safety* structure over a conventional jointed skeleton, not the
load path — an important distinction for §7.

**EPFL programmable lattice (2025).** A single foam/resin lattice
whose unit cells are geometrically programmed to span soft-tissue
to rigid behaviour; demonstrated on an elephant robot with a soft
twisting/bending trunk and stiffer leg joints, elastic modulus
25–300 kPa in secondary reporting [37]. *Transfers:* graded
stiffness in one print is exactly what a torso shell wants (soft
over ribs, stiff along the spine line). *Does not:* modulus in the
tens-to-hundreds of kPa is padding, not structure — a 200 Nm waist
moment needs a load path roughly three orders of magnitude stiffer
in bending than these lattices provide at torso dimensions
*[computed order-of-magnitude, gap G5]*.

**Poppy / printed compliant humanoids.** Child-scale (84 cm,
3.5 kg) open humanoid with 3D-printed structure and compliance
tuned in the servos [37, secondary]. Evidence for printed structure
at small scale and for fall robustness through compliance; not
evidence at 100 kg.

### 3.5 Summary table

| Machine | Spine/waist kinematic DOF | Actuated DOF / motors (spine) | Published torque / load | Scale |
|---|---:|---:|---|---|
| Valkyrie [12] | 3 (pitch/roll/yaw) | 3 SEA (2 linear + 1 rotary) | not published | 129–136 kg |
| Robonaut 2 [13] | 1 | 1 | arm holds 20 lb/pose | torso only |
| HRP-5P [14] | 3, yaw 300° | not stated | handles 11–13 kg panels | 101 kg |
| TORO [15] | 1 | 1 | not published | 76.4 kg |
| Justin [16] | 3 | 3 | 15 kg nominal load | 45 kg upper body |
| COMAN [17] | 3 | 3 (SEA joints in body) | not published | 31.2 kg |
| iCub [18] | 3, cable differential | 3 | not published | <23 kg |
| Atlas electric [19][20] | not published; continuous ROM | not published | 30 kg sustained / 50 kg instant capacity | 90 kg |
| Unitree H1-2 [21] | 1 waist (inferred from 27-DOF breakdown; **unverified** label) | 1 | **waist ≈220 Nm** | 70 kg |
| Unitree G1 [22] | 1 (+2 optional EDU) | 1–3 | knee 90/120 Nm; waist not published | ~35 kg (secondary) |
| Apollo [23] | 3 in MuJoCo model only | — | 25 kg payload | 73 kg |
| 1X NEO [38] | spine 2 | tendon drives | lift 154 lb, carry 55 lb (vendor) | ~30 kg |
| Cla (2001) [28] | 15 (5×3) | 8 tendons | not published | research |
| Kenta [27] | 10 joints | 40 muscles | not published | research |
| Kenshiro [29] | 11 spine DOF | 76 trunk muscles | near-human joint torque (qualitative) | 50 kg |
| Kengoro [30] | multiple spine joints | 124 muscles class (secondary) | not published | ~56 kg (secondary) |
| Musashi [31] | underactuated spine | 74 muscle modules whole body | not published | research |
| ECCE torsos [32] | 4-vertebra chain | 44 actuators (Ecce-1, whole torso) | not published | torso only |
| Acroban [33] | 5 | servo + passive springs | not published | 70 cm |
| Flexinoid [34] | 12 stated; 5 vertebrae | 2 motors | ~15 kg payload demo | human-scale claim |

## 4. Compliance: what it buys, what it costs

### 4.1 What torso compliance buys

- **Impact and contact softening.** Series elasticity at the waist
  (Valkyrie [12], COMAN [17]) and torque-sensed stiff joints with
  impedance control (Justin [16], TORO [15]) both cap the force a
  torso can exert or transmit before the controller yields. The
  relevant external yardstick is the collaborative-robot
  power-and-force-limiting limits: quasi-static (clamping) force
  limits of 140 N at the sternum, 110 N abdominal, 210 N at the
  5th lumbar vertebra, with transient limits at twice those values
  (secondary reproduction of ISO/TS 15066 Annex A, now carried into
  ISO 10218-2:2025; **unverified** against the standard text, which
  is paywalled) [39]. A rigid 49 kg HAT mass moving at even modest
  speed carries momentum that makes those limits hard to meet by
  control alone; passive compliance is the part that works before
  the control loop does.
- **Balance and gait.** Acroban's spine performs lateral mass
  transfer that relieves the hips [33]; Flexinoid's authors argue
  trunk DOF redistributes load so hip/knee actuators stay within
  limits, and that spinal motion damps head acceleration for vision
  [34]. A waist that can shift the HAT CoM laterally by bending
  20° moves it *[computed]* 0.342 × sin 20° = 0.117 m — a large
  balance authority compared with ankle strategy alone.
- **Force limiting by structure.** A compliant column's stiffness
  is a hard cap on transmitted force for a given deflection,
  independent of software state — the property ECCEROBOT's
  designers wanted for human interaction [32].
- **Breathing-like motion.** Quiet human breathing moves ~500 mL
  tidal volume with diaphragm descent of ~1–2 cm; chest
  circumference grows ~6.1 cm from full exhalation to full
  inhalation in healthy young men (secondary sources) [41].
  *[Computed]* 6.1 cm circumference is ~1 cm radial expansion
  (6.1/2π). A social body that must look alive needs ~5–10 mm of
  cyclic chest expansion, not a compliant spine: this is a shell/
  ribcage actuation problem (a few watts, one small actuator),
  and conflating it with spinal compliance over-builds both.

### 4.2 What it costs

- **Control and state estimation.** A 3-DOF waist has three
  encoders; a ten-joint tendon spine has forty tension sensors and
  still needs a geometric model or direct teaching to know its
  shape [27]. Musculoskeletal humanoids cannot generally fit joint
  encoders and must estimate angles from muscle length and vision
  [31]. Every passive DOF is a state the balance controller must
  estimate rather than read.
- **Load path definition.** A rigid torso gives the shoulder
  girdle a known base; a compliant column makes shoulder position
  load-dependent. Manipulation accuracy then depends on spine
  stiffness identification, which drifts with tendon creep and
  temperature.
- **Sensor placement.** IMUs want to be on the segment whose
  orientation matters. Valkyrie puts IMUs in the pelvis (base frame)
  [12]; COMAN puts one in the waist [17]. With a bending column,
  pelvis IMU, chest IMU, and head IMU all disagree during motion,
  and the fusion problem grows with segment count. Head stabilisation
  for vision — the benefit claimed in [34] — is also the cost: the
  head's orientation becomes a control output, not a measurement.
- **Structural margin.** Compliant elements creep (ECCEROBOT disks
  [32], TPU cables [34]), fatigue, and change stiffness with
  temperature and age. A rigid waist's failure modes are bearing
  wear and gearbox backlash — slower and more inspectable.

### 4.3 Tendon routing across a bending spine (quantified)

This is where the spine decision collides with `tendon-drive.md`'s
proximal-mass strategy. If shoulder motors sit in the pelvis (or hip
motors in the chest), their tendons cross the waist. A tendon routed
at offset *r* from the spine's neutral (bending) axis, through a
total bend angle θ, changes path length by approximately

ΔL ≈ r · θ   (θ in radians)   *[computed]*

| Offset r | 15° bend | 30° | 45° | 60° | 90° |
|---:|---:|---:|---:|---:|---:|
| 30 mm | 7.9 mm | 15.7 mm | 23.6 mm | 31.4 mm | 47.1 mm |
| 50 mm | 13.1 mm | 26.2 mm | 39.3 mm | 52.4 mm | 78.5 mm |
| 80 mm | 20.9 mm | 41.9 mm | 62.8 mm | 83.8 mm | 125.7 mm |
| 120 mm | 31.4 mm | 62.8 mm | 94.2 mm | 125.7 mm | 188.5 mm |

Read against tendon-drive numbers: these excursions are the same
order as, or larger than, the entire working tendon travel of a
limb joint. An uncompensated 63 mm length change (80 mm offset,
45° bow) would drive a shoulder or elbow joint through a large
fraction of its range, or spike tendon tension if the joint is
held. Three mitigations, in order of preference:

1. **Route through the neutral axis.** Tendons crossing the waist
   within ~10 mm of the bending axis keep ΔL ≤ ~8 mm at 45°
   *[computed: 0.010 × 0.785 = 7.9 mm]*, and a pitch+yaw waist has a
   well-defined axis intersection to route through. This is the
   tendon equivalent of Atlas eliminating cables across joints
   [20]: make the crossing geometrically inert.
2. **Symmetric antagonistic routing.** A flexor at +r and extensor
   at −r change length by ∓rθ; in differential (joint-angle) mode
   the coupling cancels to first order, leaving a common-mode
   tension change that co-contraction control can absorb. This
   requires the pair to stay symmetric through the bend — true for
   a single waist joint, approximate for a distributed column.
3. **Feedforward compensation.** Measure waist angle(s) and add
   r·θ to each crossing tendon's length command. Works for a
   2–3 DOF waist with encoders; degrades for a compliant column
   whose curvature distribution is estimated, not measured.

Note the asymmetry: motors *above* the waist driving joints *above*
the waist (shoulder motors in chest) and motors *below* driving
joints *below* (hip motors in pelvis) cross nothing. The expensive
crossings are only the ones proximal-mass strategy tempts you into
across the waist. §5 prices both placements.

## 5. Load paths with proximal motor mass

### 5.1 The structural path

Load path, top down: hand payload → arm → shoulder girdle → chest
structure → waist joint → pelvis → hip joints → legs. The waist is
the only element that sees the full HAT-plus-payload moment
(§1.3: up to ~196 Nm static at reference scale, more with dynamics)
*and* the full axial load (482 N upright, 341 N axial + 341 N shear
at 45° bow *[computed: 49.1 × 9.81 × sin/cos 45°]*). Shear at the
waist is not a secondary case: at 45° it equals the axial load,
and any bearing or compliant element must react ~340 N of shear
continuously while bowing, plus the moment.

What bearing class does that imply? A crossed-roller ring reacts
radial, axial, and moment loads in one thin element; the equivalent
load formula converts moment to a force couple 2M/d_p at the roller
pitch diameter [40]. *[Computed]* for M = 200 Nm on a ring with
pitch diameter d_p = 0.16 m (plausible waist diameter at 1.8 m
scale): 2M/d_p = 2 × 200 / 0.16 = 2,500 N equivalent radial load —
small against catalogue static ratings for rings of that size
(representative C0 = 20 kN for a 65 mm pitch ring in the worked
example in [40]; larger rings rate higher). **The waist bearing is
not load-limited; it is stiffness-, play-, and packaging-limited**,
the same conclusion `joint-design-survey.md` reaches for limb
joints. Unitree's choice of industrial crossed-roller output
bearings at all joints including the waist [21] is consistent.
What sizes the waist is the actuator torque (220 Nm class [21])
and the structure that reacts it without flexing the shoulder
base.

### 5.2 Where the heavy things sit: CoM and inertia

*[Computed]* at 100 kg reference, waist joint as origin, heights
along trunk axis:

- **Battery 12 kg** (a ~2.2 kWh pack at the repo's 180 Wh/kg
  planning figure from `scaling-laws-body-size.md` is 12.2 kg;
  Figure 02/Optimus packs are 2.25–2.3 kWh [24][25]): in pelvis at
  waist height vs chest at +0.40 m. Whole-body CoM shift =
  12 × 0.40 / 100 = **0.048 m upward**. Pitch inertia about waist
  added by chest placement = 12 × 0.40² = **1.92 kg·m²**, against
  total HAT point-mass inertia Σ m·d² = 32.3×0.28² + 6.9×0.62² +
  9.9×0.35² = 2.53 + 2.65 + 1.21 = **6.40 kg·m²** — a 30% increase
  in the inertia the waist actuator must accelerate and the balance
  controller must stabilise.
- **Shoulder motors 8 kg** in chest at +0.45 m vs pelvis at
  +0.05 m: inertia 8 × 0.45² = 1.62 vs 8 × 0.05² = 0.02 kg·m²;
  CoM shift = 8 × 0.40 / 100 = 0.032 m.
- **Hip motors** belong in the pelvis by the same arithmetic and by
  §4.3 (their tendons then never cross the waist). The pelvis is
  also where Valkyrie puts waist yaw and IMUs [12] — pelvis as the
  dense, instrumented base frame is a recurring pattern.

The torso-battery machines [24][25] accept the CoM/inertia cost for
packaging (a flat pack fits a chest; a pelvis is already full of
hip actuators). At 100 kg scale the cost is quantifiable and
material: ~5 cm of CoM height is roughly the difference between
male and female mean CoM height fractions [11], spent on a battery.
A split pack (half pelvis, half lower chest, both near waist
height) halves the penalty *[computed]* and keeps each half
serviceable; it is the obvious compromise if pelvis volume runs
out.

### 5.3 If the waist is tendon-driven: compression comes back

Suppose instead of a rotary waist actuator, pitch is driven by
antagonistic tendons at offset r behind/in front of a compliant
column (the Kenta/ECCE pattern [27][32]). Tendon force for the
196 Nm bow-and-carry case: F = τ/r. *[Computed]* r = 0.05 m
(human-like): 3,920 N. r = 0.10 m: 1,960 N. r = 0.15 m: 1,307 N.
That force is also compressive preload on the column, on top of
HAT weight, and it must be maintained by motor holding torque or
brakes whenever the posture is held — the static-load problem
ECCE's extra abdominal actuator was added to help with [32].
Tendon waist drive is viable only with large offsets (deep torso,
tendons at the skin line) or with a lock/brake for held postures.
A rotary actuator with a brake, or a non-backdrivable transmission
stage, holds a bow for free; a tendon pair never does.

### 5.4 Scaling to larger bodies

Waist torque scales as m·L (`scaling-laws-body-size.md`). *[Computed]*
from the 116 Nm 45° bow at 100 kg / 1.8 m (m·L = 180):

| Body | m·L | Ratio | 45° bow torque | Bow + 10 kg* |
|---|---:|---:|---:|---:|
| 1.4 m / 40 kg | 56 | 0.31 | 36 Nm | ~58 Nm |
| 1.8 m / 100 kg | 180 | 1.00 | 116 Nm | 185 Nm |
| 2.7 m / 150 kg (empirical) | 405 | 2.25 | 262 Nm | ~417 Nm |
| 2.7 m / 287 kg (isometric) | 775 | 4.31 | 501 Nm | ~798 Nm |

*Payload held at scaled arm length; payload mass itself not scaled —
stated simplification, so large-body figures are lower bounds.

At the 2.7 m empirical size the waist is a ~400 Nm-class joint; at
isometric mass it is ~800 Nm class, beyond any published humanoid
waist rating found here. The architecture conclusion scales too:
the bigger the body, the more the waist must be a stiff, braked,
bearing-supported rotary joint, and the less a compliant column
can be the primary structure.

## 6. Failure and safety

- **Pinch points.** Every inter-vertebral gap is a closing wedge.
  *[Computed]* a waist actuator delivering 200 Nm reacts 2,500 N at
  an 80 mm radius (200/0.08); even a 50 Nm residual torque is
  625 N at that radius — multiples of the 110–210 N quasi-static
  clamping limits for trunk body regions [39]. A single waist
  joint has one pinch annulus, which a bellows, lattice shell
  [38], or skin can cover; a ten-vertebra column has ten, each
  opening and closing through the bend. Distributed curvature
  reduces per-gap angle (45° over ten joints is 4.5° each) but
  multiplies the sites that must stay covered through skin motion.
- **Power-loss posture.** A rigid waist with a brake or
  non-backdrivable stage freezes in place — possibly mid-bow,
  holding 116 Nm of gravity moment indefinitely, which is a
  recovery problem but not a collapse. A backdrivable waist or
  tendon column without brakes folds: the HAT mass (49 kg) rotates
  down about the waist, head and arms leading. A compliant column
  with pretension (tensegrity [34]) sags to its pretension
  equilibrium — neither locked nor collapsed, and its final shape
  depends on payload. Design requirement, stated plainly: choose
  the power-loss posture deliberately (lock, controlled sag to a
  rest shape, or fold to a known safe shape) and test it; do not
  inherit it from transmission choice. Robonaut 2's climbing legs
  notably lack the brakes its torso has [13] — brake placement is
  a system decision, not a joint default.
- **Fall load through the torso.** *[Computed]* whole-body CoM at
  1.03 m (§1.1) falling to ground releases 100 × 9.81 × 1.03 ≈
  **1,010 J**; the HAT mass alone dropping 0.7 m releases
  49 × 9.81 × 0.7 ≈ **336 J** through whatever stops it. If the
  chest strikes first, that energy transits the waist joint in
  bending/shear at multiples of the static case. A compliant
  column attenuates peak force by extending stopping distance —
  the strongest safety argument for compliance — but the same
  compliance must then survive the deflection without tendon
  derailment or disk extrusion. Atlas's chest is explicitly shaped
  partly as fall protection for its waist actuators (secondary
  source, **unverified**) — fall load path is a designed feature
  in production machines, not an afterthought.
- **Held-posture energy.** A bow held by tendon tension or motor
  current converts §5.3's kilonewtons into continuous heat in the
  torso — the volume with the worst cooling in a skinned body.
  Brakes and locks are thermal components as much as safety ones.

## 7. Recommendation for Xynthetix

### 7.1 Phase 1 architecture (concrete)

1. **Rigid pelvis, rigid chest, one waist joint complex between
   them.** No multi-vertebra column in the primary load path.
2. **Waist DOF: pitch + yaw actuated; roll passive.** Pitch is the
   load axis (116–196 Nm static at reference scale, §1.3) and yaw
   is the manipulation axis (HRP-5P 300° [14], Atlas continuous
   [20] — range is cheap once cables are managed). Roll is where
   compliance is safest: lateral bend authority is real (§4.1,
   0.117 m CoM shift at 20°) but roll torque demand is lower
   (56 Nm at 20° *[computed]*) and a passive, damped, centring
   roll flexure with a lock gives impact softening and natural
   sway without a third hip-class actuator. If bench results
   (§7.4) show roll authority is needed actively, motorise the
   same flexure — the structure does not change.
3. **Ranges:** pitch −25° (extension) / +75° (flexion), yaw ±90°
   minimum with cable/tendon management designed for ±180°,
   passive roll ±15° to hard stops. These sit inside iCub's
   published waist ranges [18] and the Apollo model limits [23],
   and cover the human lumbar envelope (§1.2) with margin.
4. **Torque sizing at 100 kg reference:** pitch actuator ≥250 Nm
   peak, ≥150 Nm continuous (covers 45° bow + carry static
   185–196 Nm with dynamic margin; continuous covers held bow
   116 Nm plus a heavier-than-human torso). Yaw ≥120 Nm peak
   (manipulation and turning inertia; no published comparator —
   gap G3, size by bench test E4). Roll flexure stiffness chosen
   so 56 Nm gives ~10° *[computed: k ≈ 56/0.175 ≈ 320 Nm/rad]*,
   tunable by swapping the flexure element.
5. **Mass placement:** battery in pelvis or split pelvis/lower-
   chest at waist height (§5.2); hip motors in pelvis; shoulder
   motors in chest **only** with tendons that do not cross the
   waist, or crossing within 10 mm of the waist axis intersection
   (§4.3). Compute in chest (Robonaut pattern [13]) — it is light,
   and its cables cross the waist at the axis or via slip-ring/
   rotary union if yaw range demands.
6. **Sensing:** absolute encoders on pitch and yaw, torque sensing
   on pitch (the load axis), IMU in pelvis (base frame, Valkyrie
   pattern [12]) plus IMU in chest; the pair measures waist flexure
   and roll deflection directly. Roll flexure deflection sensor
   (cheap strain or Hall) so passive DOF is still a measured state.
7. **Power-loss:** pitch brake engaged on power loss (lock, §6);
   yaw free-but-damped; roll centres passively. Recovery procedure
   assumes a locked mid-bow is possible.
8. **Shell:** graded-stiffness printed lattice or foam over chest
   and waist annulus as pinch cover and impact padding (NEO
   pattern [38], EPFL lattice [37]) — explicitly not structure.
   Breathing motion (§4.1) as a separate low-power chest-shell
   actuator, ~10 mm radial, decoupled from the waist.

### 7.2 Later phases

- **Phase 2 research track:** a 3–5 segment compliant column
  (tensegrity or disk-stack, Flexinoid/ECCE pattern [32][34]) as a
  *bench article*, gated on E1–E3 below. It enters the body only
  if it carries 49 kg HAT-equivalent mass through the §1.3 bow
  cases with measured stiffness, creep, and power-loss shape —
  the numbers no published compliant spine currently reports.
- **Thoracic twist:** if natural trunk twist is wanted, add a
  second yaw joint at upper-chest level (anatomically where twist
  lives, §1.2) rather than more lumbar segments. One extra rotary
  joint, known state, no column.
- **Stiffness modulation** (stiff to lift, soft to hug — the map's
  §2.12 question): achievable at the Phase 1 waist by impedance
  control on pitch plus lockable roll flexure, without tendon-
  tension tricks. Tendon co-contraction modulation (§5.3) remains
  available if a tendon waist is ever built, at the compression
  cost quantified there.

### 7.3 Decision table

| Criterion | Rigid + 1-DOF waist | Rigid + 2-DOF + passive roll (recommended) | Rigid + 3-DOF waist | Multi-vertebra compliant column |
|---|---|---|---|---|
| Bow + carry 200 Nm class | pitch or yaw only — one axis missing | yes, pitch sized for it | yes | unproven at scale [34] |
| Twist for manipulation | no (or yaw only) | yaw ±90–180° | yaw, range varies | distributed, small per joint |
| Natural bending shape | hinge | hinge + roll sway | hinge | best — distributed curvature |
| Tendon crossing coupling | minimal | managed at axis (§4.3) | managed at axis | worst — curvature estimated |
| State estimation | 1 encoder | 2 encoders + flexure sensor | 3 encoders | model-estimated shape [27][31] |
| Power-loss posture | brake = lock | lock pitch, centre roll | brake = lock | sag/fold, payload-dependent |
| Pinch sites | 1 annulus | 1 annulus | 1 annulus | one per segment gap |
| Actuator count (spine) | 1 | 2 | 3 | 8–40 [27][28] |
| Published precedent at ~100 kg | TORO 76 kg [15] | NEO 2-DOF spine at 30 kg [38]; roll-flexure variant is novel | Valkyrie, HRP-5P, Justin [12][14][16] | none above 56 kg class |
| Main risk | manipulation geometry | roll flexure tuning | cost/mass of 3rd actuator | load, creep, control — all unmeasured |

### 7.4 Gaps and bench experiments

**Gaps (unverified / unpublished in this pass):**
- G1. Waist DOF/torque for Figure 02, Optimus, Digit, Atlas from
  vendor sources — not published in sources opened; secondary
  numbers disagree [24][25][26].
- G2. Waist/spine torque ratings for Valkyrie, HRP-5P, TORO,
  Justin, COMAN, iCub, Kenshiro/Kengoro — none published in
  sources opened. Unitree H1-2's ~220 Nm [21] is the only
  vendor waist torque found.
- G3. Yaw torque demand for turning/manipulation at 100 kg — no
  published comparator; §7.1's 120 Nm is a sizing placeholder.
- G4. Flexinoid TPU cable creep, fatigue, stiffness (Nm/rad), and
  behaviour at 49 kg HAT load [34]; ECCEROBOT disk creep rate [32].
- G5. Printed-lattice torso shell stiffness/energy absorption at
  torso dimensions [37][38]; fall-load attenuation quantified.
- G6. Thoracic/cervical ROM primary values (§1.2 secondary figures
  [8] unverified); segment CoM distances in §1.3 are modelling
  choices, sensitivity untested.
- G7. ISO/TS 15066 trunk force limits against the standard text
  [39] (paywalled); applicability to a free-standing humanoid
  rather than a fixed cobot is itself open.
- G8. Whether any 2024–2026 multi-vertebra humanoid spine exists
  outside arXiv and the venues searched here — absence of evidence
  after a targeted pass, not proof of absence.

**Bench experiments (cheap, decisive, in order):**
- E1. **Three-vertebra tendon segment** (the map's §2.12
  experiment, now with load cases): bending stiffness vs tendon
  tension, hysteresis over a load cycle, creep over 8 h under
  482 N axial + 116 Nm moment equivalent. Pass bar: stiffness and
  creep numbers that survive §1.3 arithmetic.
- E2. **Tendon-crossing rig:** tendon at 10/30/80 mm offset across
  a pitch+yaw waist mock-up; measure ΔL vs angle against §4.3's
  r·θ table, including symmetric-pair cancellation.
- E3. **Roll flexure characterisation:** stiffness, damping,
  hysteresis, lock engagement, 10⁵-cycle fatigue at 56 Nm.
- E4. **Yaw inertia rig:** HAT-equivalent mass distribution on a
  yaw axis; measure torque for manipulation-representative yaw
  accelerations to replace G3's placeholder.
- E5. **Power-loss drop test:** waist mock-up + 49 kg HAT mass,
  brake engagement from 45° bow, locked-posture recovery loads.
- E6. **Pinch-cover test:** shell/bellows over waist annulus
  through full pitch/yaw/roll envelope; probe force at cover
  edges against §6 numbers.

## 8. Sources

1. de Leva segment parameters (adjusted Zatsiorsky–Seluyanov),
   Visual3D documentation — head 6.94%/6.68%, trunk 43.46%/42.57%
   (male/female). http://wiki.has-motion.com/doku.php?id=visual3d:documentation:definitions:adjusted_zatsiorsky-seluyanov_s_segment_inertia_parameters
2. de Leva segment mass table (PMC) and SIMM model split
   (torso 32.29%, pelvis 11.17%). https://pmc.ncbi.nlm.nih.gov/articles/PMC13673559/table/tbl5/ ; https://simtk.org/svn/uwpipeline/Schmitz%20Shriners%20Simulation/shriners.jnt
3. Waters et al., revised NIOSH lifting equation — L5/S1, 3.4 kN
   compressive criterion. https://stacks.cdc.gov/view/cdc/205542
4. Wilke et al. 1999, in-vivo intradiscal pressure — 0.5 MPa
   standing, 1.1 MPa flexed, 2.3 MPa lifting 20 kg rounded back.
   https://pubmed.ncbi.nlm.nih.gov/10222525/
5. Pearcy et al., stereo radiography of lumbar motion — ~14°
   flexion+extension per joint, ~2° axial rotation, lateral
   bending 10°/6°/3°. https://pubmed.ncbi.nlm.nih.gov/3859987/
6. Yamamoto et al., 3D movements of whole lumbar spine — per-level
   ROM and neutral zones. https://pubmed.ncbi.nlm.nih.gov/2603060/
7. Turbucz et al. 2022, lumbar FE models — L1–L5 ROM 30.9°/29°/
   13.7°. https://www.mdpi.com/2076-3417/12/20/10256
8. Anatomy Standard, spine ROM compilation — thoracic/cervical
   figures (**secondary, unverified**).
   https://www.anatomystandard.com/biomechanics/spine/rom-of-spine.html
9. ROM/neutral zone of all spinal segments, 30 years in vitro
   (PMC) — pure moments 2.5/5/7.5 Nm; thoracic least flexible in
   flexion/extension. https://pmc.ncbi.nlm.nih.gov/articles/PMC11881816/
10. Erector spinae moment arm ~5 cm fixed value in models (thesis
    literature review). https://web.njit.edu/~sengupta/student%20papers/thesis%20Xiaopeng.pdf
11. Body CoM location study — male CoM 57.03 ± 0.79% of height
    (reaction board). https://pubmed.ncbi.nlm.nih.gov/24742487/
12. Valkyrie: NASA R5 fact sheet / project page and journal paper
    (3-DOF waist, parallel linear SEA pitch/roll + rotary SEA yaw,
    pelvis base frame with IMUs). https://www.nasa.gov/technology/r5/ ;
    https://sites.utexas.edu/hcrl/wp-content/uploads/sites/3888/2016/01/jfr-nasa-hcrl-final.pdf
13. Robonaut 2 status paper (NASA NTRS) — 42 DOF, single-DOF waist,
    torso compute, torso brakes vs leg brakes.
    https://ntrs.nasa.gov/api/citations/20140000957/downloads/20140000957.pdf?share_frome=aipt
14. HRP-5P (AIST release via Phys.org) — 182 cm, 101 kg, 3-DOF
    waist, 300° waist rotation, 11–13 kg panels.
    https://phys.org/news/2018-11-humanoid-robot-prototype-hrp-5p-capable.html
15. TORO — 1.74 m, 76.4 kg, torso 1 DOF in 39, torque sensors.
    https://elib.dlr.de/101387/1/WBC_TORO_preprint.pdf ;
    https://humanoidobservatory.com/robots/toro/
16. DLR Agile/Table Justin — torso 3 DOF, torque sensors all
    joints, 1 kHz whole-body control, 45 kg upper body, 15 kg load.
    https://www.dlr.de/en/rm/research/robotic-systems/humanoids/agile-justin
17. COMAN manipulation framework paper — 31 DOF, 3 waist, 14 SEA,
    waist IMU. http://www.centropiaggio.unipi.it/sites/default/files/2014_alrfmscbt_humanoids.pdf
18. iCub waist: design papers and 3-DOF differential waist
    assessment — ranges roll ±90°, pitch −10/+90°, yaw ±60° vs
    human ±35°/−30..+70°/±40°. https://www.intechopen.com/chapter/pdf-download/6236.pdf ;
    http://www.isr.ist.utl.pt/vislab/publications/07-JAR-icub-compress.pdf
19. Boston Dynamics Atlas product page — 1.9 m, 90 kg, 56 DOF,
    continuous ROM, 30/50 kg capacity.
    https://bostondynamics.com/products/atlas
20. Boston Dynamics, training Atlas — torso rotates 180°,
    infinite-rotation actuators, no cables across joints.
    https://bostondynamics.com/blog/training-a-humanoid-robot-for-hard-work
21. Unitree H1/H1-2 product page — H1-2 178 cm, ~70 kg, 27 DOF,
    waist joint about 220 Nm, crossed-roller output bearings.
    https://www.unitree.com/h1/
22. Unitree G1 waist configuration (**secondary, unverified**
    against vendor page). https://humanoid.guide/waist-neck-joints-humanoid-robots/
23. Apollo: secondary catalogue (173 cm, 73 kg, 25 kg) and MuJoCo
    Menagerie model torso limits (**model, not hardware spec**).
    https://merarobotics.com/blog/humanoids/apptronik-apollo ;
    https://deepwiki.com/google-deepmind/mujoco_menagerie/2-humanoid-robots
24. Figure 02 (**secondary**) — 2.25 kWh torso battery; waist
    unpublished. https://www.thomasnet.com/insights/figure-02/ ;
    https://www.chipsilicon.com/humanoid/figure-02-humanoid-robot
25. Optimus (**secondary, mutually inconsistent**) — 2.3 kWh torso
    pack; torso actuator counts disputed.
    https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators/
26. Digit (**secondary**) — 1.75 m, 65 kg, 28 DOF commercial form.
    https://www.humanoid-review.live/robots.html
27. Mizuuchi et al. 2002, Kenta flexible spine — ten joints,
    forty tension-sensed muscles.
    http://mizuuchi.lab.tuat.ac.jp/~ikuo/jsk/pdf/iros2002.pdf
28. Mizuuchi et al. 2001, flexible spine robot — five joints ×
    3 DOF, silicone disks, eight tendons.
    http://mizuuchi.lab.tuat.ac.jp/~ikuo/jsk/pdf/iros2001.pdf
29. Kenshiro (IEEE Spectrum) — 158 cm, 50 kg, 160 muscles (76
    trunk), 64 DOF, 11 spine DOF.
    https://spectrum.ieee.org/kenshiro-robot-gets-new-muscles-and-bones
30. Kenshiro/Kengoro, Science Robotics 2017 (via Phys.org /
    TechXplore) — Kengoro 114 DOF, 174 with hands, muscle fidelity
    49.1%. http://phys.org/news/2017-12-robots-chin-ups-pushups-situps-sake.html ;
    https://techxplore.com/news/2017-12-team-japan-advanced-humanoid-robot.html
31. Musashi modular musculoskeletal humanoid; MusashiOLegs 3-DOF
    spine joint. https://arxiv.org/pdf/2410.23682 ;
    https://arxiv.org/html/2404.05293v1
32. Wittmeier et al. 2013, anthropomimetic torso (ECCEROBOT) —
    four torsos, four-vertebra compliant chain, extra abdominal
    actuator. https://pmc.ncbi.nlm.nih.gov/articles/PMC9586253/
33. Ly, Lapeyre & Oudeyer 2011, Acroban — 70 cm, 30 DOF,
    5-DOF vertebral column, lateral mass transfer.
    https://www.labri.fr/perso/ly/publications/Acroban-locomotion.pdf
34. Ali & Abdullah 2025, Flexinoid tensegrity spine, Scientific
    Reports — five vertebrae, 2 motors, −30/+65° flexion, ±30°
    lateral, ~15 kg payload, locomotion out of scope.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC12749162/
35. Twisted-string variable-stiffness continuum robot, spine-like
    configuration (2026) — stiffness 13.47→31.5 N/m, load
    4.2→13.9 N. https://www.mdpi.com/2076-0825/15/3/154
36. Cable-driven parallel cervical-spine robot (2026) — 30°
    bending at 0–80 N cable tension, stiffness 3900–4700 N/m
    (simulation). https://ms.copernicus.org/articles/17/917/2026/ms-17-917-2026.html
37. EPFL programmable lattice musculoskeletal robot (2025);
    Poppy printed humanoid (secondary).
    https://actu.epfl.ch/news/elephant-robot-demonstrates-bioinspired-3d-printin/
38. 1X NEO order/spec page — spine 2 DOF, ~30 kg, lattice soft
    body, pinch-proof joints, tendon drives.
    https://www.1x.tech/order
39. ISO/TS 15066 force limits by body region (**secondary
    reproduction; standard paywalled**) — sternum 140 N, abdomen
    110 N, L5 210 N quasi-static.
    https://physicalailab.io/en/iso-ts-15066-force-pressure-limits-iso-10218-2-2025/
40. Crossed-roller bearing moment-load worked example —
    P = X(F_r + 2M/d_p) + YF_a form, representative ratings
    (**secondary**).
    https://arcbotix.com/blog/posts/robot-arm-joint-bearing-selection-moment-load.html
41. Respiratory excursion / chest expansion (**secondary**) —
    ~6.1 cm circumference full exhale→inhale; tidal volume
    ~500 mL. https://www.therespiratorysystem.com/what-is-respiratory-excursion/
42. Bionic-spine cable-driven hyper-redundant manipulator (2026)
    — stiffness 0.709 N/mm, repeatability ≤1.6 mm.
    https://link.springer.com/article/10.1007/s42235-026-00929-3
