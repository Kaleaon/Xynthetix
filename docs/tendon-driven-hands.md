# Tendon-driven hands: prior art, degrees of freedom, and grasp force

**Date:** 2026-12-15 (Tue — 3D body plan rotation)
**Status:** research note, sourced. It answers the hands backlog item:
tendon-driven hand prior art (open-source hands first), degrees of
freedom (DOF) versus complexity, and grasp data. It sits beside
[joint-design-survey.md](joint-design-survey.md), which covered joint
pivots, and [scaling-laws-body-size.md](scaling-laws-body-size.md),
whose size range and mass laws are reused in §7 rather than re-derived.

**Scope:** five-finger and near-anthropomorphic robot hands, plus a small
number of grippers where they isolate a mechanism (a differential, an
adaptive finger) better than a full hand does. The question is not
"which hand is best" but what a synthetic-body programme should copy,
what it should avoid, and what forces its tendons, motors, and finger
links must actually carry. Licence status is treated as an engineering
constraint, not a footnote: this repository is MIT, so a design whose
CAD is non-commercial is prior art to learn from, not material to vendor.

**Counting convention, used throughout.** Three numbers are kept
separate because conflating them is the commonest error in hand
comparisons:

1. **Kinematic DOF / joints** — freedoms that can move, including
   coupled and passive ones.
2. **Actuated DOF** — independently driven channels (usually, but not
   always, one motor each).
3. **Motors** — physical actuators, which may sit in the fingers, the
   palm, behind the palm, or in the forearm.

## 1. The human baseline

### 1.1 How many DOF a human hand has depends on what is counted

There is no single anatomical constant. One review counts **27 bones,
18 joints, and 39 muscles** affording **over 20 DOF**, and notes that
individual-joint control is limited because many muscles act across
several joints; in the daily-life tasks studied, 4–5 dimensions
explained 80–90% of movement variability [1]. A widely used
musculoskeletal hand/wrist model uses **23 independent DOF**: flexion/
extension at each finger and thumb interphalangeal joint, flexion/
extension *and* abduction–adduction at the finger metacarpophalangeal
(MCP) joints, thumb MCP flexion/extension, thumb carpometacarpal (CMC)
flexion/extension and abduction–adduction, a coupled CMC flexion DOF
for the ring and little fingers, and wrist flexion/extension plus
radial/ulnar deviation, driven by **43 Hill-type muscle–tendon
actuators** [2]. Another paper describes a common 23-DOF convention as
5 thumb DOF + 4 DOF in each other finger + 2 additional DOF, then
simplifies its own prosthetic hand to 14 joints with 10 actively
actuated and 4 passively driven DOF [3]. A cable-driven robot-hand
paper counts **15 movable human-hand joints**, some with more than one
DOF, and builds 15 joints driven by 6 actuators [4].

The practical reading: **about 20–23 kinematic DOF in the fingers and
thumb, before the wrist**, with the exact count set by whether MCP
abduction–adduction, palm arching at the ring/little CMC joints, and
thumb rotation are modelled separately. Any robot-hand claim should
state its inclusion list the same way. It should also state actuated
DOF separately, because the human hand itself is not fully actuated in
the robot sense: 39–43 muscles for ~23 DOF sounds like over-actuation,
but shared tendons and multi-joint muscles couple the joints, which is
why posture variability collapses to a handful of dominant dimensions
in everyday tasks [1].

### 1.2 Size and mass

ANSUR II-derived anthropometry (US Army sample, 1,986 women and 4,082
men aged 17–58; right hand, wrist crease to middle fingertip) gives
median hand length **180 mm (women) / 193 mm (men)**, 5th–95th
percentile ranges of 165–199 mm and 177–210 mm, median breadth across
the knuckles **78 / 88 mm**, and median palm length **108 / 116 mm**
[5]. That is a military sample, not the general public, but it anchors
"human-scale" concretely: a **~19 cm hand, ~9 cm across the knuckles**
is a large-adult-male hand, and a 16.5 cm hand is a small-adult hand.
Robot hands that call themselves human-scale should be checked against
those numbers, because several below are 30% larger or child-sized.

Segment-parameter tables give one hand as **0.61% of body mass (male)
and 0.56% (female)** in de Leva's data, with Plagenhoef values of
0.65% and 0.50% in the same table [6]. Arithmetic on those fractions:
0.61% of a 70 kg body is **0.43 kg per hand**; 0.56% is 0.39 kg. So a
human hand is roughly a **0.4 kg** structure including skin, muscle,
and bone — and, crucially, most of its *motor* mass (the forearm
flexors) is not in the hand at all. A robot hand that weighs 0.6 kg
with all motors inside is not directly comparable to a 0.4 kg human
hand whose motors live in the forearm; the honest comparison is
hand-plus-its-share-of-forearm against hand-plus-forearm-muscle.

### 1.3 Human grip and pinch force

Normative force data vary strongly with sex, age, population, and
pinch type, so a single "human grip force" number is meaningless
without its protocol. In a Swiss dominant-hand study (n = 978), mean
grip at ages 20–24 was **53.9 kgf (men) / 33.4 kgf (women)** and mean
pinch **9.8 / 6.5 kgf**, peaking around ages 35–44 (grip up to
55.9 / 36.0 kgf, pinch up to 10.4 / 7.2 kgf) and falling to
22.4 / 16.9 kgf grip and 5.4 / 3.1 kgf pinch at age ≥85; that table
does not name the pinch subtype [7]. An Indian multicentre study
(n = 1,019, ages 18–60, Jamar dynamometer and pinch gauge per
American Society of Hand Therapists guidelines) found lower means:
grip **38.18 kgf (men) / 24.06 kgf (women)**, key pinch
**8.52 / 5.97 kgf**, tip pinch **4.86 / 3.59 kgf**, and tripod pinch
**5.41 / 4.16 kgf**, with strength correlated with age and height but
not BMI [8].

Converted (1 kgf = 9.80665 N), the young-adult ranges are roughly:

| Measure | Women | Men |
|---|---:|---:|
| Power grip (dynamometer) | ~235–353 N | ~374–548 N |
| Key pinch | ~59 N | ~84 N |
| Tripod pinch | ~41 N | ~53 N |
| Tip pinch | ~35 N | ~48 N |
| Pinch, subtype unspecified (Swiss, young adult) | ~64–71 N | ~96–102 N |

Three consequences follow. First, **tip pinch and power grip differ by
about an order of magnitude**; a hand specified only by "grip force"
hides which end of that range it meets. Second, a target copied from
young adult men (~550 N grip) is roughly 1.5× the young-adult female
mean and more than double the older-adult means — a design choice,
not a biological requirement. Third, dynamometer grip force is a sum
of contact forces around a handle, not a fingertip force; §7 shows
why tendon tension, fingertip force, and grip force must be converted
through moment arms before any of them sizes a motor.

## 2. What grasps require: taxonomies and the DOF budget

### 2.1 Feix GRASP and Cutkosky

The Feix GRASP taxonomy defines a grasp as every static hand posture
with which an object can be held securely with one hand, excluding
intrinsic (in-hand) movement, bimanual tasks, and gravity-dependent
grasps such as a hook under their definition; reviewing the
literature they found 147 grasp examples and 45 named types, of which
**33 valid grasp types** remain, arranged by power / intermediate /
precision, opposition type (palm, pad, or side), virtual-finger
assignment, and thumb CMC position (abducted vs adducted), and the 33
reduce to **17 more general grasp types** when types differing mainly
by object shape or size are merged [9]. Cutkosky's earlier taxonomy is
described by Tian et al. as **16 grasp types** split into power
(security/stability) and precision (dexterity/sensitivity) with
subcategories by target geometry [4]; Feix et al. note that **15**
Cutkosky types fit their stricter grasp definition and populate only
7 cells of the GRASP scheme, because Cutkosky distinguishes grasps
mainly by object properties [9]. Quote the count with its definition:
16 in Cutkosky as described, 15 under Feix's definition.

Neither taxonomy says a hand needs one actuator per grasp type. They
are **coverage checklists**: a hand that can demonstrate the 17
reduced Feix types (or all 33) has shown posture coverage across
power, precision, and intermediate grasps, palm/pad/side opposition,
and both thumb positions. That is a far stronger claim than a DOF
count, and §3–§5 note which hands report taxonomy coverage and which
report only joint counts.

### 2.2 Where the DOF actually go

Decomposing a five-finger hand by function shows why actuated-DOF
counts cluster where they do:

- **Finger flexion** is the non-negotiable core: MCP + proximal
  interphalangeal (PIP) + distal interphalangeal (DIP) flexion in
  four fingers, plus thumb flexion. Coupled into one tendon per
  finger, that is 5 actuated DOF; split MCP from PIP/DIP, it is 9–10;
  fully split, 13–15 before abduction.
- **Thumb opposition** — CMC rotation bringing the thumb pad to face
  the finger pads — is what separates a hand from a claw. It appears
  in most precision and many power grasps in the Feix scheme via the
  abducted/adducted thumb distinction [9], and every anthropomorphic
  design below spends at least one dedicated DOF on it, sometimes
  fixing the thumb in an opposed pose instead (the cheapest option,
  and the one that most limits grasp variety).
- **MCP abduction–adduction** (finger spread) matters for large-
  diameter and spherical grasps and for in-hand manipulation, less
  for cylindrical power grasp. Designs drop it (Aero, PHANTOM),
  couple all fingers to one spread motor (iCub), or pay four motors
  for it (LEAP, DASH, ORCA).
- **Palm arching** (ring/little CMC flexion) cups the palm around
  objects. It is the first DOF most robot hands omit and the hardest
  to retrofit, because it moves the finger bases themselves.

### 2.3 Underactuation, differentials, and coupling

An underactuated hand has **fewer actuators than DOF**; its
transmission lets joints that have not yet contacted an object keep
moving after a coupled link makes contact, so the hand passively
adapts to object shape. The SDM Hand drove **four fingers / eight
joints from one actuator** through a pulley differential that kept
tendon tension equal regardless of finger position or contact state,
and its distal/proximal torque-ratio optimisation found an optimum
around **1.0** under that study's force-versus-grasp-range trade-off
[10]. Borràs and Dollar's analysis generalises the mechanism:
underactuated fingers typically use **one actuator for two or more
joints**, coupled by a differential implemented in cables and pulleys
or linkages, usually with compliant elements, and with cable
actuation the joint-torque coupling is set by the ratio of joint or
pulley radii — the transmission ratio; they also warn that
underactuation generally yields a smaller manipulation workspace and
more near-singularity configurations than full actuation, though good
design can make the workspace large enough [11].

The trade is therefore explicit:

| Architecture | Actuated DOF (typical) | Buys | Costs |
|---|---:|---|---|
| 1 motor, differential to all fingers (Yale Model T, SDM) | 1 | Adaptive enveloping, equal contact force, minimal control | No independent finger control; precision pinch only by geometry |
| 1 motor per finger, joints coupled (InMoov, Aero, PHANTOM) | 5–7 | Independent fingers, adaptive curl within each finger | No independent MCP vs PIP control; fingertip trajectory is a fixed synergy |
| MCP separate, PIP+DIP coupled (DASH, ORCA, BiDexHand-style) | 12–17 | Finger posture control plus adaptive distal curl | More motors, more routing, more calibration |
| Fully actuated, motor per joint (LEAP, Allegro, Tesollo) | 16–20 | Independent joint control, in-hand manipulation, learning-friendly | Motor mass in hand, cost, wiring, heat; tendons often abandoned for direct drive |
| Tendon per joint from forearm (Shadow, iCub) | 9–20 | Light fingers, human-like layout, force sensing in tendon | Routing friction, stretch, maintenance; forearm volume consumed |

No opened source establishes a universal minimum actuated-DOF number
for "human-like" grasping, and the prior art below shows working
hands from 1 to 20 actuated DOF with genuinely different
capabilities. The defensible claim format is "N kinematic DOF, M
actuated, K coupled/passive, these taxonomy grasps demonstrated, this
force under this test" — anything shorter is marketing.

## 3. Open-source and open-design hands

Licence is stated per design as read from the upstream page or
repository. The recurring finding is uncomfortable and important:
**most "open-source" hand hardware is not MIT-licensed**, and several
projects publish files with no licence at all. For an MIT repository
those designs are reference prior art for clean-room implementation,
not sources of CAD, STLs, or code to vendor.

### 3.1 Yale OpenHand (Model T family)

The Yale OpenHand Project is a family of underactuated, tendon-driven,
3D-printed hands. **Model T** drives **four underactuated fingers from
1 actuated DOF** through a floating-pulley-tree differential that
equalises force at the finger contacts; a review counts **8 total
DOF** (two compliant joints per finger) for the four-finger prototype,
and Yale offers flexure–flexure, pivot–flexure, and pivot–pivot finger
variants [12][13]. Sibling models trade fingers for independence:
Model T42 has 2 fingers and 2 actuators, Model O 3 fingers and 4
actuators, Model Q 4 fingers and 4 actuators, and Model M2 an
agonist/antagonist tendon finger with a modular thumb [13]. The
single Model T actuator (Dynamixel XM430 or MX-64) sits **in the hand
base**, proximal rather than in a forearm or in the fingers, and the
fingers use cast-urethane flexure joints and pads [12]. Yale's spec
table lists **490 g** mass, a 95 mm high × 100 mm diameter base, and
**10–13 N holding force** with the test method not stated on that
page; no fingertip or pinch force is published there [12]. There is no
dedicated tactile sensing in Model T — Yale's position is that
adaptive fingers reduce the need for sensors and feedback control —
while the separate Model F3 variant estimates contact force from
wrist-camera observation of deformation [12]. CAD (STL and SolidWorks)
and build guides are published, and a 2013 Yale tutorial put complete
fabrication at **$300–$700** depending on how printed parts were made;
current cost is unverified [14].

**Licence:** the Model T page footer licenses the hardware design
under **Creative Commons Attribution-NonCommercial 3.0 Unported**
(CC BY-NC 3.0) [12]; the `grablab/openhand-hardware` repository has no
root LICENSE file and no licence line in its README, so the website
statement is the operative one found [13]; the separate
`grablab/openhand_node` control code is **MIT** [15]. Hardware:
reference only. Control code: reusable.

### 3.2 LEAP Hand v1 — the direct-drive counterpoint

LEAP Hand (Shaw, Agarwal, and Pathak, RSS 2023) is included although
it is **not tendon-driven**, because it is the benchmark the tendon
designs are measured against. It has **16 actuated DOF = 16 total
DOF**: four digits (three fingers and a thumb) with four joints each
(MCP abduction/adduction and flexion, PIP, DIP), fully actuated and
direct-driven, with an MCP arrangement that retains
abduction/adduction in both flexed and extended poses [16]. Sixteen
Dynamixel motors sit **inside the hand and fingers**, one per joint,
with no forearm motor bank [16][17]. Mass is **595 g** for the
four-finger hand at roughly **30% larger than a human hand**; exact
millimetre dimensions were not stated in the primary sources read
[16]. In the paper's hooked-gauge test a flexed finger resisted
**19.5 N pull-out force** before slipping or deviating more than 15°,
and the hand held **2 kg on one fingertip for one hour** [16].
Pull-out force is a grasp-strength proxy, not a pinch force. There is
no tactile sensing in v1; motor position, velocity, and current are
readable through the API [16][17]. Cost was about **$2,000 USD** with
**~4 hours** assembly from off-the-shelf and 3D-printed parts (printed
parts ~2 days on a $200 Ender 3), with URDF, assembly instructions,
ROS/Python/C++ APIs, and an Isaac Gym simulation released [16]. Later
LEAP v2 designs are different machines and are not covered here.

**Licence — conflicting, as read:** the `leap-hand/LEAP_Hand_API`
readme states "Code: MIT License; CAD: CC BY-NC-SA", while the same
repository's root LICENSE file is **CC BY-NC 4.0** with no MIT text
and no ShareAlike clause [17][18]. Do not copy code or CAD on an MIT
assumption until upstream resolves the conflict; the CAD is
non-commercial under either statement.

**Lesson:** putting the motors in the fingers removes tendon friction,
stretch, and routing entirely, at the price of finger mass, heat in
the hand, and a hand 30% oversize to fit the motors. For a body whose
forearms are already full of artificial muscle, that trade deserves a
serious hearing — but it caps fingertip force at what a finger-sized
geared motor can hold, and 19.5 N pull-out against a human hand's
26.5 N in the same test [16] shows the gap.

### 3.3 DASH Hand — soft fingers, proximal motors

The CMU Dexterous Anthropomorphic Soft Hand (Mannam et al., 2023)
claims **16 kinematic DOF** — four identical digits (thumb, index,
middle, ring) with MCP side-to-side, MCP flexion, PIP, and DIP
freedoms — driven by **12 actuated channels** (three motors per
finger), with PIP and DIP coupled to one tendon and motor, so it is
underactuated relative to its joint count [19]. The soft fingers
(NinjaFlex Edge 83A) are tendon-driven with four tendons per finger:
two MCP side tendons driven by one motor through a bidirectional
pulley, one MCP-flexion tendon, and one full-length tendon curling
PIP and DIP together [19]. The 12 motors (Dynamixel XC330-M288-T per
the follow-on paper) sit **proximally in a housing below the palm**,
not in the fingers and not in a forearm [19][20]. Mass is **not
published** in the papers read and should not be quoted. The final v5
iteration has an 84 × 84 mm palm and 100 mm fingers, described as
similar in size to a human hand, and its finger strength — pulling a
fully curled finger with a force gauge until it uncurls — was
**27.4 N** (27.4–51.8 N across v1–v5, v4 strongest); that is neither
fingertip nor pinch force [19]. There is **no onboard sensing**; the
paper states DASH and its Allegro baseline both lack sensing
capabilities, and kinematics were calibrated offline with AR tags and
cameras [19]. Build cost was about **$1,500 including a $500 printer**
and $1,000 of motors, with CAD and a 900-demonstration teleoperation
dataset announced as open-sourced [19].

**Licence: unverified.** No licence is stated in the paper, and none
was found on the project site as read — only an "open-source our CAD
models" statement with no licence name [19][21]. Treat as
all-rights-reserved until verified.

### 3.4 InMoov hand — the forearm-servo hobbyist baseline

InMoov is the long-lived open-design humanoid whose hand is the
reference most hobbyist builds copy. The original hand has **17 total
DOF with 5 degrees of actuation**: three joints per finger
(DIP/PIP/MCP), an extra CMC-type palmar joint at the ring and little
fingers, and three thumb joints, with one tendon per digit — one
actuated DOF per finger [22]. The current i2 build uses five finger
tendons plus a wrist-rotation servo (six JX-6225MG servos in the bill
of materials); its exact total-DOF count is not stated on the official
page [23]. Servos sit **in the forearm** and pull **braided
fishing-line tendons** (i2: 0.8 mm, 200 lb line) through PTFE tubes to
each fingertip; flexion is tendon-driven and extension is by springs
or elastic [22][23]. A studied original build weighed **201.5 g** at
194 × 95 mm, though whether forearm servos are included in that mass
is unclear from the table, and print time was 22 hours with ~$6 of
printing materials excluding servos and electronics [22]. In the LEAP
paper's hooked-gauge protocol an InMoov hand resisted **5.8 N
pull-out**, against LEAP's 19.5 N under the same test [16]; no
manufacturer pinch or grasp rating was found. The original studied
build had **no sensors** [22]; i2 adds five AH3503 Hall sensors in
the fingertips with magnets in moulded silicone pads [23].

**Licence:** **CC BY-NC 3.0** per the peer-reviewed comparison and the
creator's account; the official i2 page as read contains no licence
line and there is no upstream repository LICENSE to read [22][23].
Non-commercial either way.

### 3.5 ORCA Hand — forearm tendons done properly (2025)

ORCA (Christoph et al., 2025) is the strongest recent argument for
the forearm-tendon architecture. It has **17 actuated DOF**: fingers
2–5 with MCP flexion, MCP abduction, and PIP flexion each (12), a
thumb with IP/MCP/abduction/CMC (4), and one wrist DOF; DIP joints
are intentionally fixed rather than actuated [24]. Motors sit in a
**tower/forearm section**; each non-wrist joint has antagonistic
flexor/extensor tendons of 0.4 mm braided nylon fishing line routed
around metal pins and rods and through or near joint centres of
rotation, with Teflon tubes where routing is nonlinear and ratchet
spools for re-tensioning; the wrist uses a GT2 timing belt, not a
tendon [24]. Total mass is stated as approximately **1.2 kg**, though
whether that includes the full motor tower is ambiguous in the text
read, and size is described as similar to an average human hand
without numeric dimensions [24]. With constant 600 mA motor current
in position control, a grip-strength tester measured holding up to
**10.5 kg / 103 N using four fingers** and **2 kg / 19.6 N using the
index finger alone** — grasp/hold measurements, not isolated
fingertip-force specifications [24]. Sensing is force-sensing
resistors under silicone skin on all five fingertips, interpreted as
binary tactile feedback, plus auto-calibration of the motor-to-joint
mapping without external joint sensors [24]. Material cost is **below
2,000 CHF** with assembly by one person in **under 8 hours** [24].

**Licence: verify before reuse.** The project page describes
"permissive MIT and Creative Commons licenses for non-commercial use",
wording that is internally ambiguous; exact LICENSE files for hardware
versus software must be checked before copying anything into an MIT
repository [25].

**Lesson:** antagonistic tendon pairs (no spring return), routing
through joint centres, and built-in re-tensioning are what separate a
research-grade tendon hand from a fishing-line gesture hand. The
103 N four-finger hold also shows forearm motors are not force-limited
the way in-finger motors are.

## 4. Closed and commercial reference hands

These set the performance ceiling and the price of admission. None of
their geometry or firmware is reusable; they are cited for numbers.

### 4.1 Shadow Dexterous Hand — the closed ceiling

Shadow's manufacturer specification states **24 movements** driven by
**20 Smart Motor units**: the thumb has 5 DOF / 5 joints, each finger
3 DOF / 4 joints with distal joints coupled to middle joints, and the
little finger an extra palm joint for opposition; wrist ranges are
listed without a single reconciled actuated-versus-total table [26].
Electric Smart Motor modules are packed into the **hand base and
forearm**, each driving a Maxon motor/gearbox and a tendon pair, with
force or position PID configurable per unit, the torque loop closing
in the motor unit at 5 kHz and other loops at 1 kHz via the host
[26]. Mass is **4.3 kg for hand plus forearm**, shaped similar to a
typical male hand; numeric overall dimensions were in a drawing and
are omitted here [26]. The hand holds **up to 4 kg in power grasp**;
fingertip/pinch force in newtons is not published in the opened
specification [26]. Sensing is the most complete in this note:
Hall-effect joint position at typical 0.2° resolution, tendon-pair
force sensors at about 30 mN resolution (zeroed, not calibrated), two
tactile fingertips (thumb and index) with 17 three-DOF taxels each,
and temperature/current/voltage monitoring [26]. Host software is
supplied under GNU GPL or BSD as appropriate, while microcontroller
source and electronics schematics are available only on request under
NDA; the manufacturer source omits price [26]. Secondary papers claim
a >100,000-class cost, which is not a manufacturer price and is
marked unverified here.

### 4.2 iCub hand — child-scale, coupled, copyleft

The iCub hand was designed with mechanical capacity for **21 DOF
driven by 9 motors**, so it is substantially underactuated and
coupled: index and middle fingers independent, ring and little
linked, distal and middle phalanges coupled, and finger
abduction/adduction linked and driven by one motor; the wider robot
allocation is 9 DOF per hand [27][28]. It is tendon-driven with **2 of
the 9 hand motors inside the palm and 7 in the forearm**, finger
tendons routed through a hollow wrist via idler pulleys, flexion
tendon-driven and extension by **spring return**, and finger spread
by a single tendon [27]. The palm is **50 mm long, 34 mm wide at the
wrist, 60 mm wide at the fingers, and 25 mm deep** — a 2.5-year-old
child's hand scale; hand mass and fingertip/pinch/grasp force are
omitted in the opened design papers [27]. Sensing uses miniature
Hall-effect joint-position sensors and a single-axis load cell in each
fingertip that terminates the tendon and monitors tendon tension for
grasp-force control [27]. The whole iCub comprised roughly 5,000
mechanical and electrical parts; hand-only build cost is omitted
[28].

**Licence:** open platform but **not MIT** — the 2010 paper's footnote
states software under GNU GPL and hardware under the GNU Free
Documentation Licence, while its main text more loosely says
hardware/software under GPL; that inconsistency must be resolved
before any reuse [28].

### 4.3 Ability Hand, Allegro, Tesollo — commercial actuated hands

The PSYONIC Ability Hand (Robotics Edition figures from a distributor
page, not the manufacturer) has **6 actuated DOF** — four finger
flexions plus thumb flexion and thumb rotation — driven by 6
brushless DC motors; tendon versus linkage routing and exact motor
placement are not stated on that page and it should not be described
as tendon-driven from that source [29]. The large version is
186 × 85 mm and **470 g** (small: 180 × 85 mm, 440 g), with stated
forces of **78 N power grasp, 17 N key grasp, and 8 N pinch**, fingers
closing in 0.2 s, and sensing from 30 force-sensing resistors (6 per
digit) with control up to 1 kHz [29]. It is a closed commercial hand;
an open API is not an open-hardware licence, and price is omitted on
the opened page [29]. The 78/17/8 N spread is a useful reality check
against §1.3: a good commercial prosthetic-class hand reaches roughly
human key-pinch force, a fraction of human tip pinch is *not* what
the 8 N pinch figure shows — it is well below the 35–48 N human tip
pinch means — and its power grasp is far below dynamometer grip
numbers, as expected for a 470 g hand.

The Wonik Allegro Hand V4 (distributor reproduction of manufacturer
specs) has **16 active DOF**, three fingers and a thumb with four
actuated joints per digit, each joint driven by a DC motor with 1:369
gear ratio and independent torque control, with no tendon routing
described [30]. Mass is **1.08 kg total** (finger 0.17 kg, thumb
0.19 kg), maximum joint torque **0.70 N·m**, stated payload **5 kg**,
joint potentiometers at nominal 0.002° resolution, and no tactile
sensing listed for V4; fingertip/pinch force is omitted and price is
by quotation [30].

Tesollo's DG-5F line (manufacturer comparison) spans the current
commercial range: the DG-5F-M has **20 independently controlled
joints** (5 fingers × 4) with BLDC motors, **1,763 g** mass at
285.6 mm overall length including wrist, **97 N maximum fingertip
force per finger**, pinch payload 2.5 kg rated / 5 kg maximum, and
enveloping payload 10 kg rated / 20 kg maximum; the lighter DG-5F-S
offers 20 DOF at 880 g with 19.4 N fingertip force or 15 DOF at 780 g
with 14.5 N [31]. Tendon routing and motor placement are not stated
in the opened comparison, sensing is omitted there, and absolute
price is omitted (the S is described as approximately half the price
of the M) [31]. The M's 97 N fingertip force at 1.76 kg shows what
fingertip force costs in mass when bought commercially; the S shows
the same product line trading half the force for half the mass.

Robotiq's 2F-85 gripper is the force contrast: **1 actuator**, two
two-joint fingers, 925 g, **20–235 N** programmable grasp force, 5 kg
maximum payload [32]. Fingers buy posture variety, not raw force.

## 5. Recent tendon-driven and underactuated hands, 2024–2026

Four recent designs are verifiable from papers or project pages.
Licence status is flagged for each; "open-sourced" in a paper does not
establish MIT terms.

**Tactile SoftHand-A (2024, v2 2025).** Five fingers, highly
underactuated, **2 actuators** — one agonist/closing, one
antagonist/opening — with dual antagonistic tendons and
differential/soft-synergy coupling, where coordinated
agonist/antagonist tension can actively control DIP or PIP behaviour
depending on tendon termination [33]. Total joint-DOF count was not
stated in the sections read and aggregator figures should not be
imported without the paper's table. Overall length is 200 mm with a
90 mm palm; mass and build cost are omitted; opening-to-closing takes
about 0.5 s and maximum normal wrench force is **20 N** (9 N in other
directions), which is not a pinch specification [33]. Vision-based
tactile fingertips, fully 3D-printed, extract contact location and
slip for closed-loop grasp adjustment [33]. The paper says designs
are open-sourced and the repository contains CAD STEP files and
manufacturing instructions, but **no LICENSE file appeared in the
repository root listing read**, so the licence is unverified [34].

**Underactuated hand with tendon-based proprioception (Lee, Park, and
Cho, 2025).** **10 joint DOF, 6 actuators**: four fingers with MCP+PIP
joints and a thumb with IP flexion plus CMC opposition rotation [35].
Miniature cable-driven series-elastic actuators are integrated
**within the hand**; finger flexion is tendon-driven through oilless
bushings with extension by two torsional springs per joint, and the
thumb CMC uses a worm-gear DC motor with its tendon routed via an
idler pulley through the CMC axis to decouple flexion from rotation
[35]. The hand is **513 g** and 213.5 mm long; each series-elastic
module is 37.1 g, with **49 N maximum cable tension** and 28.9 mm/s
no-load cable speed — tendon tension, not fingertip force, which is
omitted [35]. Tendon excursion from the motor encoder plus tendon
tension from spring displacement estimate contact timing, joint
angles, relative object stiffness, and disturbances without tactile
sensors or joint encoders [35]. No open-source release is claimed in
the opened paper [35].

**PHANTOM Hand (Yan et al., 2026).** **6 actuators, 15 joint DOF**:
four long fingers with MCP/PIP/DIP each, thumb IP/MP plus CMC
abduction/adduction [36]. Each long finger is servo-driven via
**figure-eight tendon routing** across MCP/PIP/DIP, thumb IP/MP is
tendon-driven, thumb CMC is directly actuated with the servo axis
collocated with the CMC axis, and passive cable-spring return extends
the fingers [36]. It is 1:1 human-scale; mass, numeric dimensions,
and build cost are omitted in the opened text [36]. Mean fingertip
forces over five trials were thumb 3.35 N, index 2.87 N, middle
2.51 N, ring 2.73 N, and pinky 2.33 N, with pinch/power-grasp force
omitted, and the compensation method deliberately uses **zero
additional sensing** [36]. The paper says hardware designs and control
scripts are fully open-sourced, but **no licence name was stated** in
the opened text [36]. Its ~3 N fingertip forces, against Aero's ~12 N
below at similar actuator count, show how much transmission design —
not actuator count — sets fingertip force.

**Aero Hand Open (Wang et al., 2026).** **16 revolute joints, 7
motors**: four fingers with MCP/PIP/DIP on one cable each, and a thumb
with CMC abduction, CMC flexion, MCP, and IP on three channels [37].
Seven Feetech servomotors sit in a printed frame **behind the palm**;
fifteen joints are cable-driven, thumb abduction uses a short
linkage, a single finger cable drives MCP/PIP/DIP with PIP–DIP
additionally coupling-cabled, extension is by graded music-wire
return springs, and cables are braided Kevlar/Vectran on 9.0 mm
spools [37]. Mass is **374 g** at 198 × 95 × 53.5 mm, bill of
materials **US$314** (servos US$208.81 of it), structure 3D-printed in
PLA in about 13 hours on one machine [37]. Measured fingertip force
is approximately **12 N per fingertip/thumb tip** (the project page
states 10 N; the paper's 12 N is used here with the discrepancy
flagged), full open–close cycle about 1.2 Hz, pinch/power-grasp force
omitted, and sensing is only the seven motor encoders [37][38].
Design files, firmware, control stack, simulation model, and an RL
package are released; **the licence name was not stated** in the
opened paper or project page [37][38].

BiDexHand (16 actuated DOF + 5 coupled joints, 21 total) reports
**33/33 Feix grasps**, 9/11 Kapandji, **2.14 N fingertip force**, and
lifting 10 lb [39] — posture coverage and small force in one line.

### Summary table

| Hand | Kinematic DOF | Actuated | Motors sit | Mass | Force (test) | Licence as read |
|---|---:|---:|---|---:|---|---|
| Yale Model T | 8 | 1 | hand base | 490 g | 10–13 N holding | CC BY-NC 3.0 hardware; MIT code |
| LEAP v1 | 16 | 16 | in fingers | 595 g | 19.5 N pull-out | conflicting CC BY-NC / claimed MIT code |
| DASH | 16 | 12 | below palm | not published | 27.4 N uncurl (v5) | unverified |
| InMoov | 17 | 5 | forearm | 201.5 g (ambiguous) | 5.8 N pull-out | CC BY-NC 3.0 |
| ORCA | 17 (+wrist) | 17 | forearm tower | ~1.2 kg (ambiguous) | 103 N 4-finger hold | verify LICENSE files |
| Shadow | 24 movements | 20 units | base/forearm | 4.3 kg w/ forearm | 4 kg power grasp | closed; NDA |
| iCub | 21 | 9 | palm + forearm | not published | not published | GPL / GFDL, inconsistent |
| Ability | not stated | 6 | not stated | 470 g | 78/17/8 N power/key/pinch | closed |
| Allegro V4 | 16 | 16 | not stated | 1.08 kg | 5 kg payload; 0.70 N·m joints | closed |
| Tesollo DG-5F-M | 20 | 20 | not stated | 1,763 g | 97 N fingertip | closed |
| SoftHand-A | not stated | 2 | not stated | not published | 20 N wrench | no LICENSE found |
| Lee et al. 2025 | 10 | 6 | in hand | 513 g | 49 N cable tension | none claimed |
| PHANTOM | 15 | 6 | not stated | not published | ~2.3–3.4 N fingertip | unnamed |
| Aero Open | 16 | 7 | behind palm | 374 g | ~12 N fingertip | unnamed |
| BiDexHand | 21 joints | 16 | — | — | 2.14 N fingertip; 33/33 grasps | open-source (verify) |

Force figures in this table use different tests and must not be
ranked against each other without the test definitions in the text.
## 6. Tendon transmission failure modes

A tendon hand fails in its transmission long before it fails in its
links. The four mechanisms below — friction, stretch and creep, wear,
and backlash/slack — each have a design variable that controls them,
and each must be specified for the **terminated, routed assembly**, not
for the bare fibre.

### 6.1 Friction and the capstan effect

Bowden-cable routing adds large nonlinear friction. The standard
capstan estimate is **F = e^(μθ)**, where μ is the sheath–tendon
friction coefficient and θ the total deflection (wrap) angle; for
θ = 90° and an assumed μ = 0.2, actuator force must be at least
**36.9% higher** than with actuators directly on the palm, and one
exoskeleton-glove study estimated its own routing transmission
efficiency at roughly **60–70%** [40]. Arithmetic from the same
formula: at μ = 0.2, θ = 180° gives e^0.628 ≈ **1.87×** force
multiplication, and θ = 270° gives ≈ **2.57×**. Total wrap angle is
therefore a first-order design variable, and it is directional:
pulling and releasing traverse the friction differently, so tension
and position exhibit hysteresis and a proximal motor encoder cannot by
itself prove distal tension or fingertip force. Vendor engineering
guidance for tendon-driven hands lists the same family — friction,
stick-slip, and hysteresis in guides, sheaths, and pulley grooves;
abrasion at exit edges and guide mouths; undersized pulleys;
termination slip and fatigue at stiff-fitting transitions; and
pretension loss that masquerades as tendon stretch [41]. That source
is lower authority than the papers, but its failure list matches the
mechanisms the papers measure.

### 6.2 Stretch, creep, and cyclic elongation

Fibre datasheets flatter finished tendons. DSM's Dyneema fact sheet
(dated 2008; treat as dated) gives density 970–980 kg/m³, axial
tensile strength 3.6 GPa, axial tensile modulus 116 GPa, elongation
at break 3–4%, melting range 144–152 °C with a 70 °C advised
long-duration limit, creep at 30 °C and 300 MPa of 0.02%/day (SK75)
and 0.006%/day (SK78), and yarn-on-yarn friction coefficient
0.05–0.07 [42]. Honeywell's Spectra 1200-denier S-900 yarn page gives
79 lb breaking strength for that yarn size, density 0.97 g/cc,
elongation 3.9%, modulus 73 GPa, and tensile strength 2.57 GPa [43].
These are fibre/yarn properties; braid construction, coating,
splices or crimps, pulley diameter ratio, and load fraction decide
system behaviour.

The system-level warning comes from cyclic testing of a Ø4 mm
12-plait Dyneema DM20 rope tendon, 239 mm initial length, catalogue
breaking strength 1,230 kg and catalogue stretch <1.0%, cycled
70–2,000 N for 500 cycles after bedding-in: maximum elongation in the
bedding-in tensile test was 6.887 mm, holding 2 kN for 10 minutes
added 1.095 mm, total elongation after 500 cycles was **22.41 mm and
had not saturated**, and plastic elongation after more than 24 hours'
rest was approximately 20 mm versus a virgin tendon; the authors
conclude length adjustment/compensation is needed for accurate
tendon-driven robots, or frequent tendon replacement [44].
22.41 mm / 239 mm ≈ 9.4% in that test — far above the catalogue
"<1% stretch" — but that was one construction with spliced eye loops
at high cyclic load, and the 9.4% must not be generalised to all
UHMWPE tendons, diameters, loads, or terminations. What generalises
is the direction: **constructional stretch and creep, not elastic
stretch, dominate tendon length change**, and a design without
re-tensioning (ORCA's ratchet spools [24]) or length compensation will
drift out of calibration.

Stainless steel cable trades differently. A Grade 316 wire-rope
catalogue gives typical breaking loads (for example 1.5 mm cable:
1.76 kN in 1×19 construction, 1.23 kN in 7×19, 2.01 kN in 7×7;
2.0 mm: 3.14 / 2.26 / 2.37 kN respectively), distinguishes initial
permanent "bedding-down" stretch from elastic stretch
(elastic stretch = W·L/(E·A)), gives typical strand modulus E of
47.5 kN/mm² (7×19), 57.3 kN/mm² (7×7), and 107.5 kN/mm² (1×19), and
recommends pre-tensioning where stretch is critical; 1×19 is
strongest, lowest-stretch, and least flexible, 7×19 most flexible
[45]. Catalogue breaking load is not a safe working load, a
termination strength, or a small-pulley bend-fatigue life. No opened
source supports a universal steel-versus-UHMWPE life, creep, or
backlash ranking for robot hands; that comparison has to be measured
on the programme's own routing (§8).

### 6.3 Routing wear and pulley size

Repetitive-bending durability and strength reduction depend on the
**pulley diameter / rope diameter ratio (D/d)**, and terminal
fixation method matters for synthetic fibre ropes [44]. The Dyneema
fact sheet rates abrasion resistance, flexural fatigue, and bending
fatigue qualitatively as "Excellent" and argues internal rope abrasion
is usually negligible [42] — a fibre/rope claim, not a guarantee for
a routed hand tendon with small pulleys, sharp guide edges,
contamination, or crimped terminations. In a hand, the wear sites are
predictable: pulley grooves, tube exits, joint-centre guide pins, and
the termination transition where a stiff fitting meets a flexible
tendon [41]. Each needs a radius, a material pairing, and an
inspection/replacement interval; "the fibre is abrasion-resistant"
answers none of those.

### 6.4 Backlash and slack

No opened source gives a defensible quantitative backlash figure for
tendon-driven hands, and none is invented here. The related phenomena
are documented — slack, pretension loss, friction/hysteresis, and
termination settling [40][41][44] — but backlash proper comes from
gear teeth, spool winding, pulley clearance, joint play, and tendon
slack acting together, and must be measured on the assembled mechanism
and reported separately from stretch. Antagonistic tendon pairs
(ORCA [24], SoftHand-A [33], Shadow's tendon pairs [26]) are the
structural answer to slack: the extensor tendon keeps the system
taut in both directions, at the cost of double routing and double
friction. Spring return (iCub [27], InMoov [22], Aero [37], PHANTOM
[36]) is cheaper and weaker: extension force is whatever the spring
provides, opening speed and opening force against an object are
limited, and a spring strong enough to open reliably is a constant
tax on flexion force.

## 7. Worked sizing: a 19 cm hand, and what changes with body scale

All numbers in this section are arithmetic on stated assumptions, so
they can be recomputed and challenged. Assumptions are labelled;
nothing here is a measurement.

### 7.1 Tendon force for a stated fingertip force

**Geometry assumptions.** Human-scale hand, 190 mm overall (§1.2).
One long finger: MCP-to-fingertip length 90 mm when straight,
PIP-to-fingertip 55 mm, DIP-to-fingertip 25 mm. Tendon moment arm at
each joint r = 8 mm, matching the Yale OpenHand finger parameter
Rp = Rd = 8 mm, defined there as approximately the distance from joint
centre of rotation to tendon centreline [46]. A smaller-hand variant
uses r = 5 mm.

**Static relation.** For a tendon under tension T crossing a joint
with moment arm r, joint torque is τ = T·r. For a fingertip force F
applied perpendicular to a straight finger at distance L from a
joint, that joint must resist τ = F·L, so the tendon tension that
joint demands is T = F·L / r. With one tendon driving all three
joints (the one-motor-per-finger architecture), the MCP joint, with
the longest lever, governs:

| Fingertip force F | T at DIP (L=25 mm) | T at PIP (L=55 mm) | T at MCP (L=90 mm) | T at MCP if r=5 mm |
|---:|---:|---:|---:|---:|
| 5 N | 16 N | 34 N | 56 N | 90 N |
| 10 N | 31 N | 69 N | **113 N** | 180 N |
| 20 N | 63 N | 138 N | **225 N** | 360 N |
| 35 N (human female tip-pinch mean) | 109 N | 241 N | 394 N | 630 N |
| 48 N (human male tip-pinch mean) | 150 N | 330 N | 540 N | 864 N |

Worked line, F = 10 N, MCP: T = 10 N × 90 mm / 8 mm = 112.5 N ≈ 113 N.

Read against the prior art, this table explains the field. Aero's
~12 N fingertip force [37] implies roughly 135 N tendon tension at
r = 8 mm in a straight-finger posture — consistent with small
servomotors on 9.0 mm spools, since spool torque = T × spool radius; if Aero's 9.0 mm spool figure
is a diameter (radius 4.5 mm), that is 135 N × 0.0045 m ≈ **0.61 N·m**
at the spool (the paper excerpt read does not state diameter vs radius). PHANTOM's ~3 N
fingertip force [36] implies only ~34 N tension under the same
geometry, so its limit is transmission or servo choice, not physics.
Human tip pinch (35–48 N [8]) demands 400–540 N tendon tension at
r = 8 mm in the worst-case straight posture — which is why no
374–595 g robot hand in §3–§5 reaches it, and why the commercial hand
that exceeds it at the fingertip (Tesollo DG-5F-M, 97 N [31]) weighs
1.76 kg.

**Caveats that move the number.** (i) Real grasps are not straight-
finger tip loads: once the finger curls around an object, contact
moves to the proximal and middle phalanges, the effective L shrinks,
and the same tendon tension produces much larger contact force —
which is how ORCA holds 103 N with four fingers [24] without 103 N
fingertip forces. (ii) Friction multiplies the motor-side tension by
e^(μθ) (§6.1): at μ = 0.2 and 180° total wrap, the 113 N distal
tension for 10 N fingertip force needs ~211 N at the motor.
(iii) Spring return subtracts directly: a return spring exerting the
equivalent of 20 N tendon tension leaves T − 20 N for grasp.
(iv) Moment arm is posture-dependent in real routings; r = 8 mm
constant is a sizing approximation, and Yale's own parameter file
treats transmission radius as a design variable [46].

**Tendon sizing check.** Take the 20 N fingertip-force row with
friction: motor-side tension ≈ 225 N × 1.87 ≈ 421 N worst case.
Against catalogue breaking loads [45], 1.5 mm 7×19 stainless breaks
at 1.23 kN — a factor of ~2.9 on breaking load before termination
derating, which is thin for a cyclic, bent, terminated tendon; 2.0 mm
7×19 (2.26 kN) gives ~5.4×. Elastic stretch of that 2.0 mm 7×19
cable (E = 47.5 kN/mm², A = π·1² ≈ 3.14 mm²) over a 400 mm forearm
route at 225 N: Δ = W·L/(E·A) = 225 × 400 / (47,500 × 3.14)
≈ **0.60 mm** — small, and a reminder that bedding-down and
termination settling, not elasticity, will dominate length drift
[44][45]. For UHMWPE, an idealised elastic estimate at fibre modulus
116 GPa [42] and 1 mm² effective area gives Δ = 225 × 400 /
(116,000 × 1) ≈ 0.78 mm, but finished-rope effective modulus is
lower and creep/constructional stretch dominate, so that number is a
floor, not a prediction.

**Motor check.** Spool torque for 421 N on a 9.0 mm diameter spool
(radius 4.5 mm): 421 × 0.0045 ≈ **1.9 N·m** continuous at the spool,
before gear efficiency. That is a substantial geared servo per
finger, and it is the quantitative reason one-motor-per-finger hands
cluster at 10–15 N fingertip force: the next step up in fingertip
force is a step up in motor, spool, tendon, pulley, and link size
simultaneously.

### 7.2 What changes at larger body scale

[scaling-laws-body-size.md](scaling-laws-body-size.md) sets the
programme range at 1.4 m to 2.7 m bodies, with reference sizes
1.4 m / 40 kg, 1.8 m / 100 kg, and 2.7 m at 150 kg under the empirical
mass law (m ∝ L²) or 287 kg under isometric scaling (m ∝ L³). Hands
scale with the body if proportions are kept: relative to a 190 mm hand
on a 1.8 m body, a 1.4 m body carries a ~148 mm hand (scale factor
s = 0.778) and a 2.7 m body a ~285 mm hand (s = 1.5).

How required tendon force scales depends on what the hand must hold:

- **Same objects** (human-world tools, handles, packaging): fingertip
  force requirement is constant, lever L grows with s, moment arm r
  grows with s, so T = F·L/r is **unchanged**. A bigger hand holding
  human objects needs no stronger tendons — but its fingers are
  longer, heavier, and worse at precision pinch on small objects,
  because fingertip size and minimum grasp aperture grow with s.
- **Payloads scaling with body mass, empirical law** (m ∝ L²): grip
  force requirement ∝ s², so T ∝ s² (the L/r ratio is scale-free).
  At s = 1.5, tendon force is 2.25× the 1.8 m value: the 113 N for
  10 N fingertip force becomes an equivalent 254 N for 22.5 N
  fingertip force. Tendon cross-section scaled isometrically also
  grows s², so tendon stress is constant. This is the benign case,
  and it is the one the empirical robot mass law supports.
- **Payloads scaling isometrically** (m ∝ L³): grip force ∝ s³,
  tendon force ∝ s³ = 3.375× at s = 1.5, while isometric tendon area
  grows only s² = 2.25×, so tendon stress grows ∝ s = 1.5×. The
  design breaks the way the scaling doc's knee analysis breaks:
  force-generating cross-sections lose to volume-scaled loads, and
  the fix is disproportion — thicker tendons, larger moment arms
  (deeper fingers), or accepting lower relative payload.

## 8. Recommendation: what to build first

**Build a one-motor-per-finger, underactuated, forearm-tendon hand
first — five fingers, coupled MCP/PIP/DIP flexion per finger, a
dedicated thumb-opposition DOF, antagonistic or spring extension
decided by bench test, and distal tension sensing on at least the
thumb and index.** In the terms of §2.3: roughly 15–17 kinematic DOF,
6 actuated DOF, motors in the forearm. That is the Aero/PHANTOM/InMoov
architecture with ORCA's routing discipline and iCub's tension
sensing, sized by §7.1 for **10–15 N fingertip force and a 20 N
stretch goal**, not for human tip pinch.

Reasons, in order of weight:

1. **It matches the body's existing architecture.** A synthetic body
   whose limbs are tendon/muscle-driven already has forearm volume,
   tendon routing, and tension sensing as native concepts. In-finger
   motors (LEAP, Allegro) would introduce a second actuation
   philosophy, finger heat, and a 30%-oversize hand [16]; a
   below-palm motor block (DASH [19]) is a prosthetic compromise a
   full body does not need.
2. **Force is adequate where it matters.** 10–15 N fingertip force
   with adaptive curl gives enveloping grasps far stronger than the
   fingertip number suggests (§7.1 caveat i; ORCA's 103 N four-finger
   hold [24], Ability's 78 N power grasp at 6 DOF [29]). Human tip
   pinch is the wrong first target: it costs 400–540 N tendon tension
   and a motor class that dominates the forearm.
3. **Complexity is spent on the thumb, where taxonomy coverage is
   won.** Feix coverage turns on thumb opposition and position [9];
   BiDexHand reaches 33/33 with coupled joints and 2.14 N fingertip
   force [39], proving coverage does not require full actuation. A
   fixed opposed thumb is the false economy; independent MCP
   abduction on all four fingers is the expensive luxury. One spread
   DOF (iCub-style [27]) or fixed slight spread is the middle path.
4. **Licence-clean by construction.** Every open design above is
   non-commercial, copyleft, conflicting, or unlicensed as read
   (§3–§5). A clean-room hand designed from the mechanisms and
   numbers in this note — differentials, coupled curl, antagonistic
   pairs, re-tensioning spools — can be MIT without vendoring
   anyone's CAD. Only Yale's MIT control code [15] is directly
   reusable, and even that should be reimplemented to fit the body's
   control stack rather than adopted wholesale.
5. **It fails informatively.** Tendon stretch, friction hysteresis,
   and termination settling (§6) are the programme's core unknowns,
   and a tendon hand measures them in the exact geometry the body
   will use. A direct-drive hand would defer every one of those
   questions.

**What not to build first:** a fully actuated 16–20 motor hand (cost,
mass, and control burden before grasp requirements are proven); a
one-motor differential gripper as the *hand* (no precision pinch, no
independent fingers — though it remains a fine bench testbed for
differential mechanisms, §3.1); and any design copied from published
CAD, on licence grounds alone.

### 8.1 Cheap bench experiments, in order

Each is days of work and answers a question §6–§7 left open:

1. **Single-finger tendon rig.** One printed finger, one tendon,
   interchangeable pulleys (vary D/d) and moment arms (5 / 8 / 11 mm).
   Measure fingertip force versus motor-side tension, straight and
   curled, to validate T = F·L/r and measure the friction multiplier
   e^(μθ) for the actual routing. This calibrates §7.1.
2. **Routing friction loop.** Tendon through the intended tube/pulley
   path with adjustable total wrap angle; measure pull/release tension
   hysteresis at 50 / 150 / 300 N. Decides tube material, pulley
   count, and whether distal tension sensing is mandatory.
3. **Tendon candidate cycling.** Steel 7×19 versus braided UHMWPE
   versus braided nylon fishing line (ORCA's choice [24]), terminated
   as in the hand, cycled at working tension for 10,000 cycles with
   length logged. Measures bedding-down, creep rate, and failure
   location; sets re-tensioning travel and replacement interval.
4. **Extension decision test.** Spring return versus antagonistic
   tendon on the single-finger rig: opening force, opening time,
   flexion-force tax, and slack/backlash measured at the fingertip
   under load reversal. This is the largest open architecture choice.
5. **Differential versus independent fingers.** Two-finger rig with a
   floating-pulley differential (Yale/SDM pattern [10][12]) against
   independent tendons, grasping off-centre cylinders; measure contact
   force equality and enveloping range. Decides whether any
   differential coupling is worth its loss of independence.
6. **Taxonomy smoke test.** With a five-finger prototype, attempt the
   17 reduced Feix grasps [9] with household objects and record
   pass/fail per grasp with the failure reason (aperture, thumb
   position, force, friction). Coverage gaps then drive the second
   iteration's DOF budget instead of opinion.

### 8.2 Open questions and gaps

- **No published mass** for DASH, iCub hand, SoftHand-A, or PHANTOM in
  the sources read; mass comparisons in §3–§5 have holes that only
  upstream disclosure or replication can fill.
- **Licence verification owed** before any reuse: LEAP's conflicting
  licence statements [17][18], ORCA's MIT/CC/non-commercial wording
  [25], DASH's unstated licence [21], SoftHand-A's missing LICENSE
  [34], PHANTOM's and Aero's unnamed licences [36][37], iCub's
  GPL/GFDL inconsistency [28].
- **Backlash has no published number** for tendon hands (§6.4); the
  programme must measure its own.
- **No universal PIP:DIP coupling ratio** was verified from an opened
  primary source; coupling ratios in §3 designs are design choices,
  and experiment 1 above should sweep the ratio rather than copy one.
- **Fingertip force protocols are incomparable across papers**
  (pull-out, uncurl, wrench, grip-tester hold, static fingertip).
  The programme should publish its protocol with its numbers, as the
  LEAP/InMoov shared-protocol comparison [16] shows the value of.
- **Skin and surface interaction** — fingertip friction, compliance,
  and tactile sensing density — is covered only where hands report it
  (Shadow taxels [26], Ability FSRs [29], SoftHand-A vision tactile
  [33]); it belongs to the skin/surface workstream and is not sized
  here.
- **Thermal limits** of UHMWPE tendons (70 °C advised long-duration
  limit [42]) inside a warm synthetic forearm are unexamined; if
  forearm actuators run hot, steel or nylon tendons may win on
  temperature alone.
- **Wrist DOF** is excluded from most counts above (ORCA includes one
  wrist DOF [24]); the body plan must decide wrist flexion/deviation
  and forearm rotation as part of the arm, not the hand, and state
  the boundary.

## 9. Sources

[1] Frontiers in Computational Neuroscience, hand movement review:
https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2015.00027/full

[2] SimTK, musculoskeletal hand/wrist model: https://simtk.org/projects/arms_hand_model

[3] Rigid–flexible coupled prosthetic hand paper:
https://pmc.ncbi.nlm.nih.gov/articles/PMC12526968/

[4] Tian et al., cable-driven robotic hand:
https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2017.00065/pdf

[5] ANSUR II-derived hand anthropometry:
https://madegooddesigns.com/tools/hand-size-chart/

[6] Segment mass parameters, de Leva / Plagenhoef table: https://exrx.net/Kinesiology/Segments

[7] Swiss normative grip/pinch table, n = 978: https://pmc.ncbi.nlm.nih.gov/articles/PMC2882344/table/T1/

[8] Indian multicentre grip/pinch norms, n = 1,019: https://www.thieme-connect.com/products/ejournals/abstract/10.1055/s-0044-1788999

[9] Feix et al., GRASP taxonomy:
https://www.csc.kth.se/grasp/taxonomyGRASP.pdf

[10] Dollar & Howe, SDM Hand:
http://graphics.cs.cmu.edu/nsp/course/16899-s10/papers/hands/SDMDollarHoweHand/DollarHoweHandIJRR2010.pdf

[11] Borràs & Dollar, underactuated finger analysis:
http://www.iri.upc.edu/people/jborras/papers/ICRA2013.pdf

[12] Yale OpenHand Project and Model T page: https://www.eng.yale.edu/grablab/openhand/ and
https://www.eng.yale.edu/grablab/openhand/model_t.html

[13] Yale openhand-hardware repository README: https://raw.githubusercontent.com/grablab/openhand-hardware/master/README.md

[14] Yale ICRA 2013 OpenHand tutorial: https://www.eng.yale.edu/grablab/icra2013/

[15] Yale openhand_node licence via GitHub API:
https://api.github.com/repos/grablab/openhand_node/license

[16] Shaw, Agarwal & Pathak, LEAP Hand, RSS 2023: https://ar5iv.labs.arxiv.org/html/2309.06440

[17] LEAP_Hand_API readme: https://raw.githubusercontent.com/leap-hand/LEAP_Hand_API/main/readme.md

[18] LEAP_Hand_API root LICENSE: https://raw.githubusercontent.com/leap-hand/LEAP_Hand_API/main/LICENSE

[19] Mannam et al., DASH Hand:
https://arxiv.org/pdf/2306.04784

[20] DASH follow-on paper:
https://arxiv.org/pdf/2403.09933

[21] DASH project site:
https://dash-through-interaction.github.io/

[22] InMoov hand comparison study:
https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2020.00057/full

[23] InMoov hand i2 build page: https://inmoov.fr/hand-i2/

[24] Christoph et al., ORCA Hand: https://arxiv.org/html/2504.04259

[25] ORCA Hand project page:
https://srl.ethz.ch/orcahand

[26] Shadow Dexterous Hand E technical specification:
https://shadowrobot.com/wp-content/uploads/2024/12/shadow_dexterous_hand_e_technical_specification_20241204.pdf

[27] iCub hand design paper:
http://www.isr.ist.utl.pt/vislab/publications/07-JAR-icub-compress.pdf

[28] Metta et al., iCub platform paper:
http://lornat75.github.io/pdfs/2010-metta-theicub.pdf

[29] PSYONIC Ability Hand, distributor page: https://futura-automation.com/product/psyonic-ability-hand-robotic-hand/

[30] Wonik Allegro Hand V4, distributor spec reproduction:
https://www.robotsusa.com/wonik-allegro-hand-v4.htm

[31] Tesollo robotic hand product comparison:
https://www.tesollo.com/resources/robotic-hand-product-comparison

[32] Robotiq 2F-85 adaptive gripper manual:
https://manuals.plus/m/9deaa2f76e04a2a224abd15217f3f908e0a7e6f132ac0fdfd7d9443b797b3b12.pdf

[33] Li et al., Tactile SoftHand-A:
https://arxiv.org/html/2406.12731v2

[34] Tactile SoftHand-A repository: https://github.com/HaoranLi-Data/Tactile_SoftHand_A

[35] Lee, Park & Cho, underactuated hand with tendon-based
proprioception:
https://arxiv.org/pdf/2509.12969

[36] Yan et al., PHANTOM Hand:
https://arxiv.org/html/2603.23152v1

[37] Wang et al., Aero Hand Open:
https://arxiv.org/html/2608.28578v2

[38] Aero Hand Open project page:
https://chestnut-robotics.github.io/aero-hand-open/

[39] BiDexHand: https://arxiv.org/pdf/2504.14712

[40] Popov et al., portable exoskeleton glove, 36.9% at 90°/μ=0.2, 60–70% efficiency):
https://www.researchgate.net/publication/311796559_Portable_Exoskeleton_Glove_With_Soft_Structure_for_Hand_Assistance_in_Activities_of_Daily_Living

[41] Vendor engineering article on tendon-hand failure modes — lower authority:
https://www.maeden.com/post/what-fails-first-tendon-driven-robot-hand-cord-termination-or-routing

[42] DSM Dyneema comprehensive fact sheet, 2008:
https://www.vanwalt.com/pdf/fact-sheets/Dyneema-Comprehensive-factsheet-UHMWPE.pdf

[43] Honeywell Spectra 1200-denier S-900 yarn:
https://honeywell-65-prod.adobecqms.net/us/en/products/spectra-fibers/industrial-grade-fiber/s-900/spectra-1200-denier-s-900

[44] Asane et al., Dyneema DM20 cyclic strain behaviour:
https://www.researchgate.net/publication/347169803_Investigating_the_Strain_Behaviour_of_Dyneema_under_Cyclic_Loads

[45] Grade 316 stainless wire-rope catalogue:
https://sweets.construction.com/swts_content_files/150878/E794666.pdf

[46] Yale OpenHand CAD guide:
https://www.eng.yale.edu/grablab/openhand/OpenHand%20CAD%20Guide.pdf

Additional review source for Yale Model T DOF/mass/holding-force
cross-check: https://pmc.ncbi.nlm.nih.gov/articles/PMC8989736/
