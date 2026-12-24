# Evaporative Skin & the Hot Room: Sweating Without a Damp Body

**Status:** research note, 2026-12-24. Workstream: Skin, power &
thermal (see `docs/research-queue.md`). This closes the evaporative-
skin / hot-climate open question left in §5 of
`docs/power-thermal-budget.md`. Every externally sourced number
carries a citation; everything else is labelled **estimate** and the
arithmetic is shown.

**Verdict in one paragraph.** Sweating is not a whole-skin feature
for a warm touch body; it is a small, hidden, gated heat-rejection
subsystem that only earns its mass on hot days. The water bill is
modest — rejecting an extra 100 W costs 0.15 kg/h — and the heat
flux needed is one to two orders of magnitude below what robot
perspiration demos have already shown locally. The hard parts are
not flux or water supply. They are (1) keeping the touch surface
dry while a wet surface nearby does the evaporating, (2) gating the
system so it does not sweat away its reservoir in a cool room,
(3) humidity, which can quietly take the whole mechanism away, and
(4) hygiene: a warm, stagnant, body-temperature water network is
exactly the kind of system public-health guidance warns about.
Design for those four and a 1–2 L reservoir covers the hot-room
gap in the reference budget; design a damp skin and all four fail
at once.

---

## 1. The gap this has to fill

The reference body in `docs/power-thermal-budget.md` (75 kg,
1.75 m, ~1.9 m² of surface, skin held at or below ~37 °C for touch,
combined surface coefficient h ≈ 7.8 W/(m²·K) in still air) can
reject passively, by dry convection + radiation alone:

| Room | Passive rejection at 37 °C skin (estimate) |
|---|---|
| 21 °C | 7.8 × 1.9 × 16 ≈ 237 W |
| 27 °C | ≈ 148 W |
| 30 °C | ≈ 104 W |
| 32 °C | ≈ 74 W |
| 35 °C | ≈ 30 W |

Against that, the same note's worked indoor budget draws ≈235 W
average, and essentially all electrical draw that does not leave
as mechanical work ends up as heat inside the body (estimate; the
note's actuation line is its softest number). So in a 21 °C room
the skin is a radiator with headroom to spare, at 27 °C the body
is already ~87 W short of rejecting its own average heat at touch
temperature, and at 32 °C the shortfall is ~161 W. A harder-work
variant at 350 W of internal heat is short by 202 W even at 27 °C.
Those shortfalls — roughly **50–200 W, only when the room is
warm** — are the entire job description for evaporative cooling.
It does not need to cool the whole body from scratch, and it does
not need to run most of the year. It needs to be a booster that
switches on when dry rejection runs out.

Two consequences follow immediately. First, sizing is forgiving:
even the worst row above is a fraction of what sweating humans
do (see §2). Second, *off* is the normal state, so leakage,
standby evaporation, and a gate that cannot fully close are
first-order design faults, not details.

## 2. The water arithmetic (and a correction)

Direct-calorimetry work on exercising humans uses a latent heat
of vaporisation of sweat at 30 °C of **2,426 J/g** [1]. The
November budget note used 2,257 kJ/kg — the value at water's
boiling point — and so overstated the water cost by about 7%.
At skin temperature the correct planning figure is 2,426 kJ/kg,
which gives, by arithmetic:

| Extra heat rejected evaporatively | Water rate | Water per 8 h |
|---|---|---|
| 50 W | 0.074 kg/h | 0.59 kg |
| 100 W | 0.148 kg/h | 1.19 kg |
| 200 W | 0.297 kg/h | 2.37 kg |
| 450 W (whole hard-work draw) | 0.67 kg/h | 5.3 kg |

One litre of water, fully evaporated, carries away 2,426 kJ
≈ 674 Wh of heat (arithmetic). For scale, human perspiration
rates up to 3.5 L/h correspond to roughly 2.4 kW of cooling
capacity [4] — a human at maximum sweat output rejects about ten
times the reference body's entire average heat load. And in the
Gagnon et al. calorimetry experiments, evaporative requirements
of 131–487 W were sustained by exercising subjects under
conditions permitting full evaporation [1]. Our 50–200 W booster
sits at the gentle end of demonstrated mammalian practice, not
beyond it.

The catch is in that phrase *permitting full evaporation*. Water
that drips, pools in fur, or soaks clothing without evaporating
removes almost none of the latent heat; the arithmetic above
only counts water that actually leaves as vapour. Every design
choice in §5 is about protecting that fraction.

**Reservoir sizing (estimate).** A 1 L reservoir covers ~6.7 h at
100 W of evaporative boost or ~3.4 h at 200 W. A 2 L reservoir
covers a full hot day at the 32 °C shortfall. That is 1–2 kg of
water carried only when the forecast or the room calls for it —
comparable to the mass the budget note assigns to ~10 W of
average draw over an 8 h day (~0.55 kg of battery), and unlike
battery mass it can be left behind, refilled from a tap, or
dumped. The reservoir is not the problem. Keeping it clean is
(§6).

## 3. Flux is not the limit; distribution is

Spread over the whole 1.9 m² surface, 100 W is 53 W/m²
(0.0053 W/cm²). Confined to a quarter of the surface it is
211 W/m²; confined to a tenth, 526 W/m² (0.053 W/cm²). Compare
what has actually been demonstrated:

- Kozuki et al.'s Kengoro, a 1.7 m, 56 kg musculoskeletal
  humanoid with 108 motors, sweats deionised water through a
  laser-sintered porous aluminium skeleton; testing showed the
  method works three times better than air cooling, let the
  robot do push-ups for 11 minutes straight, and a cup of
  deionised water lasted about half a day [3]. Mishra et al.
  cite that skeleton as dissipating ~0.9 W/cm² of heat [4] —
  about **17×** the flux our worst confined case needs, and
  ~170× the whole-surface figure. (A cup ≈ 240 mL over ~12 h
  implies only ~13 W average evaporative rejection, arithmetic
  on stated assumptions: Kengoro's sweat system is a local motor
  cooler, not a whole-body heat rejector, and the two numbers
  should not be conflated.)
- Hochberg et al. wrapped a Dynamixel MX-106 actuator in
  aluminium heat-conduction stripes ending in a hydrophilic
  PET fleece kept wet; under a simulated RoboCup soccer load
  the housing peaked at ~55 °C in the first half and ~63 °C at
  the end of the second, versus hitting the 80 °C limit
  unmodified, and the measured water loss for the whole game
  was 1.23 g against a fleece capacity of 1.34 g — no
  re-wetting needed during play. The modification added 2% to
  actuator weight [2].
- Mishra et al.'s 3D-printed hydrogel fingers (PNIPAm body,
  microporous polyacrylamide cap, ~200 µm pores) open their
  pores above 30 °C and achieved a 600% enhancement in cooling
  rate (39.1 °C/min) and ~107 W/kg of thermoregulatory
  performance, at the cost of a temporary decrease in actuation
  efficiency [4]. Surface temperature fell 21 °C within 30 s
  in their test, and fan wind made cooling roughly six times
  faster [5].
- A 2026 magnetically gated evaporative cooler (flexible thin
  device, microfluidic water replenishment, magnetic membrane
  as vapour gate) reported a 19 °C temperature reduction under
  a nominal heater power density of 3.75 kW/m² (0.375 W/cm²),
  ~600 ms cooling response, and 4.5-fold ON/OFF evaporation
  contrast; on human skin at 27 °C ambient it dropped the
  interface temperature ~4.1 °C [7]. Abstract-level only; the
  full text was not opened for this note.
- A 2026 study embedding phase-change hydrogel channels in a
  humanoid joint motor's stator slots (hydrogel evaporative
  water content 86.7%, sustaining 4.0 MPa compressive stress)
  reported peak winding temperature down 24.5 °C and operating
  time extended 43.1% [10]. Abstract-level only.

Read together: local evaporative fluxes of 0.375–0.9 W/cm² are
published at hot surfaces, and our need is 0.005–0.05 W/cm² at a
~35–37 °C surface. The margin is large, but it is not free
evidence — evaporation rate is driven by the water-vapour
partial-pressure difference between the wet surface and the
room air, not by temperature difference alone [2], and a
37 °C wet panel in a humid 32 °C room has a far weaker driving
gradient than a 70 °C actuator fleece in a lab. The honest
statement is: **area is cheap, gradient is everything.** A
quarter of the body surface given over to wet panels is
plenty of area; whether those panels evaporate fast enough at
touch temperature in humid air is the measurement that decides
the design (§8, E1).

## 4. Humidity: the failure mode with no workaround

ASHRAE's evaporative-cooling chapter is blunt: the wet-bulb
temperature of the entering airstream limits direct evaporative
cooling, and the maximum dry-bulb reduction is the difference
between entering dry- and wet-bulb temperatures [8]. For a wet
panel the same physics applies through the vapour-pressure
gradient [2]: as room humidity rises toward saturation at skin
temperature, evaporation slows toward zero no matter how much
water is supplied. Extra water then does the worst possible
thing — it drips.

This bounds where sweating helps at all:

- **Dry heat** (hot room, low humidity): evaporation is strong,
  the booster covers the §1 shortfall on ~0.15–0.3 kg/h.
- **Humid heat** (hot room, high humidity): the gradient
  collapses, panels stay wet and stop cooling, and the correct
  response is behavioural — reduce actuation load, sit, seek
  moving air — exactly the thermal-management-by-posture layer
  the budget note already lists. A fan helps twice here: it
  thins the saturated boundary layer over the panel (Mishra's
  six-fold fan effect [5] is the extreme form) and it is the
  cheapest watt in the whole system.
- **Cool room**: the gate must be shut. Any standby evaporation
  is pure loss — it spends the reservoir and cools a skin the
  heaters are paying to warm.

A humidity sensor in the control loop is therefore not an
accessory; without one the controller cannot distinguish "panel
dry, add water" from "air saturated, stop adding water," and
those two states need opposite actions.

## 5. Architecture: hidden panels, dry touch skin

Four placements were considered against the constraints above.

**A. Sweat through the touch skin.** Rejected. It makes the
contact surface damp (grip, comfort, and every tactile sensor
under it), it must evaporate through or around fur/clothing —
any layer impeding moisture transfer attenuates evaporative
loss — and it spreads the hygiene problem over the whole body.
Nothing in the demos requires this: Kengoro sweats from its
frame around motors [3], Hochberg from a fleece on the actuator
case [2], Mishra from the dorsal side of a finger [4]. Nobody
published sweats through the surface meant to be touched.

**B. Hidden evaporative panels (recommended).** Zoned wet
panels where a body already tolerates vents: back, scalp under
hair, lateral torso under arm coverage, posterior thigh —
final placement is a morphology decision, but the principle is
that the wet area is not a touch area and not under fur. Each
panel is a wick/fleece layer (Hochberg's hydrophilic PET fleece
is the proven cheap version [2]) fed by capillary or micro-pump
from the reservoir, backed by a vapour-tight layer so water
cannot migrate into the body, and covered by a spacer mesh so
clothing or contact cannot seal it. Heat reaches the panel by
the same coolant loop the budget note proposes for skin
heating, run in reverse: collect actuator/compute waste heat,
deliver it to panels instead of touch zones. One loop, three
jobs — warm the skin in a cool room, feed the panels in a hot
one, idle in between.

**C. Hydrogel buffer at the joints.** Complementary, not
alternative. A hydrogel layer is a water store that evaporates
in place: at the 86.7% evaporative water content reported in
[10], a 1 mm layer over 0.5 m² holds ~0.43 kg of water
(estimate, density assumed ~1 kg/L) — about 2.9 h at 100 W
with no plumbing at all. That suits peak-shaving at hot joints
(the stator-slot result [10] is exactly this), but a buffer
that must be recharged by soaking is a maintenance item, and a
dried-out hydrogel silently stops cooling. Use it where plumbing
cannot go; do not make it the primary rejector.

**D. Porous skeleton.** Kengoro's route [3] is elegant and
structurally integrated, but it commits the frame material and
manufacturing process (laser-sintered aluminium with graded
permeability) to the cooling system. For a programme whose
skeleton is still an open comparison
(`docs/skeleton-materials-comparison.md`), that coupling is
premature. Revisit if a printed-metal frame is ever chosen for
other reasons.

**Gating.** Two published mechanisms, one trap. The trap:
temperature-triggered materials trigger at the wrong temperature
for us. Mishra's pores open above 30 °C [4] and Park et al.'s
homeostatic hydrogel has its transition adjusted to 35.7 °C
[6] — both at or below our 35–37 °C skin service temperature,
so an unmodified autonomic material would sweat continuously
whenever the body is warm, which is always. Autonomic gating
only works if the transition can be retuned above the skin
setpoint (unverified for either material at 38–40 °C; gap G2).
The workable option today is active gating: the magnetically
gated cooler shows 4.5-fold ON/OFF evaporation contrast with a
gate that holds shut without continuous power [7], and a simple
pump/valve per zone achieves the same control with dumber
parts. Either way the control inputs are panel temperature,
room temperature, and room humidity (§4), and the fail-safe
state is closed and dry.

## 6. Hygiene and water management

This is the section that kills naive versions. CDC guidance on
building water systems states that stagnant or standing water
can increase risk for growth and spread of *Legionella* and
other biofilm-associated bacteria, that the *Legionella* growth
range is 25–42 °C, and that stagnant water also leads to low or
undetectable disinfectant levels [9]. A synthetic body's sweat
network sits at 30–37 °C by design — squarely inside that range
— with long stagnant periods (every cool day) and a large wet
surface area. The building guidance does not transfer as
regulation, but the microbiology does not care that the plumbing
is body-shaped. Design rules that follow (our synthesis, not
quoted requirements):

- **No aerosol, ever.** Evaporate from a wet surface; never
  spray or mist. The exposure route in the guidance is
  breathing small water droplets [9]; a wick panel does not
  produce them, a spray nozzle does.
- **Drainable and dryable.** The whole network must empty by
  gravity or purge and dry out between hot spells. A system
  that can be left dry is a system that is not incubating.
- **Replaceable wet parts.** Wick/fleece panels and any
  hydrogel buffers are consumables with a service interval,
  like filters — cheap, swapped, not cleaned in place.
- **Small, sealed, dated reservoir.** 1–2 L, filled fresh,
  emptied when the hot spell ends. Deionised water is what
  Kengoro uses [3]; whether mineral scale or disinfectant
  residual matters more at our scale is unverified (gap G4) —
  but "whatever came out of the tap, left for a month" is the
  one option the guidance rules out.
- **No dead legs.** Every branch either flows when its zone is
  on or drains when it is off. This is a routing constraint on
  the panel layout, decided on paper, not discovered in service.

None of this is exotic — it is the water-management discipline
of a humidifier or a CPAP reservoir, applied to a body. But it
must be designed in; it cannot be retrofitted onto a sealed
whole-skin sweat layer, which is another reason §5A fails.

## 7. What this changes in the existing notes

- `docs/power-thermal-budget.md` §3.3: the evaporative figure
  should read 2,426 kJ/kg at skin temperature, so 100 W costs
  ~0.15 kg/h, not 0.16. The conclusion there (sweating capacity
  grows as the room approaches skin temperature) survives, with
  the humidity bound of §4 now attached: it grows with
  temperature only while the air can still take vapour.
- The budget's §5 open question on evaporative skin is answered
  as: reservoir 1–2 L, hidden panels, gated, drainable — and
  damp-to-touch is rejected as a design, not left as a taste
  question.
- Hot-climate operation remains a first-class case, but the
  design point is now explicit: cover a 50–200 W shortfall at
  27–32 °C room temperature in dry-to-moderate humidity, and
  degrade to load-shedding behaviour in humid heat rather than
  pretending evaporation will save the day.

## 8. Gaps and cheap bench experiments

- **G1.** No published evaporation rate for a wet panel held at
  35–37 °C in still, humid room air. All flux demos [3][4][7]
  are at hotter surfaces or unspecified humidity.
- **G2.** Whether PNIPAm-class transitions can be retuned to
  38–40 °C with useful pore contrast is unverified; published
  points are 30 °C [4] and 35.7 °C [6].
- **G3.** Wick/fleece evaporation and dry-out behaviour over
  hundreds of wet/dry cycles, and after contact with skin
  oils/dust, is unmeasured in every source read. Hochberg's
  fleece data is a single game [2].
- **G4.** Water specification (deionised vs tap vs disinfected)
  vs scale, biofilm, and wick life at 1–2 L scale: no source
  found. CDC guidance [9] bounds the risk, not the recipe.
- **G5.** Pump/valve power and standby leakage for a zoned
  panel network at 0.15–0.3 kg/h total flow: unmeasured; the
  budget note's 10 W pumps+fans line is an estimate this
  system must fit inside.
- **G6.** The 2026 gated-cooler [7] and joint-hydrogel [10]
  results are abstract-level here; full texts may qualify the
  headline numbers.

Experiments, cheapest first:

- **E1.** One 0.1 m² fleece panel on a heated plate at 36 °C,
  room 30 °C, humidity swept 30/50/70% RH, still air then fan:
  mass loss vs time gives the real W/m² at touch temperature.
  Settles G1 and sizes the panel area honestly.
- **E2.** Same panel under a fur/cover sample and under a
  spacer mesh: quantify how much cover strangles evaporation.
  Decides panel placement rules.
- **E3.** Gate test: pump/valve zone cycled on/off, measure
  standby mass loss over 24 h closed. The off state must be
  ~zero or §1's economics break.
- **E4.** Wet/dry cycling: 100 cycles of 8 h wet / 16 h dry,
  evaporation rate and visible biofilm/scale tracked, tap vs
  deionised water. First data on G3/G4.
- **E5.** Drain-and-dry drill: time and residual mass after
  purge from a two-zone mock network with a deliberate dead
  leg vs without. Verifies §6 is buildable, not just writable.

## Sources

1. Gagnon, Jay & Kenny 2013, evaporative requirement and
   whole-body sweat rate (latent heat 2,426 J/g at 30 °C;
   E_req 131–487 W): https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3690695/
2. Hochberg, Dietsche & Dorer 2013, evaporative cooling of
   humanoid actuators (fleece panel, 55/63 °C vs 80 °C limit,
   1.23 g per game, +2% weight):
   https://www.ais.uni-bonn.de/humanoidsoccer/ws13/papers/HSR13_Hochberg.pdf
3. IEEE Spectrum 2016, Kengoro sweating through porous
   aluminium skeleton (108 motors, 3× air cooling, cup of
   deionised water ~half a day, 11 min push-ups):
   https://spectrum.ieee.org/this-robot-can-do-more-pushups-because-it-sweats
4. Mishra et al. 2020, autonomic perspiration in 3D-printed
   hydrogel actuators (pores >30 °C, 39.1 °C/min, ~107 W/kg,
   Kozuki ~0.9 W/cm², human 3.5 L/h ≈ 2.4 kW):
   https://par.nsf.gov/biblio/10148494-autonomic-perspiration-printed-hydrogel-actuators
   and full text: https://ten15am.org/autonomic-perspiration-in-3d-printed-hydrogel-actuators/
5. Cornell Chronicle 2020, sweating robot muscle (21 °C in
   30 s, ~6× faster with fan, water replenishment need):
   https://news.cornell.edu/stories/2020/01/researchers-create-3d-printed-sweating-robot-muscle
6. Park et al. 2023, bidirectional thermo-regulating hydrogel
   (transition adjusted to 35.7 °C, porous evaporative layer):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC10220006/
7. Magnetically gated evaporative cooler, ACS Applied
   Materials & Interfaces 2026 (3.75 kW/m² heater, 19 °C drop,
   4.5× ON/OFF, microfluidic replenishment; abstract only):
   https://pubs.acs.org/aamick/article-abstract/doi/10.1021/acsami.6c18686/5492108/Leaf-Inspired-Magnetically-Gated-Evaporative?redirectedFrom=fulltext
8. ASHRAE Handbook ch. 53, evaporative cooling (wet-bulb limit):
   https://handbook.ashrae.org/handbooks/A23/SI/A23_Ch53/a23_ch53_si.aspx
9. CDC, reopening buildings guidance — Legionella (stagnant
   water, 25–42 °C growth range, disinfectant loss, aerosol
   exposure): https://www.cdc.gov/control-legionella/php/guidance/building-water-system.html?CDC_AA_refVal=https%3A%2F%2Fwww.cdc.gov%2Fcoronavirus%2F2019-ncov%2Fphp%2Fbuilding-water-system.html
10. Li et al. 2026, hydrogel evaporative cooling of humanoid
    joint motors (86.7% water content, 4.0 MPa, −24.5 °C peak,
    +43.1% operating time; abstract only):
    https://www.sciencedirect.com/science/article/pii/S1359431126014195?ref=cra_js_challenge&fr=rjs
