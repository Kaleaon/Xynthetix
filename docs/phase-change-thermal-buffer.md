# Phase-Change Thermal Buffer: Buying Hours, Not Rejecting Heat

**Status:** research note, 2026-12-31. Workstream: Skin, power &
thermal (see `docs/research-queue.md`). The skin/power/thermal
backlog was fully checked off, so this takes the next gap in that
workstream: `docs/arxiv-materials-update-2026-11.md` flagged that
`docs/power-thermal-budget.md` contains no phase-change material
(PCM) anywhere. Every externally sourced number carries a citation;
everything else is labelled **estimate** and the arithmetic is shown.

**Verdict in one paragraph.** A PCM layer is a thermal capacitor,
not a radiator: it moves heat in time and creates no new path out of
the body. Sized honestly it is still worth having in exactly two
places — a torso packet bank that absorbs the 50–200 W hot-room
shortfall from `docs/evaporative-skin-hot-room.md` for one to two
hours, and small conductivity-enhanced pads on actuator/battery
hotspots that delay derating through a load peak. It is not worth
having as a microencapsulated skin textile: dilution cuts the
latent heat per kilogram of finished fabric by one to two orders of
magnitude, so a whole-body PCM fabric buffers about a minute of
100 W excess. The binding constraints are not latent heat. They are
recharge (the buffer only refreezes into a sink colder than its
melt point, which a hot room is not), thermal conductivity (pure
paraffin at ~0.2 W/(m·K) cannot ingest heat fast enough through a
thick packet), and fuel load (kilograms of paraffin inside a soft
body next to a battery).

---

## 1. What a PCM actually stores

A solid–liquid PCM absorbs its latent heat of fusion while melting
at a nearly constant temperature and returns it on crystallisation
[3][7]. Commercial organic PCMs are sold by melt point: Rubitherm's
RT line spans roughly −10 °C to 90 °C, with heat-storage capacities
of 150–260 kJ/kg depending on grade [2]. Two grades bracket the
warm-body problem:

| Grade | Melt area | Storage capacity | Notes |
|---|---|---|---|
| RT 28 HC | 28 °C | 250 kJ/kg | catalogue value [2] |
| RT 35 | 32–38 °C, main peak 35 °C | 160 kJ/kg ±7.5% | datasheet: k = 0.2 W/(m·K), density 0.86 kg/L solid / 0.77 kg/L liquid, volume expansion 12.5%, flash point 165 °C, max operation 65 °C [1] |
| RT 35 HC | 35 °C | 240 kJ/kg | catalogue value; HC grades carry 25–30% more latent heat than classic RT and melt in a narrower range [2] |

240 kJ/kg is 66.7 Wh of heat per kilogram (arithmetic) — compare
the reference battery pack at ~180 Wh/kg electrical from
`docs/power-thermal-budget.md`. Per kilogram, the battery stores
roughly 2.7× the energy, but as electricity that becomes heat
wherever it is spent; the PCM stores heat itself, at one chosen
temperature, with no conversion. They are not substitutes.

Salt hydrates look better on paper and worse in service. Compiled
values include CaCl₂·6H₂O at 29.8 °C / 191 kJ/kg / 1802 kg/m³,
Na₂SO₄·10H₂O (Glauber's salt) at 32.4 °C / 248–254 kJ/kg /
1490 kg/m³, and Na₂HPO₄·12H₂O at 34–35 °C / 280 kJ/kg [3]. Per
litre that is ~344–378 MJ/m³ against ~192 MJ/m³ for a 240 kJ/kg
paraffin at 800 kg/m³ (arithmetic) — nearly double the volumetric
density, which matters in a torso. Against that, salt hydrates
suffer incongruent melting (the released water cannot redissolve
all the salt, so a denser solid precipitates and settles, and
capacity degrades cycle by cycle), large and inconsistent
supercooling, and poor cycling stability; mitigating those three is
an entire review literature of nucleators, thickeners, and
encapsulation [3][8]. Organic PCMs, by contrast, show no phase
separation over numerous cycles and essentially no supercooling,
at the price of flammability and low conductivity [3][7].

**Planning figure (estimate).** Pure-material latent heat is not
system latent heat. A packet bank pays for shells/pouches, void
space for the 12.5% volume expansion [1], heat-spreader material,
and incomplete melting (the far side of a low-conductivity packet
may never reach melt point before the near side overheats). Taking
80% PCM mass fraction and 75% melt utilisation against the
240 kJ/kg HC grade gives ~144 kJ/kg; this note plans at
**140 kJ/kg of installed buffer** and shows the pure-material
column alongside so the derating is visible, not hidden.

## 2. Sizing against the reference body

The job, from `docs/evaporative-skin-hot-room.md` §1: above ~27 °C
room temperature the reference body (1.9 m², skin ≤37 °C, ~235 W
average internal heat) cannot reject its own heat dry; the
shortfall is ~87 W at 27 °C and ~161 W at 32 °C. A PCM bank that
absorbs that shortfall instead of evaporating water costs, by
arithmetic (energy = power × time):

| Duty | Energy | Pure PCM at 240 kJ/kg | Installed at 140 kJ/kg (estimate) |
|---|---|---|---|
| 50 W × 1 h | 180 kJ | 0.75 kg | 1.3 kg |
| 100 W × 1 h | 360 kJ | 1.5 kg | 2.6 kg |
| 100 W × 2 h | 720 kJ | 3.0 kg | 5.1 kg |
| 200 W × 1 h | 720 kJ | 3.0 kg | 5.1 kg |
| 87 W × 8 h (27 °C room, all day) | 2,506 kJ | 10.4 kg | 17.9 kg |

The last row is the honest boundary: PCM cannot carry a warm body
through a hot day. It carries it through a hot *interval* — a
crowded room, a walk, a load peak — after which the stored heat
must still leave through skin, evaporative panels, or a dock.
Anyone quoting PCM as steady-state cooling is hiding the recharge
half of the cycle.

Cross-check against human cooling vests, the closest measured
analogue: Ouahrani et al. calculate that absorbing ~52 W of body
heat storage for two hours at 35 °C ambient takes ~2.35 kg of
28 °C PCM at 159 kJ/kg, and their manikin/human tests found
mixed 18 °C / 28 °C packet placement cut local skin temperature
by up to 5.45 ± 1 °C and body heat storage by 64 W [4]. Our
installed planning figure (140 kJ/kg) sits just under their
packet-level 159 kJ/kg, which is the right side to err on.

Geometry (estimate): 2.6 kg of buffer at ~800 kg/m³ is ~3.2 L.
Spread over 0.5 m² of torso that is a ~6.4 mm layer — plausible
under a skin/fur stack on the back and chest, implausible across
flexing joints, where a liquid-filled pouch also migrates and
pools. Packet banks belong on low-flexure panels (back, chest,
thigh fronts), segmented so one puncture loses one packet, not
the bank.

## 3. The conductivity wall

Latent heat says how much; conductivity says how fast, and pure
paraffin is slow: 0.2 W/(m·K) for RT 35 in both phases [1], and
0.2–0.4 W/(m·K) generally for organic PCMs [7]. Steady conduction
through a 6.4 mm packet with a 3 K drop across it delivers
q = k·ΔT/L = 0.2 × 3 / 0.0064 ≈ 94 W/m² (arithmetic), so 0.5 m² of
torso packet ingests only ~47 W at that gradient — half the
100 W duty in §2, before any contact resistance. The melt-front
(Stefan) estimate tells the same story in time: melting through
6 mm at a 3 K driving difference takes on the order of 1.6 h,
versus ~0.4 h for 3 mm (estimate, ρ = 800 kg/m³, L = 240 kJ/kg,
k = 0.2 W/(m·K)). Thick pure-paraffin packets are therefore
self-defeating: the capacity is there and cannot be reached.

Three fixes, in order of preference for a soft body:

1. **Thin packets, more area.** Halving thickness quarters the
   melt-through time. 3 mm pouches over 1.0 m² hold the same mass
   as 6.4 mm over 0.5 m² and ingest roughly twice the flux.
2. **Conductivity-enhanced composite.** Expanded-graphite/paraffin
   composite at 20 wt% graphite reached 6.003 W/(m·K) (from
   0.348 W/(m·K) for the base wax), with leakage below 2.0% and
   latent heat of 113.2 J/g melting / 106.6 J/g solidifying,
   stable over 200 cycles [6]. Note the trade in that sentence:
   conductivity up ~17×, latent heat down to ~113 kJ/kg of
   composite — below this note's 140 kJ/kg planning figure. A
   composite bank must be re-sized at its own measured enthalpy,
   not the pure wax's.
3. **Metal heat spreaders / fins** into the packet, the battery-
   pack approach: composite PCMs with carbon/metal skeletons,
   porous supports, and encapsulation are the standard answer to
   low conductivity, leakage, and flammability in lithium-ion
   thermal management [7]. In a soft body, spreaders must flex or
   segment; a rigid fin plate under skin is a pressure point.

## 4. Recharge is the real specification

A melted buffer is dead weight until it refreezes, and refreezing
needs a sink below the melt point with enough conductance to pull
the latent heat back out. This inverts the naive grade choice:

- **28 °C PCM** (RT 28 HC, 250 kJ/kg [2]) absorbs eagerly — skin
  at 35–37 °C drives it hard — but in a 30 °C room it can never
  refreeze, and even at 27 °C the driving difference is ~1 K.
  Cooling-vest practice accepts this because vests are regenerated
  in a fridge or conditioned space overnight [4]; a body that
  lives in the hot room cannot.
- **35 °C PCM** (RT 35 HC, 240 kJ/kg [2]) absorbs gently — the
  driving difference from 37 °C skin is ~2 K, which §3 shows is
  flux-limiting — but it refreezes into any room below ~33 °C.
  Recharge arithmetic (estimate, h ≈ 7.8 W/(m²·K) from the budget
  note, 0.5 m² exposed): at 21 °C room the packet surface rejects
  ~55 W, refreezing a 360 kJ bank in ~1.8 h; at 27 °C, ~31 W and
  ~3.2 h. That competes with rejecting the body's own ongoing
  heat through the same skin, so real recharge is slower unless
  the dock helps.

Design consequence: the buffer wants a **docked cold plate** (or
the evaporative panels run as a recharge sink) and a melt point
chosen for the recharge environment, not the absorption event.
A 35 °C bank plus docked recharge covers the hot-interval duty;
a 28 °C bank is a fridge-regenerated accessory, like the vest
packets in [4], and should be specified as one.

State of charge is also genuinely hard to read: during melting
the packet temperature sits on the plateau whether it is 10% or
90% liquid, so a thermometer alone cannot report remaining
capacity (design implication of the isothermal transition [3][7]).
The controller needs heat-flux integration per zone (energy in
minus energy out, reset at a verified full freeze) or a
melt-fraction proxy, and must treat the estimate as uncertain —
derating load before the bank is certainly empty, not after.

## 5. Where PCM does not belong: the skin textile

Microencapsulated PCM in fabric is real and durable — cotton
impregnated with n-docosane microcapsules (transition 36–45 °C)
at 8 wt% loading showed an 11 °C buffering effect on heating and
6 °C on cooling, stable over 100+ cycles and after four years of
storage [5]. But read the enthalpy per kilogram of *fabric*:
6.3 J/g melting at 8 wt% loading, 26.3 J/g at 34 wt% [5]. A
300 g/m² fabric over the whole 1.9 m² reference body is 0.57 kg;
at 8 wt% loading it stores 3.6 kJ total, which a 100 W excess
consumes in ~36 seconds; even the stiff 34 wt% fabric stores
~15 kJ, about 2.5 minutes (arithmetic). The 11 °C figure in [5]
is a surface-temperature effect under a test heater, not an
energy capacity at body scale.

So: PCM microcapsules in a fur/skin underlayer are a *touch-feel*
feature — they shave the first seconds of a temperature transient
and make the surface feel thermally massive — and must never be
counted in the cooling budget. Counting them is how a design
passes review and fails in a warm room.

## 6. Hotspot pads: the second good use

Actuator bundles and battery modules fail thermally at peaks, not
averages. A small composite-PCM pad (melt point above the skin
grades — RT 42 / RT 44 HC at 165 / 250 kJ/kg [2] bracket a
42–44 °C pad) bonded to a motor housing absorbs a load peak and
returns the heat to the structure during the following lull,
delaying the derating threshold. This is exactly the battery-pack
use case, where PCM buffers temperature spikes and hotspots
without parasitic power, and where the documented failure modes
are low conductivity, leakage on melting, flammability, and
saturation under sustained load [7]. Saturation is the sizing
rule: the pad must fully refreeze during the duty cycle's lull,
or each successive peak starts from a fuller buffer. Size pads
from the peak-energy integral above the steady rejection rate,
not from average power.

Keep PCM pads and the battery in separate compartments with a
fire break between them (§7): a buffer that delays battery
heating in normal operation must not become fuel adjacent to a
cell in thermal runaway. `docs/battery-safety-soft-body.md`
governs that interface; this note does not override it.

## 7. Fuel load and leakage

Paraffin is a hydrocarbon. RT 35's flash point is 165 °C and its
maximum operation temperature 65 °C [1], so normal operation is
far from ignition — but a 2.6 kg torso bank is 2.6 kg of wax
inside a soft body, and shape-stabilised paraffin PCM is
documented as a fire risk in building use precisely because the
paraffin gasifies and burns at relatively low temperature once
heated [9]. Mitigations with measured effect: an expandable-
graphite surface coating on shape-stabilised PCM raised limiting
oxygen index from 18.7% to 31.8%, reached UL-94 V0, and cut peak
heat release rate from 1137.0 to 392.5 kW/m² [9]. For a body, the
equivalent rules are: segmented sealed packets (no free liquid
path), flame-retardant shell/coating, separation from battery and
high-voltage drive electronics, and a leak path that drains away
from skin and connectors. Salt hydrates avoid the fuel problem
entirely [3][8] and remain the fallback if the fire case cannot
be closed — at the cost of the cycling problems in §1.

Leakage in normal service is a slow failure, not a dramatic one:
liquid paraffin wicks into foam, fur backing, and sensor layers,
changing their properties and quietly removing buffer capacity.
Encapsulation exists to confine the liquid phase, prevent
degradation, and improve handling [5]; composite matrices cut
leakage below 2.0% in [6]. Specify packets as replaceable
service items with a mass check at service intervals — a packet
that has lost mass has lost capacity, whatever its thermometer
says.

## 8. Recommendations

1. **Torso bank:** ~2.6 kg installed (estimate) of 35 °C-class
   PCM in ≤3–4 mm segmented pouches over back/chest, sized for
   100 W × 1 h of hot-interval absorption; recharge at the dock
   against a cold plate, with per-zone heat-flux integration for
   state of charge. Do not size it for all-day hot-room operation;
   that remains the evaporative system's job, with PCM shaving
   the peaks the evaporative panels would otherwise chase.
2. **Hotspot pads:** 42–44 °C composite PCM on actuator/battery-
   adjacent housings, sized from peak-energy integrals, verified
   to refreeze within the duty cycle, fire-separated from cells.
3. **Skin textile:** microencapsulated PCM only as a touch-feel
   underlayer, budgeted at zero watts of cooling.
4. **Material choice:** organic (paraffin-class) first for cycling
   stability; salt hydrate only if volumetric density or the fire
   case forces it, and then only a formulation with published
   nucleator/thickener cycling data at packet scale — DSC-scale
   stability does not prove packet-scale stability, because small
   samples suppress phase separation [8].
5. **Never** quote pure-material kJ/kg in a system budget. Quote
   installed, measured, per-packet enthalpy after cycling.

## 9. Gaps and cheap bench experiments

- **G1.** No published melt-utilisation fraction for a flexing,
  body-worn packet bank; the 75% in §1 is an estimate. Flexing
  may help (mixing) or hurt (pooling away from the heat source).
- **G2.** Recharge rate of a worn bank in a 27 °C room while the
  body is also rejecting its own heat through the same skin:
  unmeasured; §4 arithmetic assumes the packet owns the surface.
- **G3.** Long-cycle (≥1000) enthalpy retention for commercial
  35 °C HC grades in sealed pouches; vendor data states stable
  performance through cycles [1] without a number here.
- **G4.** Flame-retardant packet shells that survive flexing:
  coating data in [9] is for rigid building panels.
- **G5.** Melt-fraction sensing accuracy for heat-flux integration
  over a full melt/freeze cycle with partial cycles in between.

Experiments, cheapest first:

- **E1.** One 3 mm and one 6 mm pouch of 35 °C PCM on a heated
  plate at 37 °C, room 30 °C: time to full melt (plateau exit)
  and ingested watts vs time. Settles §3 at packet scale.
- **E2.** Same pouches refreezing at 21 °C and 27 °C ambient:
  recharge time vs the §4 estimate.
- **E3.** Flex rig: pouch bent through torso curvature 10,000
  times, mass and DSC enthalpy before/after. First data on G1/G3.
- **E4.** Puncture test on a segmented bank mock-up: how much
  liquid escapes, where it wicks, whether segmentation contains it.
- **E5.** Heat-flux integrator vs known electrical heat input over
  three partial melt/freeze cycles: state-of-charge error (G5).

## Sources

1. Rubitherm RT 35 data sheet (melting area 32–38 °C, main peak
   35 °C; 160 kJ/kg ±7.5%; k = 0.2 W/(m·K); densities 0.86/0.77
   kg/L; volume expansion 12.5%; flash point 165 °C; max operation
   65 °C; no supercooling):
   https://www.rubitherm.eu/media/products/datasheets/Techdata_-RT35_EN_21012026.PDF
2. Rubitherm RT-line product page (RT 28 HC 250 kJ/kg, RT 35
   160 kJ/kg, RT 35 HC 240 kJ/kg, RT 42 165 kJ/kg, RT 44 HC
   250 kJ/kg; HC grades +25–30% latent heat, narrower melt range):
   https://www.rubitherm.eu/en/productcategory/organische-pcm-rt
3. Vakhshouri 2019, paraffin as phase change material (salt-hydrate
   table incl. CaCl₂·6H₂O, Na₂SO₄·10H₂O, Na₂HPO₄·12H₂O;
   incongruent melting and supercooling; organic cycling
   stability; fatty-acid cost/flammability):
   https://www.intechopen.com/chapters/70480
4. Ouahrani et al. 2017, PCM cooling vest with two melting
   temperatures (2.35 kg of 28 °C PCM at 159 kJ/kg for ~52 W × 2 h;
   5.45 ± 1 °C local skin reduction; 64 W heat-storage reduction;
   regeneration in conditioned space):
   https://scholarworks.aub.edu.lb/bitstream/handle/10938/27753/2017-8618.pdf?sequence=1&isAllowed=y
5. De Castro et al. 2021, microencapsulated n-docosane fabrics
   (8 wt%: 6.3 J/g fabric, 11 °C heating buffer; 34 wt%:
   26.3 J/g; stable 100+ cycles and after 4 years):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC8806139/
6. Li et al. 2024, paraffin/expanded-graphite composite (20 wt% EG:
   k 0.348 → 6.003 W/(m·K), leakage <2.0%, latent heat
   113.2/106.6 J/g, 200 cycles):
   https://chemistry-europe.onlinelibrary.wiley.com/doi/full/10.1002/slct.202404879
7. Calborean, Máthé & Bruj 2025, PCMs for lithium-ion battery
   thermal management (organic k ~0.2–0.4 W/(m·K), leakage,
   flammability, composite fixes, hotspot buffering):
   https://www.mdpi.com/2313-0105/11/12/432/pdf
8. Kumar et al. 2019, stability and conductivity enhancements for
   salt hydrates (phase separation mechanism, supercooling,
   DSC samples suppressing separation):
   https://www.osti.gov/pages/servlets/purl/1546520
9. Xu, Liu & Yang 2020, flame-retardant paraffin shape-stabilised
   PCM (expandable-graphite coating: LOI 18.7% → 31.8%, V0, peak
   heat release 1137.0 → 392.5 kW/m²):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC7288143/
