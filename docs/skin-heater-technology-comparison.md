# Skin Heater Technology Comparison

**Status:** research note, 2026-12-10. Workstream: Skin, power &
thermal. This answers the open question left in §5 of
`docs/power-thermal-budget.md` — carbon film vs etched foil vs
conductive textile, in W/cm² and failure behaviour — and turns it
into a zoned heater design with a safety case. Externally sourced
numbers carry citations; everything else is labelled **estimate**
with the arithmetic shown.

**Headline:** a warm body needs an unusually *low* power density.
The reference body of the budget note (1.9 m², 36 °C skin, 21 °C
room) loses ≈222 W bare and ≈101 W under 1 clo of cover, i.e.
**117 W/m² bare and 53 W/m² covered — 0.012 and 0.005 W/cm²**
(arithmetic from the budget note). The gentlest catalogue silicone
heater is rated 0.39 W/cm² [1], roughly **33× the bare-skin need
and 74× the covered need**. Skin heating is therefore not a
"buy a heater" problem; it is a "build a very weak, very even,
very well supervised resistor" problem. Every technology below is
judged against that, not against its headline wattage.

---

## 1. The design point

| Case (21 °C room, 36 °C skin) | Total | W/m² | W/cm² |
|---|---|---|---|
| Bare skin | 222 W | 117 | 0.0117 |
| 1 clo cover (fur/clothing) | 101 W | 53 | 0.0053 |
| 2 clo cover | 65 W | 34 | 0.0034 |

Totals from `docs/power-thermal-budget.md` §1.2; densities are
division by 1.9 m² (**estimate**). Installed capacity should sit
above the bare figure for cold rooms and warm-up, but not far
above: §5 shows why every extra installed W/m² is fault energy
that supervision has to catch. This note uses **150 W/m²
installed** (285 W over the whole body) as the worked design
point — about 1.3× the bare steady need, 2.8× the covered need,
leaving the controller, not the element, to decide how much of it
is ever used (**estimate**, argued in §5–§6).

### 1.1 Where the element sits, and what the gradient costs

Unfilled silicone rubber has a thermal conductivity around
0.2–0.27 W/(m·K) [2][3]. For a heater under a skin layer of
thickness *t* delivering flux *q″*, the element runs hotter than
the touch surface by ΔT = q″·t/k. At k = 0.2 W/(m·K)
(**estimate**):

| Flux | 2 mm skin | 3 mm skin | 5 mm skin |
|---|---|---|---|
| 53 W/m² (covered) | 0.5 K | 0.8 K | 1.3 K |
| 117 W/m² (bare) | 1.2 K | 1.8 K | 2.9 K |
| 150 W/m² (full installed) | 1.5 K | 2.3 K | 3.8 K |

Two consequences. First, a temperature sensor bonded to the
heater reads the touch surface within ~1–2 K at normal fluxes —
close enough to control from, provided the offset is modelled per
zone rather than ignored. Second, thick skin is not a safety
device: even 5 mm buys under 4 K at full power, so it cannot
absorb a stuck-on fault (§5).

### 1.2 Warm-up is slow, and that is a feature to plan around

A 3 mm silicone skin over 1.9 m² masses ≈6.3 kg (1.9 × 0.003 ×
1,100 kg/m³, density from [3]); at a specific heat of
1,700 J/(kg·K) [3] its heat capacity is ≈10.7 kJ/K. Raising it
15 K (21 → 36 °C) takes ≈160 kJ ≈ 44 Wh — about **27 minutes at
100 W net, 13 minutes at 200 W net**, before counting fur,
clothing, or inward losses (**estimate**). A body that is allowed
to go cold cannot be made warm quickly on a sane power budget.
Keep-warm at reduced setpoint, or pre-heat on the dock, is the
operating answer; oversizing the elements to force a fast warm-up
is exactly what §5 argues against.

---

## 2. The safety ceiling comes first

A synthetic skin is a surface people are *meant* to hold against
their own skin for hours, so the relevant limit is the
long-contact burn threshold, not a brief-touch figure.

- Pain perception in adult skin occurs just above 43 °C, and burn
  injury occurs when the basal epidermal layer reaches 44 °C;
  damage rate then rises logarithmically with temperature [4].
- In a controlled 8-hour human study, subtle burn signs appeared
  in 1 of 18 subjects at 43 °C, 4 at 43.5 °C, and 9 at 44 °C; the
  authors conclude probes are safe up to 43 °C for at least 8
  hours in well-perfused skin, with risk above that [5]. The same
  paper notes the FDA limit for oximeter probes was 41 °C [5].
- CENELEC Guide 29 gives burn-threshold curves by material and
  contact period, but its scope explicitly excludes hot
  *functional* surfaces — surfaces deliberately heated as part of
  the product's function [6]. A warm skin is precisely that, so
  the guide is threshold evidence, not a compliance route; there
  is no standard that certifies "this robot may be hugged".

**Design ceiling adopted here (estimate/policy, not a standard):**
normal control at 35–37 °C; software limit 39 °C at the modelled
touch surface; an independent hardware cutoff that removes zone
power before the touch surface can reach 41 °C, accounting for
sensor error and the §1.1 gradient. That keeps a ≥2 K margin
under the 43 °C long-contact threshold [4][5] even in a single
fault. Anyone proposing a higher ceiling has to argue against
[4] and [5], not against this note.

This ceiling immediately disqualifies some catalogue "safety"
features as sole protection:

- One printed-PTC vendor's regulating points are 45, 60, and
  80 °C [7] — the lowest is already 2 K above the 8-hour
  threshold.
- Another vendor states its PTC heaters' highest operating
  temperature is 60–65 °C and that they should not contact skin
  directly [8]. Self-limiting at 60 °C is self-limiting far too
  late for a held surface.
- A laboratory near-body PTC composite self-regulates at ≈36 °C
  at 100–250 mW and 5 V [9] — the right temperature, but a 2026
  materials paper, not a buyable element. It is evidence the
  physics allows a skin-temperature PTC, not a supply chain.

---

## 3. Candidate technologies

### 3.1 Printed PTC ink (carbon-polymer on film)

Resistance rises with temperature, so output falls as the element
warms — intrinsic negative feedback distributed over the whole
sheet, which suppresses hot spots rather than merely detecting
them [7]. One vendor offers sheets to 24″ × 33″ at 0.28 mm thick,
5–800 V AC/DC, resistance tolerance ±20%, maximum watt density
0.4–0.6 W/in² unsecured (0.062–0.093 W/cm²) and up to 5 W/in² on
a heat sink [7]. Another makes custom shapes roughly 4″ × 4″ to
18″ × 18″, typically on a 12–24 V pack, washable to ~45 gentle
cycles [8].

Against our design point: even the unsecured maximum,
0.062 W/cm², is ~5× the bare need and ~12× the covered need, so
a PTC sheet sized for a body zone runs far down its curve or on
a low duty cycle (**estimate**). The ±20% resistance tolerance
[7] means zone power varies ±20% at fixed voltage before the PTC
effect trims it — acceptable only because closed-loop control
absorbs it. The regulating-point problem (§2) is the real limit:
buy the 45 °C grade and it is a useful *second* layer that caps
a runaway zone in the mid-40s, never the only layer.

Failure behaviour: a cut or fold does not create a wire-style hot
spot, per the vendor [7] — plausible for a distributed ink, but
a vendor claim, **unverified** here. Open-circuit damage kills
part or all of a zone (fail-cold). The dangerous failure is
systemic, not local: if the regulating point is the protection,
the whole zone sits above the long-contact threshold by design.

### 3.2 Conductive nonwoven / carbon sheet

A sheet resistor: busbars on opposite edges, resistance set by
sheet resistivity (Ω/sq) and aspect ratio. Two buyable families:

- **EeonTex NW170-PI-20:** polyester/nylon nonwoven, 170 g/m²,
  0.8 mm, surface resistivity tunable 8–105 Ω/sq (20 Ω/sq
  standard grade) [10]. Over 1.9 m² the fabric alone masses
  ≈323 g (**estimate**).
- **Carbon / metal-coated-carbon veils:** areal weights
  4–200 g/m², surface resistance 2–25 Ω/sq for carbon,
  0.15–2.0 Ω/sq for metal-coated grades, sold explicitly for
  resistive heating and de-icing [11].

This is the best electrical match to the design point. A square
zone of 20 Ω/sq fabric on 24 V dissipates 24²/20 = 28.8 W; the
worked zone in §4 needs 11.9 W, so an aspect ratio (electrode
spacing ÷ width) of ≈2.4, or a higher-resistivity grade, lands
exactly on target with no PWM heroics (**estimate**). Sheet
heating is inherently even *if* the busbar contact is even;
contact resistance at a stitched or clamped edge is where this
technology will actually fail, concentrating I²R heating in a
line the temperature sensor may not sit on.

Failure behaviour: a tear narrows the current path and raises
local density in the remaining bridge — the classic sheet-heater
hot spot, and the reason zone current must be monitored, not just
temperature (§6). A fold that brings busbars closer shortens the
path and raises total power. Delamination from the skin creates
an air gap: the element gets hot, the surface stays cool, and a
surface-referenced controller drives harder — sensor placement
on the *element*, with the §1.1 offset modelled, fails safe
against this; sensor on the outer surface does not.

### 3.3 Etched-foil / wire-wound in silicone rubber

The industrial default. Omega's SRMU silicone blankets come in
2.5, 5, and 10 W/in² (0.39, 0.78, 1.55 W/cm²), 120 Vac, element
laminated between fibreglass-reinforced silicone layers,
continuous exposure to 232 °C, dielectric strength >2,000 V [1].
Minco's Thermofoil line is the same idea — etched foil laminated
in flexible insulation, custom shapes, integral sensors
available [12].

Against our design point these are 33–130× overpowered at rating
(**estimate** from §1). Running one at body-skin flux means
~1–3% PWM duty or a much lower voltage, at which point the
element is a fine, durable, well-insulated resistor being used
as a dimmer load. That is legitimate for small, high-value zones
— hands, face, feet — where a custom etched pattern, integral
sensor, and silicone encapsulation are worth more than sheet
goods, and where the zone is small enough that a stuck-on fault
is bounded by a hardware current limit. It is a poor default for
square metres of torso: cost and stiffness scale with area, and
the fibreglass-reinforced laminate does not stretch with skin.

Failure behaviour: etched foil fails open (fail-cold) or, if the
laminate is punctured and moisture enters, corrodes toward open.
Wire-wound variants can short turn-to-turn, shortening the
element and raising power in the remainder. The 232 °C material
rating [1] protects the *heater*, not the person holding it.

### 3.4 Serpentine resistance wire / conductive thread

The DIY route: nichrome or stainless thread sewn or bonded in a
serpentine. Nichrome 80/20 resistivity is 1.09 µΩ·m [13], giving
≈13.6 Ω/m at 0.32 mm diameter and ≈34.7 Ω/m at 0.20 mm
(arithmetic, R = ρL/A). The §4 zone (48.5 Ω at 24 V) needs
≈3.6 m of 0.32 mm wire, a serpentine pitch of ≈22 mm over the
zone; 0.20 mm wire needs ≈1.4 m at ≈57 mm pitch (**estimate**).
Heat leaves a line source and must spread laterally through
silicone whose conductivity is ~0.2 W/(m·K) [2] — at 22–57 mm
pitch the surface will stripe warm/cool unless a spreader layer
is added, which is mass and stiffness spent fixing the element
choice.

The buyable existence proof is the stainless-fibre heating pad:
10 × 5 cm, polyester/stainless fabric in polyimide insulation,
5 V up to 1 A, $7.95 [14]; measured in a build guide at 5.12 V /
0.74 A / 3.79 W reaching 56 °C, hotter in the centre than the
edges [15]. That is 0.076 W/cm² — again ~6× the bare need — and
56 °C from a "wearable heating pad" at its nominal voltage is
the whole argument for §2 in one product.

Failure behaviour: a break opens the zone (fail-cold, good); a
short between adjacent serpentine runs bypasses part of the wire
and overpowers the rest (bad, and likelier exactly where the
body flexes). Sewn thread adds abrasion-through-insulation as a
wear-out mode. Cheapest to prototype, hardest to make even,
and the only option whose hot spots are *designed in* at the
pitch scale.

### 3.5 Laboratory textile heaters (AgNW and kin)

Silver-nanowire cotton reached 50 °C at 0.05 W/cm² with
homogeneous heating, and survived bending/washing examination in
the paper [16]. A kirigami AgNW/polyimide textile heater held
constant resistance to 100% uniaxial / 50% biaxial strain,
reached ~140 °C at 0.125 A, and ran 400 heating cycles [17].
These prove stretchable, even, low-voltage heating exists in the
literature. They do not prove a supply chain, a wash/flex life at
body scale, or a price. Track, do not design around.

---

## 4. Worked zoned design (estimate)

Assumptions stated once: 1.9 m² reference body; 150 W/m²
installed; 24 V heater bus (a separate low-voltage rail, so a
heater fault cannot borrow actuator-bus energy); zones of equal
area for arithmetic clarity — real zones follow anatomy, with
hands/face smaller and torso larger.

| Zones | Area/zone | Power/zone @150 W/m² | R @24 V | I @24 V | R @48 V |
|---|---|---|---|---|---|
| 16 | 0.119 m² | 17.8 W | 32.3 Ω | 0.74 A | 129 Ω |
| **24** | **0.079 m²** | **11.9 W** | **48.5 Ω** | **0.50 A** | **194 Ω** |
| 32 | 0.059 m² | 8.9 W | 64.7 Ω | 0.37 A | 259 Ω |

Total installed 285 W; total current at 24 V if every zone were
full-on, ≈11.9 A — a number the bus, connectors, and per-zone
fusing must survive even though normal operation (53–117 W/m²)
draws 100–222 W (**estimate**). Twenty-four zones is the
suggested starting point: a single stuck zone is 11.9 W into
0.079 m², small enough for a hardware cutoff to bound, and
24 temperature channels is a modest sensing load next to the
tactile system already specified in this repo.

Element choice per zone type (**estimate**/recommendation):

- **Torso, limbs (large, gentle curvature):** conductive
  nonwoven sheet (§3.2), resistivity grade chosen so the zone
  aspect ratio stays near 1–2.5, busbars as wide bonded strips,
  never point contacts.
- **Hands, face, feet (small, complex shape):** custom
  etched-foil in silicone (§3.3) run far below rating, integral
  sensor, hardware current limit per zone.
- **Anywhere:** printed PTC (§3.1) as a *supplementary* limiter
  only if a ≤45 °C regulating grade is used and §6 supervision
  is present regardless.
- **Prototypes only:** serpentine wire/thread (§3.4), to measure
  the thermal stack cheaply before committing to sheet goods.

---

## 5. The fault that sizes the supervision

Fixed power is not safe power, because the same flux that holds
36 °C bare overheats under insulation. With outward thermal
resistance R (0.128 m²·K/W bare, 0.283 at 1 clo, 0.438 at 2 clo,
from the budget note) and a 21 °C room, a stuck-on zone settles
at 21 + q″·R (**estimate**, inward loss neglected — the
conservative direction for surface temperature):

| Stuck flux | Bare | 1 clo | 2 clo (blanket/sitting) |
|---|---|---|---|
| 40 W/m² | 26 °C | 32 °C | 39 °C |
| 53 W/m² (covered-normal) | 28 °C | 36 °C | **44 °C** |
| 117 W/m² (bare-normal) | 36 °C | **54 °C** | **72 °C** |
| 150 W/m² (full installed) | 40 °C | **63 °C** | **87 °C** |

Read the middle rows: even the *normal covered* flux, stuck on
under a blanket, crosses the 44 °C injury point [4]; the normal
bare flux under clothing reaches the mid-50s. There is no fixed
power cap that both warms bare skin in a cool room and is safe
under a blanket — a cap near 40 W/m² is blanket-safe but cannot
hold 36 °C bare (it settles at 26 °C). **Conclusion: temperature
feedback per zone is not a refinement, it is the safety
mechanism, and it needs an independent backstop because the
feedback itself can fail** (sensor detached, MOSFET shorted,
controller hung with outputs latched).

---

## 6. Supervision architecture (recommendation)

Per zone, three layers that fail independently:

1. **Control:** temperature sensor bonded to the element,
   touch-surface temperature modelled with the §1.1 gradient;
   PWM or burst-fire drive (thermal time constants are minutes,
   §1.2, so slow switching is fine and keeps EMI out of the
   tactile readout). Software limit 39 °C modelled surface.
2. **Electrical supervision:** per-zone current sensing. A zone
   drawing current outside its commanded envelope — torn sheet
   narrowing, serpentine short, busbar fault — is cut and
   flagged, catching the §3.2/§3.4 hot-spot modes that a single
   temperature sensor can miss spatially.
3. **Independent thermal cutoff:** a hardware device in series
   with the zone (bimetal thermostat or thermal fuse), set so
   the touch surface cannot reach 41 °C (§2), owing nothing to
   firmware, the bus, or the control sensor. One-shot fuses make
   a fault visible and permanent until serviced; resettable
   bimetals self-recover but can cycle a fault indefinitely —
   for a held surface, prefer one-shot or latching behaviour
   (**estimate**/policy).

Plus two system rules: a total heater-power cap enforced in
hardware (the 285 W installed figure is a fault budget, not an
operating point), and a watchdog that removes heater-bus power
if the controller stops reporting — a hung controller must fail
cold, because §5 shows latched-on is the dangerous direction.

---

## 7. Gaps and cheap bench experiments

- **G1.** No vendor publishes flex-cycle life for conductive
  nonwoven at body-relevant bend radii, nor resistance drift
  after 10⁴–10⁵ flexes. The AgNW work reports 400 cycles [17];
  a body needs orders of magnitude more.
- **G2.** Busbar contact ageing (stitched vs bonded vs clamped)
  on sheet heaters: contact resistance growth is the predicted
  hot-line failure (§3.2) and is unmeasured in every source read.
- **G3.** PTC ink behaviour after a cut/fold is a vendor claim
  [7], unverified; likewise wash life [8] is for garments, not
  for a permanently installed skin layer.
- **G4.** No published surface-uniformity map (ΔT across a zone
  at 50–120 W/m² under 2–3 mm silicone) exists for any candidate
  — the striping estimate in §3.4 is arithmetic, not data.
- **G5.** Whether a ≤41 °C-regulating PTC element can be bought
  or commissioned: the 36 °C result is laboratory [9], the
  lowest catalogue point found is 45 °C [7].

Experiments, cheapest first:

- **E1.** One 0.08 m² nonwoven zone under 3 mm cast silicone:
  map surface ΔT vs flux (30–150 W/m²) with a thermocouple grid;
  verify the §1.1 gradient and measure uniformity. Settles G4
  for the lead candidate.
- **E2.** Same zone, blanket test: stuck-on at 53 and 117 W/m²
  under 2 clo equivalent, log surface temperature vs time;
  verify §5's settling temperatures and the cutoff setpoint.
- **E3.** Flex rig: 10⁴ bends at 50 mm radius on sheet, PTC, and
  serpentine samples; resistance and uniformity before/after.
  First data on G1/G3.
- **E4.** Busbar ageing: thermal-cycle and flex three contact
  methods, four-wire contact resistance weekly. Settles G2.
- **E5.** Sensor-detach fault injection: run E1's zone with the
  control sensor lifted; confirm element-bonded sensing +
  current supervision + cutoff each independently bound the
  surface below 41 °C.

## Sources

1. Omega SRMU silicone rubber heaters (2.5/5/10 W/in², 120 Vac,
   232 °C, >2,000 V dielectric):
   https://www.farnell.com/datasheets/3543278.pdf
2. Silicone thermal conductivity summary (~0.2 W/(m·K) unfilled):
   https://rysilicone.com/silicone-thermal-conductivity/
3. Silicone rubber properties table (0.27 W/(m·K), 1,700 J/(kg·K),
   1,100 kg/m³): https://pmc.ncbi.nlm.nih.gov/articles/PMC10304211/table/polymers-15-02715-t003/
4. Martin & Falder 2017, burn-threshold evidence review (pain
   just above 43 °C; injury at 44 °C basal layer):
   https://pubmed.ncbi.nlm.nih.gov/28536038/
5. Greenhalgh et al. 2004, 8-hour oximeter-probe study (burn
   signs at 43–44 °C; FDA probe limit 41 °C):
   https://pubmed.ncbi.nlm.nih.gov:443/15353932/
6. CENELEC Guide 29:2007, hot-surface burn thresholds; scope
   excludes hot functional surfaces:
   https://Standards.Iteh.ai/catalog/standards/clc/cad196ca-9e93-41c4-ba96-99532b50fc53/clc-guide-29-2007?reviews=true
7. Caliente Termico PTC heaters (45/60/80 °C regulating points,
   0.4–0.6 W/in² unsecured, ±20% tolerance, 24″ × 33″ max):
   https://calientetermico.com/about-ptc-heaters/
8. Butler Technologies printed-heater FAQ (PTC 60–65 °C, no
   direct skin contact, 12–24 V, ~45 washes):
   https://help.butlertechnologies.com/flex-heaters-faq
9. Near-body double-PTC composite, self-regulating ≈36 °C at
   100–250 mW, 5 V (Materials Horizons 2026):
   https://pubs.rsc.org/en/content/articlehtml/2026/mh/d5mh01491c
10. EeonTex NW170-PI-20 datasheet (170 g/m², 0.8 mm, 8–105 Ω/sq
    tunable): https://cdn.sparkfun.com/datasheets/E-Textiles/Materials/eeontex_nw_170_pi_20.pdf
11. James Cropper conductive nonwovens (carbon 2–25 Ω/sq,
    metal-coated 0.15–2.0 Ω/sq, 4–200 g/m², resistive heating):
    https://advancedmaterials.jamescropper.com/product/electrical-conductivity/
12. Minco flexible Thermofoil design guide (etched foil in
    flexible insulation, integral sensors):
    https://thermocense.com/wp-content/uploads/2022/09/Minco_Heater_Design_Guide_revB.pdf
13. Nichrome 80/20 resistivity 1.09 µΩ·m and Ω/m by diameter:
    https://www.dlxalloys.com/en/custom-nichrome-heating-element-wire-diameter-resistance-per-meter-and-coil-options-from-a-manufacturer
14. Adafruit stainless-fibre heating pad, 10 × 5 cm, 5 V/1 A:
    https://www.adafruit.com/product/1481
15. Adafruit heating-pad build guide (5.12 V, 0.74 A, 3.79 W,
    56 °C measured, centre hotter than edges):
    https://learn.adafruit.com/make-it-hot-or-cold/use-hot
16. Doganay et al. 2016, AgNW heatable textiles (50 °C at
    0.05 W/cm²): https://iopscience.iop.org/article/10.1088/0957-4484/27/43/435201
17. Wu et al. 2021, biaxially stretchable AgNW textile heater
    (100%/50% strain, ~140 °C at 0.125 A, 400 cycles):
    https://pubs.acs.org/aamick/article-abstract/13/49/59085/487088/A-Biaxially-Stretchable-and-Self-Sensing-Textile?redirectedFrom=fulltext
