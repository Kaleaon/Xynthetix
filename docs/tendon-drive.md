# Tendon drive at body scale: cable materials, routing friction, proximal mass, and series elasticity

**Date:** 2026-12-21 (Monday — artificial muscles)
**Status:** research note, sourced. This is the whole-body transmission
note that the hand-scale and sensing notes defer to. It builds on
[tendon-driven-hands.md](tendon-driven-hands.md) (§6 friction, stretch,
wear, backlash at hand scale; §7 worked 19 cm hand),
[tendon-force-sensing.md](tendon-force-sensing.md) (capstan relation and
where to measure tension), [yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md)
(fibre-level datasheets), [knee-extensor-problem.md](knee-extensor-problem.md)
(200 Nm reference peak, 4,348 N at a 46 mm moment arm, 96 mm excursion),
and [scaling-laws-body-size.md](scaling-laws-body-size.md) (1.4–2.7 m
programme range). Their results are used, not re-derived. Numbers marked
*[computed]* are arithmetic on stated assumptions so they can be
recomputed; everything else carries a numbered source.

**Question:** if a joint's motor does not sit on the joint — the
programme's default assumption — what carries the force the last
0.3–0.9 m, what does that carrier cost in friction, stretch, creep, and
pulley size, where should the motor sit instead, and how much deliberate
spring belongs in series with the cable?

## Key findings (up front)

1. **At knee force, every candidate cable is a few millimetres thick and
   tens of grams per metre — cable mass is not the decision.** Sized for
   the 4,348 N reference peak with a factor of roughly 4–5 on spliced
   breaking strength, the options are 5 mm UHMWPE braid (15 g/m),
   4 mm Vectran braid (13 g/m), 6 mm aramid braid (mass not listed by
   the source checked), or 4.8 mm 7×19 stainless wire rope
   (~80 g/m *[computed]*). Even steel adds under 50 g over a 0.6 m
   route *[computed]*. The choice is made by creep, bend fatigue,
   termination, and temperature — not by weight (§1, §5).
2. **UHMWPE creep is manageable only if the cable is oversized past the
   strength requirement.** DSM's modelled example — a 1,000 kN rope held
   at 200 kN (20% of break) at 16 °C — creeps 0.5%/yr in SK78 and
   2.3%/yr in SK75 [2]. A 5 mm AmSteel-Blue knee tendon peaks at almost
   exactly that 20% fraction *[computed]*, so a body that stands on its
   tendons for months needs either a larger diameter, a low-creep grade
   (DM20-class), periodic re-tensioning, or a different fibre. Standing
   load fraction, not peak fraction, is the number that governs (§1.2).
3. **Routing friction is a wrap-angle budget, and the budget is spent
   exponentially.** With a measured Spectra-on-Teflon coefficient of
   0.055, 180° of total bend costs a factor 1.19 in motor-side force;
   with a steel-on-steel 0.15 it costs 1.60, and 270° costs 2.03
   *[computed from 14]*. Pulley routing with rolling contact avoids
   most of this; sliding guides and Bowden sheaths pay it in full, plus
   hysteresis that no proximal encoder can see through (§2).
4. **Moving a motor proximally is worth roughly an order of magnitude
   of swing inertia.** A 1.5 kg actuator at 0.65 m from the shoulder
   contributes 0.63 kg·m²; the same mass at 0.10 m contributes
   0.015 kg·m² *[computed]*. That is the entire argument for tendon
   drive in one line — and its price is paid in §2's friction and §1's
   stretch, which grow with route length (§3).
5. **The cable is already a series spring, and not a soft one.** The
   worked knee tendon stretches about 4 mm at peak load over 0.6 m,
   equivalent to roughly 2,200 Nm/rad at the joint *[computed]* —
   several times stiffer than the 500–700 Nm/rad springs published for
   humanoid-scale leg joints. Deliberate series elasticity therefore
   has to be added on purpose; it does not come free with the cable,
   and cable stretch must be budgeted as position error, not relied on
   as compliance (§4, §5).
6. **Terminations, not cable, set the real breaking strength.** A good
   splice retains about 90% of quoted strength; a knot retains roughly
   40% in HMPE or LCP and as little as 30% in aramid [10]. Every sizing
   below uses spliced or catalogue-minimum figures and treats knots as
   prohibited in load paths (§1.5).

## 1. Cable materials at body scale

Fibre-level properties (tenacity, modulus, density, melting behaviour)
are tabulated in [yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md)
and are not repeated here. This section compares finished cables —
braided rope and wire rope as bought — because a tendon is terminated,
bent, and routed, and none of those behaviours follow from fibre data
alone.

### 1.1 The four candidates, as catalogue products

**UHMWPE braid (Dyneema/Spectra class).** Samson's AmSteel-Blue is a
12-strand single braid of Dyneema HMPE, Samthane-coated, specific
gravity 0.98; its published strengths are for spliced rope, with ISO
figures for unspliced [1]. Representative sizes: 2.5 mm, 0.45 kg/100 m,
650 kg minimum spliced strength; 4 mm, 1.1 kg/100 m, 1,600 kg; 5 mm,
1.5 kg/100 m, 2,200 kg; 6 mm, 2.4 kg/100 m, 3,500 kg [1]. Elastic
elongation is published as 0.46% at 10% of break strength, 0.70% at
20%, and 0.96% at 30% [1] — the most directly usable stretch data of
any candidate here, because it is measured on the finished rope.

**Stainless wire rope.** Constructions trade flexibility against
strength and stretch. A Wesco catalogue table for 316 stainless gives,
for 7×19, minimum strengths of 1,760 lbf
at 1/8 in (3.18 mm), 3,700 lbf at 3/16 in (4.76 mm), and 6,400 lbf at
1/4 in (6.35 mm), with a fill factor of 0.57; 7×7 is listed at
480 lbf (1/16 in), 920 lbf (3/32 in), and 1,700 lbf (1/8 in) with fill
factor 0.55 [4]. Sava's catalogue shows the same pattern at small
diameters and adds the construction comparison at fixed diameter: at
0.093 in (2.36 mm), 1×19 breaks at 1,200 lbf against 920 lbf for both
7×7 and 7×19 [5]. So at equal diameter 1×19 is strongest and stiffest,
7×19 most flexible, 7×7 between — matching the hand note's summary
from a different catalogue ([tendon-driven-hands.md](tendon-driven-hands.md)
§6.2). Sava also lists nylon- and FEP-coated variants of the same
constructions [5], which matter for §2: a coated steel cable in a
guide is a different friction pair from bare steel.

**Aramid braid.** A braided aramid cord range (Twaron) lists breaking
loads of 250 daN at 2 mm, 560 daN at 3 mm, and 2,000 daN at 6 mm,
elongation at break 2–4%, working-load elongation under 1.5%, and knot
strength 30–40% [9]. The same source warns that aramid is
kink-sensitive, that too-small bending radii reduce strength, and
recommends a minimum bending radius of 15× rope diameter [9]. Fibre
data (Kevlar 49: 3.0 GPa, 112 GPa modulus, decomposes rather than
melts) are in the yarn shortlist; the rope-level picture is a strong,
heat-tolerant cable that dislikes being bent and sheds fibrils under
abrasion.

**Vectran / LCP braid.** Kuraray's brochure gives Vectran HT fibre at
3.2 GPa break strength, 75 GPa initial modulus, 3.8% elongation at
break, density 1.4 g/cm³, and a 350 °C melting point, with excellent
creep resistance and flex/fold characteristics claimed qualitatively
[7]. Yale's Vectrus single-braid rope (100% Vectran, coated) publishes
spliced minimum strengths of 310 kg at 2 mm (0.3 kg/100 m), 1,000 kg
at 3 mm (0.7 kg/100 m), 1,900 kg at 4 mm (1.3 kg/100 m), and 2,200 kg
at 5 mm (1.5 kg/100 m); Yale states a 325 °C melting point and "little
to no creep" [8]. Note the melting-point disagreement between fibre
maker (350 °C [7]) and rope maker (325 °C [8]); either way it is far
above anything a body interior should reach. Yale also states LCP is
more tolerant of tight bending radii in terminations than other
high-modulus fibres [8].

**PTFE-coated options** are not a fifth material so much as a surface
treatment applied to two of the above: FEP/nylon-coated wire rope [5],
and PTFE as the sheath or guide material (§2.3). PTFE-on-steel friction
is commonly tabulated around μ = 0.04–0.10 dry [27], but the measured
pair values in §2.2 are the ones to design with.

### 1.2 Creep: the UHMWPE trap, with conditions attached

DSM is explicit that UHMWPE fibres under long-term static load elongate
with time, that higher load and higher temperature accelerate it, and
that discard timing depends on load, temperature, and rope weight [2].
Their modelled comparison, for a 1,000 kN break-strength rope held at
200 kN and 16 °C, gives creep rates of 0.0%/yr (DM20), 0.5%/yr (SK78),
and 2.3%/yr (SK75), with corresponding creep lifetimes of 250, 15, and
7 years, flagged as indicative only [2]. The fibre fact sheet gives
the laboratory form of the same behaviour: creep at 30 °C and 300 MPa
of 0.02%/day (SK75) and about 0.006%/day (SK78), melting range
144–152 °C, and a 70 °C advised long-duration temperature limit [3].

Two design consequences follow. First, grade matters more than
diameter for a standing tendon: SK75 at a sustained 20% of break is
growing 2.3%/yr in DSM's model, which over a 0.6 m knee route is
about 13.8 mm/yr *[computed]* — more than the entire elastic stretch at
peak load. Second, the relevant load fraction is the sustained one. A
knee tendon peaks at 4,348 N for seconds but may hold a standing
fraction for hours; sizing so the *standing* fraction stays near or
below 10% of break, and specifying SK78 or a DM20-class fibre rather
than generic HMPE, is what keeps creep a maintenance item instead of
a calibration failure. Vectran's counter-claim is qualitative in the
sources opened ("excellent creep resistance" [7], "little to no
creep" [8]); no rate with stated load and temperature was found in
this pass, which is gap G2 below. Steel does not creep at body
temperatures in any catalogue sense; its length changes are
constructional bedding-down and elastic stretch (§1.3).

### 1.3 Stretch under working load

Three different mechanisms hide under "stretch," and they must be
budgeted separately:

- **Elastic stretch** recovers on unload. For AmSteel-Blue it is
  published directly as a function of load fraction [1]. For steel,
  Certex gives the construction-modulus form Δ = W·L/(E·A) with A the
  circumscribed-circle area and E a construction constant — 12,600
  kp/mm² for 1×7 and 10,900 kp/mm² for 1×19, at a 5:1 safety factor
  [6]. The hand note's catalogue gave 47.5 kN/mm² for 7×19 on the same
  gross-area convention ([tendon-driven-hands.md](tendon-driven-hands.md)
  §6.2); §5 uses that value and labels it an assumption to verify.
- **Constructional stretch** (bedding-down) is permanent seating of
  strands or braid. Certex tabulates initial extension for steel-core
  rope at about 0.125% lightly loaded (SF 8), 0.25% at SF 5, 0.5% at
  SF 3, and 1% heavily loaded with many bends [6]. Synthetic braid has
  the same phenomenon; the hand note's cyclic test of a spliced
  Dyneema tendon showed length growth far beyond catalogue elastic
  figures, dominated by construction and creep rather than elasticity
  ([tendon-driven-hands.md](tendon-driven-hands.md) §6.2). Pre-tensioning
  / proof-loading before calibration is the standard countermeasure,
  and re-tensioning hardware (ORCA's ratchet spools, §3.2) is the
  in-service one.
- **Creep** (§1.2) is the slow permanent term, UHMWPE-specific among
  these candidates at body temperature.

### 1.4 Bend fatigue and minimum pulley diameter (D/d)

Bending a cable over a pulley adds bending stress on top of tension;
the governing ratio is pulley diameter D over cable diameter d.
Published guidance, by material:

- **Braided synthetic rope generally:** Samson guidance reproduced by
  a rigging supplier specifies sheave diameters of at least 8× rope
  diameter for braided ropes (10× for twisted/plaited), groove diameter
  at least 10% greater than rope diameter, round grooves rather than
  V-grooves, and fixed-pin terminations at least 3× rope diameter
  [13].
- **By fibre:** one cordage supplier's starting-point table gives
  minimum D/d of 8:1–15:1 for UHMWPE, 10:1–20:1 for Vectran, and
  15:1–30:1 for para-aramid, explicitly as starting points to validate
  against construction and load case [11]. This is supplier guidance,
  not a standard, and is treated as such below.
- **Wire rope:** an industry summary of pulley tables gives desirable
  minimum D/d of about 24:1–25:1 for 7×19 (critical minimum about
  18:1) and about 40:1–42:1 for 7×7 (critical about 26:1–28:1), noting
  that 7×19 is usually chosen over 7×7 for cables running over pulleys
  precisely because it tolerates smaller pulleys [12].

The practical reading: polymer braid tolerates pulleys roughly two to
three times smaller, relative to cable diameter, than wire rope does.
At knee scale that is the difference between a 40 mm pulley (5 mm
UHMWPE at D/d = 8) and a 114 mm pulley (4.76 mm 7×19 at D/d = 24)
*[computed]* — the steel option's pulley may not fit inside a thigh
or shank envelope at all, which can decide the material before fatigue
life is even discussed. None of the sources opened gives bend-fatigue
*cycle counts* at robot-relevant D/d and load fraction for these exact
cables; that is gap G1 and experiment E2.

### 1.5 Terminations and their efficiency

Marlow Ropes' technical guidance is the clearest single statement:
knotted polyester/nylon retains about 50% of strength, knotted HMPE
or LCP about 40%, knotted aramid as little as 30%, while a well-made
splice typically retains 90%, and HMPE ropes are often quoted at
spliced strength already [10]. The aramid cord source independently
lists knot strength at 30–40% [9]. For wire rope, an industry summary
gives swaged sockets at 90–100% of rope breaking strength, Flemish-eye
mechanical splices at 90–95%+, and wire-rope clips at 80% [30]; but
small-cable practice is less generous — a standard ball end or
hand-swaged fitting on 1/8 in and larger cable holds only about 60%
of cable breaking strength [12]. The spread between sources is
itself the lesson: termination efficiency is a property of the
specific fitting and workmanship, not the material. Design rule
adopted here: spliced eyes for synthetic braid
(sized on spliced catalogue minima [1][8]), swaged fittings for wire
rope (derated to 90% for machine-swaged sockets [30], and to 60%
for ball ends or hand swages [12]), knots
prohibited in primary load paths, and every termination proof-loaded
before it is trusted (E1).

### 1.6 Temperature, abrasion, availability

Temperature ceilings rank steel (no practical limit in a body) >
aramid (decomposes, does not melt; fibre data in the yarn shortlist) >
Vectran (325–350 °C melt [7][8]) > UHMWPE (144–152 °C melt, 70 °C
advised long-duration limit [3]). The UHMWPE ceiling is the only one a
body can plausibly approach: a tendon routed against a hot motor
housing or gearbox is a design error, not bad luck. Abrasion claims
are qualitative in every source opened — Samthane coating "enhances"
abrasion and cut resistance [1], Yale's coating increases abrasion
resistance [8], aramid fibrillates (yarn shortlist) — and none gives a
wear rate against a pulley groove or guide edge. Availability is good
for all four in the diameters needed: AmSteel-Blue and Vectrus are
catalogue ropes down to 2–2.5 mm [1][8], wire rope is catalogue down
to sub-millimetre [5], aramid cord is sold by the metre from 0.4 mm
[9]. No per-metre prices were captured in this pass (gap G5); at
15 g/m and a few metres per limb, cable purchase cost is unlikely to
govern, but that is an expectation, not a sourced figure.

## 2. Routing friction

The capstan relation and its consequences for force sensing are covered
in [tendon-force-sensing.md](tendon-force-sensing.md); only the design
arithmetic is repeated here. When a cable slides against a guide or
sheath through total wrap angle θ with friction coefficient μ, motor
side tension must exceed load-side tension by the factor e^(μθ) when
pulling, and the factor inverts when paying out — which is why the
same routing produces hysteresis: tension at the joint depends on
which direction the cable last moved, and a proximal encoder cannot
prove distal tension.

### 2.1 Measured coefficients

The most directly relevant measurement found is from the SERKA remote
knee actuator: Carlson et al. measured μ = 0.15 for steel-on-steel
contact and μ = 0.055 for Spectra cable in a Teflon-lined Bowden
sheath [14]. A cable-conduit modelling study measured μ = 0.147 for
its cable/conduit pair, with cable stiffness 15.43 kN/m and conduit
stiffness 137.76 kN/m in that small-scale setup [15]. PTFE-on-steel
tabulations around 0.04–0.10 dry [27] are consistent with the
Spectra–Teflon figure being a property of the pair, not of PTFE alone.
No measured coefficient for UHMWPE braid over a polymer pulley groove,
or for coated wire rope in a PTFE guide, was found in this pass
(gap G3).

### 2.2 The wrap-angle budget

*[Computed]* motor-side force multiplier e^(μθ):

| μ (pair) | 90° | 180° | 270° | 360° |
|---|---:|---:|---:|---:|
| 0.04 (PTFE-class, optimistic) | 1.06 | 1.13 | 1.21 | 1.29 |
| 0.055 (Spectra–Teflon, measured [14]) | 1.09 | 1.19 | 1.30 | 1.41 |
| 0.10 (assumed mid) | 1.17 | 1.37 | 1.60 | 1.87 |
| 0.147 (cable-conduit, measured [15]) | 1.26 | 1.59 | 2.00 | 2.52 |
| 0.15 (steel–steel, measured [14]) | 1.27 | 1.60 | 2.03 | 2.57 |

Read as a budget: a limb route that turns the cable through a total of
180° in sliding contact with a good liner costs about 19% extra motor
force and the same percentage of force-control authority lost to
hysteresis; the same route in bare steel contact costs 60%. Every
additional right angle is multiplicative, not additive. Routing design
is therefore first a geometry problem (minimise total deflection, put
unavoidable turns on pulleys) and only second a materials problem
(choose the low-μ pair for the sliding contact that remains).

### 2.3 Pulley vs sliding guide vs Bowden sheath

- **Pulleys (rolling contact)** replace sliding friction with bearing
  friction and cable bending loss. No source opened quantifies
  per-pulley efficiency for robot-scale tendon pulleys (gap G3); the
  qualitative advantage is large and the costs are packaging (D/d,
  §1.4), mass at the joint, and a groove that must match cable
  diameter. ORCA's hand deflects tendons around smooth metal pins and
  rods to avoid contact with printed plastic, reserving Teflon tubes
  for nonlinear routing [22] — pins are the small-scale version of the
  same idea, trading rolling for a hard, smooth, low-wear sliding
  surface at small wrap angles.
- **Sliding guides** (eyelet, fairlead, tube mouth) are compact and
  cheap and pay full capstan friction on their wrap angle, plus
  concentrated wear at entry/exit edges. Acceptable for small
  deflections; a route built from many guide turns is a friction
  multiplier with a cable in it.
- **Bowden sheath** (cable inside a compression-resistant conduit)
  frees the route geometry entirely — the motor can be anywhere the
  sheath can bend to — at the price of the highest total wrap angle,
  sheath compression adding its own compliance in series, and
  friction that changes as the limb posture changes the sheath shape.
  SERKA is the worked example: Spectra cable in a Teflon-lined,
  steel-coil-reinforced sheath, with the explicit design lessons that
  a stiff sheath reduces bending and hence friction, and that
  minimising cable angle at sheath exits increased cable life [14].
  A Bowden-tether study over 10–15 m lines found force-transmission
  efficiency improvements of 23% from sheath choice, 18% from cable
  choice (uncoated steel best in that test), and 2% from silicone
  lubricant on PTFE, with lower pretension and lower cable speed also
  helping [16] — long-line results, but they rank the variables:
  sheath and cable pairing first, lubricant last.

### 2.4 Hysteresis, backdrivability, lubrication

Friction in the route is a deadband around zero velocity: below the
breakaway tension difference, the joint does not move and does not
report load to the motor. SERKA's authors state the general form —
Bowden friction reduces backdrivability and makes control difficult,
and a series spring is what restores usable backdrivability by
absorbing the position error friction creates [14]. Whole-transmission
efficiency figures for complete tendon robots are scarce in the
sources opened; the hand note cites an exoskeleton-glove estimate of
60–70% routing efficiency ([tendon-driven-hands.md](tendon-driven-hands.md)
§6.1), and no equivalent whole-limb number was found here (gap G4).
Lubrication is a second-order lever on the evidence available: 2%
efficiency from silicone lubricant in the long-line Bowden study [16],
against 23% from sheath selection. Lubricant also migrates, collects
debris, and changes μ over time; the design position here is to choose
pairs that are dry-slippery (UHMWPE or coated cable against PTFE or
polished metal) and treat lubricant as an experiment (E3), not a
baseline.


## 3. Proximal mass strategy

### 3.1 The arithmetic

A point mass m at distance r from a joint axis contributes inertia
I = m·r² about that axis. *[Computed]* examples:

| Actuator mass | At wrist/ankle | I there | At shoulder/hip | I there | Ratio |
|---:|---:|---:|---:|---:|---:|
| 1.0 kg | 0.60 m | 0.360 kg·m² | 0.08 m | 0.006 kg·m² | 56× |
| 1.5 kg | 0.65 m | 0.634 kg·m² | 0.10 m | 0.015 kg·m² | 42× |
| 2.0 kg | 0.85 m | 1.445 kg·m² | 0.15 m | 0.045 kg·m² | 32× |

The 1.5 kg case as torque and power: swinging the arm with angular
acceleration α = 5 rad/s² needs τ = I·α = 3.2 Nm just for the distal
actuator's inertia, against 0.08 Nm proximal *[computed]*; at angular
velocity 2 rad/s the inertial power τ·ω differs by about 6 W
*[computed]*. Those are not large absolute numbers next to a 40 Nm
elbow — the real costs are elsewhere: every distal kilogram must also
be lifted against gravity by every proximal joint, accelerated and
decelerated at every direction change, and carried through impacts.
Inertia also sets how the limb behaves when it hits something: distal
mass is what the contact feels. Proximal placement is how a limb stays
light at the end that moves fastest and meets the world, while the
heavy, hot, serviceable parts sit where the structure is already
strong. This is the same reasoning ORCA states for hands — embedding
motors in fingers increases inertia and limits power output [22] —
scaled up to whole limbs.

### 3.2 Prior art, as published

- **Kenshiro** (University of Tokyo) is the distributed extreme: a
  1.58 m, 50 kg tendon-driven humanoid with 160 artificial muscles
  (50 in the legs, 76 in the torso, 12 in the shoulder, 22 in the
  neck) driven by 93 brushless motors of 60–100 W class, with motor
  heat a stated selection criterion because no cooling system could
  be installed [20]. A later muscle-module paper counts 105 muscle
  actuators, 323 sensors, and 159 control boards, and names complex
  cable routing and declining maintainability as the problems
  modularisation was meant to solve [28]. Kenshiro places motors
  anatomically, along the limbs, rather than concentrating them —
  proximal-mass strategy by anatomy rather than by torso packaging.
- **Roboy** concentrates arm actuation in the torso: its chest/upper
  back housing contains 18 motor units of 500 N each for the arms,
  while the hand's 20 servo motors sit on the forearm [21]. Its
  MyoMuscle (500 N) and MyoBrick (100–300 N) units put a spring in
  series with each tendon and sense spring deflection [21] — proximal
  placement and series elasticity as one package. Roboy's published
  whole-body mass is about 80 kg in the same source [21]; leg
  actuation there is explicitly for tricycle riding, with motors
  above the hip, on the thigh, and on the lower leg [21], so it is
  not evidence for walking-leg placement.
- **ECCEROBOT / Myon lineage** copies anatomy with antagonistic DC
  motors coupled through tendons, elastic springs in the tendons for
  passive compliance, and a puller-and-follower control concept so the
  inactive tendon does not slacken [23]. About 80 actuators, each a
  motor, gearbox, spindle, kite-line tendon, and elastic cord, are
  reported for ECCEROBOT-2 in secondary coverage; the primary paper
  opened is the modelling/control description [23], and actuator
  masses were not stated in it (gap G6).
- **ORCA hand** (ETH Zurich, 2025): 17 DoF, antagonistic 0.4 mm
  braided nylon tendons, motors in a forearm tower, metal pins and
  Teflon tubes for routing, ratchet-spool re-tensioning, over 10,000
  cycles / ~20 h without hardware failure in durability testing [22].
  The forearm is the proximal segment for a hand; ORCA is the
  cleanest current evidence that the pattern works at small scale.
- **Shadow Dexterous Hand**: 20 DC motors in the forearm driving
  finger joints through tendons, 40 tendon load sensors, hand plus
  forearm 4.3 kg, per a reseller's published specification [26]. The mass figure is a warning as much as a
  precedent: proximal placement does not make actuation light, it
  makes the *distal* segment light — the forearm carries the bill.
- **DLR Hand Arm System**: antagonistic tendon drives with variable
  stiffness actuation, tendons routed to minimise friction and wear,
  30 N fingertip force in stretched configuration [29], joint stiffness
  adjusted by tendon pre-tension [24]. DLR's analysis of antagonistic
  tendon mechanisms makes the coupling explicit: torque workspace and
  stiffness workspace are not independent, because tendon force limits
  cap both [24].

No public source opened in this pass states actuator placement or
masses for Nadia/Apptronik or for the electric Atlas in terms usable
here; both are omitted rather than speculated about (gap G6).

### 3.3 What proximal placement costs

- **Longer tendons** stretch more (Δ ∝ L), creep more in absolute
  millimetres, and accumulate more wrap angle. The §5 knee numbers
  assume a 0.6 m route; doubling the route doubles elastic stretch
  and constructional growth *[computed]*.
- **Packaging**: tendon corridors compete with structure, wiring, and
  the antagonistic partner tendon. Kenshiro's routing complexity at
  105 actuators [28] is the cautionary data point; a body with two
  tendons per joint and ~30 joints routes ~60 cables, each needing a
  defined path, guides, and service access.
- **Heat concentration**: motors moved to torso/pelvis put their losses
  in one volume. Kenshiro selected motors partly on low heat
  dissipation because cooling could not be installed [20]; a torso
  full of 500 N-class units [21] needs a thermal path designed, not
  assumed. UHMWPE's 70 °C long-duration limit [3] then constrains
  tendon routing near those motors (§1.6).
- **Structure**: proximal motors still react their torque into the
  proximal segment; the joint pulley and tendon anchors carry full
  tendon tension (kilonewtons at the knee, §5) into light distal
  structure. The distal segment gets lighter in mass, not in load.

## 4. Series elasticity

### 4.1 Origins and the trade-off

Pratt and Williamson's 1995 series-elastic actuator paper argues
against the traditional "stiffer is better" interface: reducing
interface stiffness buys shock tolerance, lower reflected inertia,
more accurate and stable force control, less inadvertent damage, and
energy storage, at the cost of lower zero-motion force bandwidth
[17]. The mechanism is that output force becomes spring constant
times measured deflection, turning force control into position
control across the spring, and the spring low-pass-filters shock
loads before they reach gear teeth [17]. Reflected inertia through
N:1 gearing grows as N², which is the problem series elasticity
mitigates from the load side [17].

Stiffness selection is a three-way trade, and the relations are
simple enough to state exactly *[computed from definitions]*:

- **Position stiffness**: under load torque τ, joint deflection is
  τ/k_θ. Softer spring, more sag and more motor travel spent making
  force instead of motion.
- **Force-control bandwidth**: to change force by ΔF, the motor must
  move ΔF/k; softer springs need more motor velocity for the same
  force rate, so large-force bandwidth falls as k falls. The
  resonance of spring against load inertia, f = (1/2π)·√(k_θ/I_load),
  also falls, and the controller must damp that mode.
- **Impact tolerance**: peak force from an impact at given energy
  falls as k falls (energy ½k·x² stored over larger deflection), and
  force resolution from a given deflection-sensor resolution improves
  as k falls.

There is no optimum independent of task; there is a deflection budget.
Valkyrie's designers chose spring stiffness per joint from a fixed
desired spring deflection at peak joint torque [18] — that is the
usable design rule: pick how many degrees of spring wind-up at peak
torque the joint can afford, and k_θ = τ_peak / θ_deflection follows.

### 4.2 Published stiffness values at humanoid scale

- **DLR C-Runner** (human-scale biped, 62 kg): linear springs giving
  joint stiffness of 500 Nm/rad (hip), 700 Nm/rad (knee), and
  500 Nm/rad (ankle), with 200 Nm maximum output torque per joint
  [19]. At 200 Nm the knee spring deflects 0.286 rad ≈ 16.4°
  *[computed]* — a large, deliberate wind-up. A later DLR paper
  reports a different configuration of the same platform (67 kg,
  stiffnesses 451/560/423 Nm/rad, admissible link-side torque still
  200 Nm) [31], so treat the exact rates as configuration-specific;
  the order of magnitude is the durable fact.
- **SERKA** remote knee orthosis: 24 Nm/rad torsional spring, chosen
  compliant enough to absorb Bowden-friction position errors while
  delivering up to 41 N·m [14]. At 41 Nm that is 1.7 rad of deflection
  *[computed]* — an extreme chosen for transparency in a brace, not a
  model for a load-bearing knee.
- **Valkyrie**: rotary and linear SEAs throughout arms, legs, and
  torso, stiffness set by fixed deflection at peak torque [18];
  per-joint spring rates were not extracted from the source opened
  (gap G7). Its impedance-control experiments rendered virtual joint
  stiffnesses of 50–100 Nm/rad in the arm [18] — rendered stiffness,
  not spring stiffness, and the distinction matters.
- **Roboy MyoMuscle/MyoBrick**: spring in series per tendon with
  deflection sensing, 500 N and 100–300 N force classes [21]; spring
  rates not stated in the source opened (gap G7).

### 4.3 Cable compliance vs added spring, and where the spring sits

The cable's own stiffness, from §5: the knee tendon at peak load
stretches ~4.2 mm over 0.6 m, i.e. k ≈ 1,035 N/mm, equivalent at a
46 mm moment arm to k_θ = k·r² ≈ 2,190 Nm/rad *[computed]*. That is
3–4× stiffer than C-Runner's knee spring [19]. Two conclusions:
cable stretch is a position-error term to compensate (joint encoder
on the load side, or tension-based correction per
[tendon-force-sensing.md](tendon-force-sensing.md)), and if SEA
behaviour is wanted at C-Runner softness, a discrete spring must
provide most of the compliance. Where it sits: at the motor end it is
serviceable, keeps distal mass down, and its deflection measures
motor-side tension (before routing friction); at the joint end it
measures true joint torque and protects the joint structure, at the
cost of distal mass and packaging. SERKA puts the spring at the
joint, with the Bowden cable driving its deflection [14]; Roboy puts
it inside the proximal muscle unit [21]. For a tendon body with
friction between motor and joint, joint-end placement measures what
the joint actually receives; motor-end placement measures what the
motor sent. The sensing note's placement analysis applies unchanged.

### 4.4 Antagonistic pairs and co-contraction

A tendon pulls only, so bidirectional joints need antagonistic pairs
(or a spring return, with the limits the hand note describes).
With a spring in each tendon, co-contracting the pair — raising both
tensions together — raises joint stiffness without net torque, within
the force limits: DLR's workspace analysis shows achievable torque
and stiffness trade against each other under tendon force caps [24],
and ECCEROBOT's puller-follower scheme is the control-side version,
keeping the follower tendon taut to prevent slack [23]. The costs are
doubled routing and friction (§2), constant pretension load driving
creep (§1.2) and bearing loads, and energy spent fighting oneself.
Co-contraction is a stiffness *modulation* tool around a spring-chosen
baseline, not a substitute for choosing the spring.

### 4.5 The alternative pole: quasi-direct drive

Quasi-direct-drive (QDD) / proprioceptive actuation takes the
opposite route to the same goals: a large-gap-radius motor with a
low gear ratio (MIT Cheetah implementation: 5.8:1 single-stage
planetary) keeps reflected inertia and friction low enough that motor
current estimates output force and impacts backdrive the motor instead
of breaking gear teeth [25]. MIT's design method trades motor size
against gear ratio explicitly: output torque scales with gap radius
squared while mass scales with gap radius, so maximising gap radius
and minimising ratio optimises torque density and backdrivability
together [25]. QDD puts the actuator back on the joint, accepting
distal mass (§3.1) in exchange for no tendon friction, no stretch, no
creep, and current-based torque sensing. For Xynthetix the honest
framing is per-joint: joints where distal mass is cheap and force
fidelity matters (ankle, wrist) are QDD candidates; joints where the
motor would be a large fraction of segment mass, or where the
anatomical form factor forbids a joint-sized motor, are tendon
candidates. A body can, and probably should, mix both.

## 5. Worked sizing at two scales

Assumptions are stated with each number. Safety factor (SF) means
spliced/catalogue-minimum breaking strength divided by peak distal
tendon tension, before routing friction; motor-side tension is then
computed separately. Termination derating beyond the spliced figures
is not double-counted (§1.5); wire rope is derated for swage
efficiency where noted.

### 5.1 Elbow tendon (~tens of Nm)

Assumptions: peak elbow torque 40 Nm *[assumed]*, tendon moment arm
40 mm *[assumed]*, route length 0.35 m (motor in upper arm/shoulder
region to forearm anchor) *[assumed]*, total sliding wrap 180° worst
case *[assumed]*.

Distal tension: T = τ/r = 40 / 0.040 = **1,000 N** *[computed]*.
Excursion for 120° elbow travel: 0.040 × 2.094 = 84 mm *[computed]*.

| Cable | Size | Breaking (spliced/min) | SF at 1,000 N | Mass/m |
|---|---|---:|---:|---:|
| UHMWPE braid [1] | 2.5 mm | 650 kg = 6,374 N | 6.4 | 4.5 g |
| Vectran braid [8] | 2 mm | 310 kg = 3,040 N | 3.0 | 3 g |
| Vectran braid [8] | 3 mm | 1,000 kg = 9,807 N | 9.8 | 7 g |
| Aramid braid [9] | 3 mm | 560 daN = 5,600 N | 5.6 | not listed |
| Stainless 7×19 [5] | 2.38 mm | 920 lbf = 4,092 N | 4.1 (3.7 after 90% swage) | ~20 g *[computed]* |

Steel mass *[computed]*: gross area π·(2.38/2)² = 4.45 mm², fill
factor 0.57 [4], stainless density 7.9 g/cm³ *[assumed]* → 4.45 × 0.57 × 7.9
≈ 20 g/m. Conversions use 1 kg = 9.807 N, 1 lbf = 4.448 N, 1 daN =
10 N *[computed]*.

Stretch at 1,000 N over 0.35 m, and joint-angle equivalent at
r = 40 mm *[computed]*:

- UHMWPE 2.5 mm: load fraction 1,000/6,374 = 15.7% of break;
  interpolating Samson's elongation points (0.46% at 10%, 0.70% at
  20% [1]) gives ≈0.60%, so Δ ≈ 2.1 mm, angle ≈ 2.1/40 = 0.052 rad
  ≈ **3.0°**.
- Vectran 3 mm: fibre-modulus floor estimate — E = 75 GPa [7],
  assumed fill 0.6, A = π·1.5² × 0.6 = 4.24 mm², Δ = 1,000 × 350 /
  (75,000 × 4.24) ≈ 1.1 mm ≈ **1.6°**. Finished-rope effective
  modulus is lower than fibre modulus, so treat as a floor.
- Stainless 7×19 2.38 mm: Δ = W·L/(E·A) with E = 47.5 kN/mm²
  (assumption, §1.3) and gross A = 4.45 mm² → 1,000 × 350 /
  (47,500 × 4.45) ≈ 1.7 mm ≈ **2.4°**, plus constructional bedding
  of order 0.25% × 350 ≈ 0.9 mm before proof-loading [6].

Pulley diameter from D/d *[computed]*: UHMWPE 2.5 mm at D/d = 8–15
[11][13] → 20–38 mm; Vectran 3 mm at 10–20 [11] → 30–60 mm; aramid
3 mm at 15–30 [11] → 45–90 mm; steel 7×19 2.38 mm at desirable
24–25 [12] → 57–60 mm. All fit an elbow; aramid and steel are the
packaging-expensive options.

Motor-side force after friction *[computed]*: at μ = 0.055 and 180°
wrap, 1,000 × 1.19 = 1,189 N; at μ = 0.10 and 270°, 1,000 × 1.60 =
1,602 N. The motor, spool, and proximal anchor must be sized for the
motor-side figure; the distal anchor and joint structure for 1,000 N
plus antagonist pretension.

### 5.2 Knee-extensor tendon (4,348 N reference peak)

From [knee-extensor-problem.md](knee-extensor-problem.md): 200 Nm at
46 mm moment arm = 4,348 N, excursion 96 mm over 0–120°. Assumptions
added here: route length 0.60 m (pelvis/proximal-thigh motor to shank
anchor) *[assumed]*, total sliding wrap 180° *[assumed]*.

| Cable | Size | Breaking (spliced/min) | SF at 4,348 N | Peak load fraction | Mass/m |
|---|---|---:|---:|---:|---:|
| UHMWPE braid [1] | 4 mm | 1,600 kg = 15,691 N | 3.6 | 27.7% | 11 g |
| UHMWPE braid [1] | 5 mm | 2,200 kg = 21,575 N | 5.0 | 20.2% | 15 g |
| Vectran braid [8] | 4 mm | 1,900 kg = 18,633 N | 4.3 | 23.3% | 13 g |
| Aramid braid [9] | 6 mm | 2,000 daN = 20,000 N | 4.6 | 21.7% | not listed |
| Stainless 7×19 [4] | 4.76 mm | 3,700 lbf = 16,458 N | 3.8 (3.4 after swage) | 26.4% | ~80 g *[computed]* |
| Stainless 7×19 [4] | 6.35 mm | 6,400 lbf = 28,469 N | 6.5 (5.9 after swage) | 15.3% | ~143 g *[computed]* |

Steel masses *[computed]* as in §5.1: 4.76 mm → π·2.38² = 17.8 mm²
gross × 0.57 × 7.9 ≈ 80 g/m; 6.35 mm → 31.7 mm² × 0.57 × 7.9 ≈
143 g/m. Over the 0.6 m route the heaviest option is 86 g of cable
*[computed]* — confirming key finding 1.

Stretch at 4,348 N over 0.60 m, angle equivalent at r = 46 mm
*[computed]*:

- UHMWPE 5 mm: load fraction 20.2%, Samson elongation ≈0.70% [1] →
  Δ = 4.2 mm, angle 4.2/46 = 0.091 rad ≈ **5.2°**. This is elastic
  stretch of stabilised rope; constructional growth and creep add
  on top (§1.2, §1.3). At a standing fraction of, say, 25% of peak
  tension (≈1,087 N, 5% of break) *[assumed]*, elastic stretch is
  roughly 0.3% ≈ 1.8 mm *[computed, extrapolated below Samson's 10%
  point — treat as rough]*.
- Vectran 4 mm: fibre-modulus floor — A = π·2² × 0.6 = 7.54 mm²,
  Δ = 4,348 × 600 / (75,000 × 7.54) ≈ 4.6 mm ≈ **5.7°** (floor;
  real rope softer).
- Aramid 6 mm: E = 112 GPa (yarn shortlist), A = π·3² × 0.6 =
  16.96 mm², Δ = 4,348 × 600 / (112,000 × 16.96) ≈ 1.4 mm ≈
  **1.7°** (floor, same caveat; aramid's problem is bending, §1.4,
  not stretch).
- Stainless 7×19 4.76 mm: Δ = 4,348 × 600 / (47,500 × 17.8) ≈
  3.1 mm ≈ **3.9°**, plus bedding-down of order 0.25–0.5% × 600 =
  1.5–3.0 mm before proof-loading [6]. A 1×19 construction at
  E = 10,900 kp/mm² ≈ 107 kN/mm² [6] would stretch ≈1.4 mm
  *[computed]* but demands the largest pulleys (§1.4) and is the
  least flexible construction [5].

Pulley diameter *[computed]*: UHMWPE 5 mm at D/d = 8–15 → 40–75 mm;
Vectran 4 mm at 10–20 → 40–80 mm; aramid 6 mm at 15–30 → 90–180 mm;
steel 7×19 4.76 mm at 24–25 → 114–119 mm (critical minimum 18 →
86 mm [12]). The steel and aramid pulley diameters are large
relative to any knee-sized joint envelope, while UHMWPE and
Vectran leave room for a groove and bearings.
This packaging result, more than any strength figure, is what pushes
the knee tendon toward polymer braid.

Motor-side force *[computed]*: μ = 0.055, 180° → 4,348 × 1.19 ≈
5,167 N; μ = 0.10, 180° → 5,954 N; μ = 0.15, 270° → 8,827 N. Spool
torque at an assumed 25 mm spool radius: 129 Nm, 149 Nm, and 221 Nm
respectively *[computed]* — the routing decision is visible directly
in gearbox size. Note also that motor-side tension, not distal
tension, sets the load fraction in the proximal cable segment for
creep: at μ = 0.10 the proximal segment of the 5 mm UHMWPE tendon
peaks at 5,954/21,575 = 27.6% of break *[computed]*.

Series-elastic check *[computed]*: cable stiffness from the UHMWPE
line is 4,348 N / 4.2 mm ≈ 1,035 N/mm → k_θ ≈ 1,035,000 × 0.046² ≈
2,190 Nm/rad. To reach a C-Runner-like 700 Nm/rad at the knee [19],
total compliance must be 1/700 = 1.43×10⁻³ rad/Nm; the cable provides
1/2,190 = 0.46×10⁻³, so an added spring of k ≈ 1/(1.43−0.46)×10³ ≈
1,030 Nm/rad in series is required. At 200 Nm that spring deflects
11.1° and the cable 5.2°, totalling the 16.4° wind-up computed in
§4.2. Whether a walking knee wants 16° of wind-up at peak torque is
a control and gait question; the transmission can provide it, but
only by adding the spring on purpose.

## 6. Recommendation for Phase 1

**First limb: an arm, not a leg.** Elbow-scale forces (1 kN class)
let every candidate cable work, pulleys fit, and a failure drops a
forearm rather than a body. Concretely:

- **Cable:** 2.5–3 mm UHMWPE braid (SK78-class or better, spliced
  eyes) as the default tendon; one Vectran tendon in the same limb as
  a controlled comparison for creep and stretch. Steel 7×19 reserved
  for short, straight, high-abrasion runs where its pulley can be
  large. Aramid not used in flexing tendons.
- **Routing:** pulleys or polished pins for every turn over ~30°,
  PTFE tube only where geometry forces a sliding bend, total sliding
  wrap budgeted under 180° per tendon and recorded in the design
  note. D/d ≥ 10 for UHMWPE pulleys in Phase 1 (above the 8:1 floor
  [13], inside the supplier range [11]).
- **Placement:** elbow motors in the upper arm, wrist/hand motors in
  the forearm, shoulder motors in the torso — proximal by one segment
  each, not all in the torso, to keep routes short (§3.3).
- **Elasticity:** a discrete series spring per joint at the motor
  end, sized by the fixed-deflection-at-peak rule [18] with an
  initial budget of 5–10° wind-up at peak torque *[assumed starting
  point]*, deflection sensed for tension estimation; antagonistic
  pairs with modest pretension for slack control, co-contraction
  available but not baseline.
- **Discipline:** proof-load and pre-stretch every tendon before
  calibration; re-tensioning adjustment at every spool; standing
  load fraction kept near or below 10% of breaking strength on any
  UHMWPE tendon that holds posture; tendon temperature kept away
  from motor housings (§1.6).

For the leg, when it comes: 5 mm UHMWPE or 4 mm Vectran knee tendon
per §5.2, pulley D/d ≥ 10, motor in pelvis/proximal thigh, series
spring sized after gait simulation says how much wind-up the knee
can use — and a standing-creep test (E4) passed before the body is
trusted to stand unattended.

### Gaps — unverified in this pass

- **G1.** Bend-fatigue cycle life at robot D/d (8–25) and load
  fractions (10–30%) for the exact catalogue cables. Guidance ratios
  exist [11][12][13]; life curves do not, in sources opened.
- **G2.** Vectran creep rate with stated load, temperature, and time.
  Only qualitative claims found [7][8].
- **G3.** Measured friction coefficients for UHMWPE-over-polymer-groove,
  coated wire rope in PTFE guide, and per-pulley efficiency at robot
  scale. Available measurements are Spectra–Teflon, steel–steel
  [14], and one cable-conduit pair [15].
- **G4.** Whole-transmission efficiency of a complete tendon limb
  (motor torque to joint torque) in any published system.
- **G5.** Per-metre prices and small-lot availability terms for the
  catalogue cables at 2–6 mm.
- **G6.** Actuator masses/placement for ECCEROBOT/Myon (primary
  source), Nadia/Apptronik, and electric Atlas — not stated in
  sources opened; omitted rather than estimated.
- **G7.** Per-joint SEA spring rates for Valkyrie and Roboy muscle
  units; design rule and rendered stiffness found [18][21], rates
  not.
- **G8.** The 7×19 steel construction modulus used in §5 (47.5
  kN/mm², via the hand note's catalogue) needs verification against
  the actual cable bought; Certex's table covers 1×7/1×19 but not
  7×19 [6].
- **G9.** Abrasion/wear rates for coated UHMWPE and Vectran against
  pulley grooves and guide edges; all claims found are qualitative.

### Bench experiments (cheap, decisive)

- **E1. Termination proof and break.** Splice five eyes in the Phase 1
  cable, proof-load to 2× peak working tension, break two. Decides:
  whether splice workmanship in-house reaches the 90% assumption
  [10].
- **E2. Bend-fatigue rig.** One pulley, D/d = 8, 12, and 20 in turn,
  cable cycled at 20% of break over ±90° wrap, count cycles to
  visible damage and residual strength. Decides G1 and the Phase 1
  D/d floor.
- **E3. Routing friction loop.** Tension sensors both ends of a
  representative route (pulley version vs PTFE-tube version, dry vs
  silicone-lubricated), sweep wrap angle 0–360°, fit μ and hysteresis
  width. Decides G3 and whether lubricant earns its place.
- **E4. Standing creep.** Knee-size tendon held at standing fraction
  (10% and 20% of break) at room and 40 °C, length logged for 30
  days. Decides UHMWPE diameter/grade vs Vectran for posture-holding
  tendons, and tests G2 comparatively.
- **E5. Stretch calibration.** Load–extension curve of the finished,
  terminated, routed tendon vs catalogue elastic figures [1];
  quantify constructional growth over the first 500 cycles and the
  re-tensioning interval it implies.
- **E6. Series-spring step response.** Joint rig with interchangeable
  springs (k_θ spanning 200–2,000 Nm/rad at elbow scale), measure
  force bandwidth, impact peak force, and position sag. Decides the
  wind-up budget in §6 with data instead of preference.

## Sources

1. Samson, AmSteel-Blue product specifications (12-strand Dyneema
   braid; spliced strengths, weights, elastic elongation).
   https://treetools.co.nz/__media_downloads/00-downloads/S/Samson/AMSTEEL%C2%AEBLUE%20utility.pdf?downloadable=1%3Fdownloadable%3D1
2. DSM Dyneema, "Creep resistance of UHMWPE fiber from DSM Dyneema"
   (2016; modelled creep rates at 20% of break, 16 °C).
   https://assets.ctfassets.net/q6qgec8ud5tq/4hCqCUsi6e5gWFrwI4xdQw/aa88a51b02354587689af131b6cbbb67/CIS_YA104_Creep_Resistance_of_UHMPE_fiber_from_DSM_Dyneema.pdf
3. DSM Dyneema fibre fact sheet (strength, modulus, melting range,
   temperature limits, creep at 30 °C / 300 MPa).
   https://www.vanwalt.com/pdf/fact-sheets/Dyneema-Comprehensive-factsheet-UHMWPE.pdf
4. Wesco Industries, 7×7 & 7×19 class stainless wire rope catalogue
   table (minimum strengths, fill factors).
   https://wescovan.com/sites/default/files/uploaded-image/stainless_wire_ropes_.pdf
5. Sava Cable, wire rope product listings (1×7 / 7×7 / 7×19 / 1×19
   breaking strengths by diameter; nylon/FEP-coated variants).
   https://www.savacable.com/products?breaking_strength_minimum_lb=187%2C193&cable_diameter_nominal_in=188%2C202
6. Certex Finland, steel wire ropes — technical description
   (constructional extension table, E-module by construction,
   Δ = W·L/(E·A) on circumscribed area).
   https://www.certex.fi/en/technical-info/steel-wire-rope/technical-description
7. Kuraray, Vectran liquid crystal polymer fibre brochure (HT/UM
   strength, modulus, density, thermal properties).
   https://www.kuraray.com/content/dam/kuraray/europe/de/products/vectran/brochures/vectran_product_brochure.pdf
8. Yale Cordage, Vectrus single-braid Vectran rope (spliced/unspliced
   strengths and weights by diameter, melting point, creep claim).
   https://www.yalecordage.com/product/vectrus/
9. Kanirope, aramid ropes (Twaron braid breaking loads by diameter,
   knot strength, minimum bending radius guidance).
   https://www.kanirope.com/shop/aramid-ropes
10. Marlow Ropes, "Rope strength and how to retain it" (knot vs splice
    retained-strength guidance by fibre class).
    https://www.marlowropes.com/news/rope-strength-and-how-retain-it/
11. Rocket-Fibers, "D/d ratio in cordage" (supplier starting-point
    minimum D/d by fibre type).
    https://www.rocket-fibers.com/blogs/fiber-resources/understanding-the-d-d-ratio-in-cordage-applications
12. Tyler Madison, "Why wire rope assemblies fail" (industry pulley
    D/d tables for 7×19/7×7, termination holding strengths).
    https://www.tylermadison.com/why-wire-rope-assemblies-fail/
13. Lift-It Manufacturing, Samson rope information sheet (sheave
    diameter 8× braided / 10× twisted, groove and pin guidance).
    https://www.lift-it.com/info-rope-use-inspection
14. Sulzer et al., "A highly backdrivable, lightweight knee actuator
    for investigating gait in stroke," IEEE Trans. Robot. 2009
    (SERKA; Spectra–Teflon μ = 0.055, steel–steel μ = 0.15 via
    Carlson et al.; 24 Nm/rad spring; Bowden design lessons).
    https://pmc.ncbi.nlm.nih.gov/articles/PMC3342704/
15. Agrawal, Peine & Yao, "Modeling of transmission characteristics
    across a cable-conduit system," IEEE Trans. Robot. 26(5), 2010,
    DOI 10.1109/TRO.2010.2064014
    (measured μ = 0.147; cable/conduit stiffness values. Full text
    not opened in this pass — values as indexed from the paper;
    treat as provisional until read directly.)
    https://silo.tips/download/914-ieee-transactions-on-robotics-vol-26-no-5-october-2010
16. "Investigation to enhance the actuation force transmission of
    cable-driven continuum manipulators," ASPEN 2022 (Bowden tether
    efficiency: sheath +23%, cable +18%, lubricant +2%).
    https://rpsonline.com.sg/proceedings/aspen2022/pdf/OR-02-0208.pdf
17. Pratt & Williamson, "Series elastic actuators," IROS 1995
    (trade-offs, force-as-deflection, reflected inertia N²).
    https://fab.cba.mit.edu/classes/865.15/people/rebecca.kleinberger/assets/papers/SEA_Pratt.pdf
18. Paine et al., "Actuator control for the NASA-JSC Valkyrie humanoid
    robot," J. Field Robot. (SEA stiffness by fixed deflection at
    peak torque; rendered impedance values).
    http://sites.utexas.edu/hcrl/files/2016/01/jfr-valkyrie-actuator-control-final.pdf
19. "Dynamic bipedal walking by controlling only the equilibrium of
    intrinsic elasticities" (DLR C-Runner: 62 kg, joint stiffness
    500/700/500 Nm/rad, 200 Nm max torque).
    https://www.academia.edu/170246462/Dynamic_bipedal_walking_by_controlling_only_the_equilibrium_of_intrinsic_elasticities
20. Maxon / Automate, "Kenshiro: strong robot with 160 muscles"
    (1.58 m, 50 kg, 160 muscles, 93 motors, heat constraint).
    https://www.automate.org/robotics/tech-papers/kenshiro-strong-robot-with-160-muscles
21. Roboy project, "Core" technology page (torso housing 18 × 500 N
    motor units, MyoMuscle/MyoBrick series springs, ~80 kg body).
    https://roboy.org/core/
22. Christoph et al., "ORCA: an open-source, reliable, cost-effective,
    anthropomorphic robotic hand," IROS 2025 / arXiv:2504.04259
    (forearm motors, antagonistic tendons, pins/Teflon routing,
    ratchet re-tensioning, durability cycles).
    https://arxiv.org/html/2504.04259v1
23. "Modeling and control of a compliantly engineered anthropomimetic
    robot in contact tasks," ASME IDETC 2011 (ECCEROBOT antagonistic
    tendon drives, springs in tendons, puller-follower control).
    http://eccerobot.org/files/ASME 2011 - MODELING AND CONTROL OF A COMPLIANTLY ENGINEERED ANTHROPOMIMETIC ROBOT IN CONTACT TASKS.pdf
24. Chalon, Wimböck & Hirzinger, "Torque and stiffness workspace
    analysis for flexible tendon driven mechanisms," ICRA 2010
    (DLR Hand Arm System; stiffness by tendon pre-tension,
    torque/stiffness workspace coupling under tendon force limits).
    https://elib.dlr.de/id/eprint/68198/contents
25. MIT Biomimetic Robotics Lab, "Optimal actuator design"
    (proprioceptive / quasi-direct-drive method, gap-radius scaling,
    5.8:1 Cheetah implementation).
    https://biomimetics.mit.edu/research/1a9ba04b-d200-4743-b8fc-bf231f3231f0/
26. Shadow Dexterous Hand specifications as published by a
    reseller (20 forearm motors, tendon drive, 40 tendon load
    sensors, 4.3 kg hand + forearm).
    https://www.robotsusa.com/Shadow-DH-Dexterous-Hand.htm
27. Fictiv, "Teflon PTFE coefficient of friction" (PTFE-on-steel
    static μ tabulations).
    https://www.fictiv.com/articles/teflon-polytetrafluoroethylene-ptfe-and-the-coefficient-of-friction
28. Asano et al., "Sensor-driver integrated muscle module with
    high-tension measurability and flexibility for tendon-driven
    robots," IROS 2015 (Kenshiro component counts, routing and
    maintenance problems).
    http://www.cs.cmu.edu/~cga/c/0572.pdf
29. Grebenstein, Chalon, Hirzinger & Siegwart, "Antagonistically
    driven finger design for the anthropomorphic DLR Hand Arm
    System," IEEE-RAS Humanoids 2010 (30 N fingertip force in
    stretched configuration; routing to minimise friction and wear.
    Verified at abstract level in this pass, not full text.)
    https://www.academia.edu/16772518/Antagonistically_Driven_Finger_Design_for_the_Anthropomorphic_DLR_Hand_Arm_System
30. Hercules Crane and Lifting Supplies, "Choosing the right wire
    rope end termination" (termination efficiencies: swaged sockets
    90–100%, Flemish eye 90–95%+, clips 80%).
    https://www.herculeslifting.com/blogs/news/choosing-the-right-wire-rope-end-termination-a-comprehensive-guide-for-industrial-lifting
31. Werner, Turlej & Ott, "Generation of locomotion trajectories
    for series elastic and viscoelastic bipedal robots" (DLR
    C-Runner alternate configuration: 67 kg, spring stiffnesses
    451/560/423 Nm/rad hip/knee/ankle, 200 Nm admissible link-side
    torque).
    https://elib.dlr.de/116952/1/main.pdf
