# Battery Safety for a Human-Scale Soft Robot Body

**Date:** 2026-12-12
**Status:** Research note. This document is not a compliance claim, a
certification, or a design approval. Nothing here establishes that any
Xynthetix battery pack meets any standard, and no pack should be built
from this note alone.
**Scope:** The battery deep dive flagged in `docs/safety-standards-personal-robots.md` §7–§8, building on `docs/power-thermal-budget.md` (2.25–2.35 kWh pack, 180 Wh/kg planning figure, ~235 W average) and the insulated-envelope fault analysis in `docs/skin-heater-technology-comparison.md`. Those numbers are taken as given.
**Method:** Primary sources where reachable — catalogue/scope pages, regulator text, vendor datasheets, peer-reviewed measurements. IEC/UL/IEEE/ISO texts are paywalled; only scope/abstract was read, said at each use. No prices quoted.

## Key findings (up front)

1. **No single battery standard covers a ~2.3 kWh pack inside a personal humanoid robot.** The set is a patchwork: robot hazard framework (ISO 13482), pack regimes borrowed by analogy (IEC 62619, UL 2271), transport rules (UN 38.3), and EU category law that classifies by mass, not intent (§2) [2][4][8][10][11].
2. **In the EU the reference pack is an "industrial battery"** whether or not the robot is: portable means sealed and ≤5 kg, and any other battery over 5 kg that is not EV/LMT/SLI is industrial [10]. At ~13 kg and 2.35 kWh it also crosses the >2 kWh threshold triggering a battery passport from 18 February 2027 [10].
3. **IEC 62619 and UL 2271 are the closest pack test regimes; neither names a personal robot.** IEC 62619 covers industrial/motive uses including automated guided vehicles [2]; UL 2271 covers light-electric-vehicle packs plus BMS [4]. IEC 62133-2/UL 2054 are for portable batteries [1][3]; UL 2849/2580/9540 are category mismatches [5][6]. Analogy is a design decision, not a legal classification.
4. **LFP is the defensible main-pack chemistry for a body held against people, and it costs kilograms.** Vent-gas yield at 100% SoC: LFP typically 0.7 L/Ah vs 1.29–1.89 L/Ah nickel-based [15][16]; LFP cathode stable past 500 °C where nickel cathodes decompose [14]. Cost: a 2.35 kWh LFP pack from buyable cells is ~15–19 kg, not 13 kg (§4).
5. **LTO is not a main-pack candidate:** 89–106 Wh/kg cell level [25] means >22 kg of cells for 2.35 kWh, whatever its cycle life and cold-charging merits.
6. **Whole-pack failure is a gas event as much as a fire event:** bounding estimate ~0.5 m³ permanent vent gas (LFP) to 0.8–1.2 m³ (nickel-based), hydrogen- and CO-rich, before vapours or combustion (§3.5) [15][16].
7. **An unsegregated pack in a soft insulated envelope is the wrong architecture.** It needs a sealed rigid/semi-rigid module, barriers between cell groups, venting away from the person, crush protection that is not itself an impact hazard, and protection independent of the main controller (§5).
8. **Charging while held/in contact should be prohibited until proven otherwise.** No standard read contemplates charging 2.3 kWh against a person's body; the burden of proof sits with the design (§5.5).

## 1. Reference pack and assumptions

Reference pack, from `docs/power-thermal-budget.md`: 2.25–2.35 kWh, ~13 kg at 180 Wh/kg pack planning figure, ~235 W average, inside a warm (35–37 °C skin), insulated soft body meant to be touched and held. Three properties drive everything below: **energy scale** (e-bike/small-ESS territory, far above hand-carried portable batteries [1][3]); **thermal environment** (the envelope keeps pack heat in, and the person in contact is part of the thermal path); **mechanical environment** (the body falls — `docs/scaling-laws-body-size.md` §6.4 puts fall energy at 275 J for 1.4 m/40 kg and ~2 kJ at 2.7 m/150 kg, so local crush on the pack is a cell-abuse event). Derived numbers show arithmetic and assumptions and are labelled estimates.

## 2. Which standards apply, and which do not

Reading note: scope statements below come from publisher catalogue/abstract pages read 2026-12-12; normative requirements and pass criteria were **not** read. "In/out" is a scope judgement, not compliance.

### 2.1 IEC 62133-2 — portable sealed secondary lithium batteries

IEC 62133-2:2017 (amended 2021) "specifies requirements and tests for the
safe operation of portable sealed secondary lithium cells and batteries
containing non-acid electrolyte, under intended use and reasonably
foreseeable misuse" [1]. The catalogue abstract states no Wh limit.
The operative word is *portable*: the standard addresses batteries for
portable applications. A ~13 kg pack integrated into a robot torso is
not a portable battery in any ordinary reading. A small removable
module that a person hand-carries to a charger would be closer to the
intended application, but that boundary is an interpretation this note
cannot settle from the abstract alone (G3).

**Verdict:** out of scope for the integrated reference pack; possibly
relevant to a small removable sub-module. Full text paywalled; abstract
only [1].

### 2.2 IEC 62619 — industrial lithium cells and batteries

IEC 62619:2022 specifies safety requirements for secondary lithium cells
and batteries for industrial applications, including stationary uses
(telecom, UPS, electrical energy storage, emergency power) and motive
uses (forklift truck, golf cart, automated guided vehicle, railway and
marine vehicles, except road vehicles) [2]. Where a special-application
IEC standard conflicts, the special standard takes precedence; the
standard covers first-life cells and batteries only, and electrical
safety only as part of risk analysis, with end-use application standards
still to be considered [2].

A personal humanoid robot is not named. But an automated guided vehicle
is, and the reference pack — motive power, ~2.3 kWh, charged in place,
expected to survive years of daily cycling — is functionally closer to
that than to anything in IEC 62133-2. IEC 62619 is the strongest
candidate for the pack-level design-reference regime on the IEC side.

**Verdict:** not explicitly applicable; closest IEC fit by analogy.
Full text paywalled; scope text read via catalogue [2].

### 2.3 UL 2054 — household and commercial batteries

UL 2054 (Ed. 3, 2021) covers portable primary and secondary batteries
used as power sources in products, intended to reduce fire and explosion
risk in use and injury risk when batteries are removed for transport,
storage, or disposal [3]. It explicitly does not cover the
battery-plus-host-product combination; that belongs to the host
product's standard [3]. No Wh limit appears in the scope text read.

The same portability problem as IEC 62133-2 applies, plus a structural
one: even if a removable robot pack were evaluated to UL 2054, the
robot itself — the thing a person holds — would remain unevaluated by
it.

**Verdict:** poor fit for the integrated pack; host-product gap remains
regardless. Full text paywalled; scope text read via ANSI catalogue
[3].

### 2.4 UL 2271 — batteries for light electric vehicles

ANSI/CAN/UL/ULC 2271 covers electrical energy storage assemblies —
battery packs, combination battery/capacitor assemblies, modules — for
light electric-powered vehicles, including the battery management
system providing protection and control [4]. It excludes on-road EV
batteries, starter batteries, heavy-duty off-road and industrial-truck
batteries (UL 2580 territory), and stationary/motive auxiliary power
(UL 1973) [4].

A humanoid robot is not a light electric vehicle because it moves; the
category is vehicles. But the energy scale, the pack-plus-BMS unit of
evaluation, and the charge/discharge duty are the closest North
American analogue to the reference pack, and robot-platform standards
already point at it: UL 3100 for automated mobile platforms lists
UL 2580, UL 2271, and UL 62133 as the applicable battery standards when
the BMS is part of the pack [12].

**Verdict:** out of scope as a product category; strongest UL-side
design-reference candidate by analogy. Full text paywalled; scope text
read [4].

### 2.5 UL 2849 / 2.6 UL 2580 / 2.7 UL 9540 & 9540A

UL 2849 evaluates a complete e-bike electrical system — battery, charging, motors — against fire/explosion/shock hazards [5]. Out of scope for a robot, but a useful model: battery, charger, and drive as one unit of analysis. UL 2580 covers EV batteries [6], including the on-road/heavy-duty applications UL 2271 excludes [4]; out of scope, named here because UL 3100 lists it for mobile platforms [12]. UL 9540 covers energy storage systems supplying premises/grid [6]; a body pack is not one. UL 9540A is a test method, not a listing: it evaluates thermal-runaway propagation in ESS and produces test reports, referenced by NFPA 855/1, IFC, and IRC for over-limit installations [7]. Its cell/module characterisation logic (§3.4) is worth borrowing; its ESS law is not applicable. **Verdicts:** all out of scope as categories; UL 2849 as system model, UL 9540A as method template. Publisher summaries read; texts paywalled [5][6][7].

### 2.8 UN 38.3 — transport of lithium batteries

UN 38.3 is subsection 38.3 of the UN Manual of Tests and Criteria: eight
tests (T.1 altitude simulation, T.2 thermal, T.3 vibration, T.4 shock,
T.5 external short circuit, T.6 impact/crush for cells, T.7 overcharge
for rechargeable batteries, T.8 forced discharge for cells) that lithium
cells and batteries must pass to be transported [8]. A test summary has
been mandatory in the supply chain since 1 January 2020, and
responsibility rests with the manufacturer rather than an independent
certification body [8].

This one genuinely applies — to shipping. Cells bought in, packs
shipped between sites, a robot travelling with its pack installed: all
of that lives under transport rules, and "transport-tested cells" was
already a design-in item in the safety-standards doc. What UN 38.3 does
not establish is in-use safety: nothing in T.1–T.8 evaluates charging
against a person's body, propagation inside a soft envelope, or
vent-gas accumulation in a room.

**Verdict:** applies to transport; silent on use. The Manual's primary
text was not opened for this note; the test list and summary duty are
from a test laboratory's published guide and should be verified against
the Manual before any shipping decision (G4) [8].

### 2.9 IEEE 1725 / 1625

IEEE 1725-2021 covers rechargeable lithium-ion batteries for host devices such as cellular telephones — pack construction, charge/discharge controls, system considerations [9]; IEEE 1625 is the multi-cell mobile-computing counterpart. A 2.35 kWh robot pack is outside both by over an order of magnitude; relevance is only the cell/pack/charger/host design-control model. **Verdict:** out of scope. Abstract read [9].

### 2.10 EU Battery Regulation (EU) 2023/1542

Law, not a voluntary standard; read in the EUR-Lex consolidated text (31 July 2025 version) [10]. It applies to all categories (portable, SLI, LMT, EV, industrial) regardless of shape, weight, chemistry, or purpose, including batteries incorporated into products; strictest category wins where several could apply [10]. Definitions decide the reference pack: **portable** = sealed, ≤5 kg, not industrial-designed, not EV/LMT/SLI; **LMT** = sealed, ≤25 kg, traction for wheeled vehicles (a humanoid is not one); **industrial** = industrial-designed/intended, **or any other battery over 5 kg** that is not EV/LMT/SLI [10]. A single ~13 kg robot pack is therefore industrial in the EU by mass catch-all. Consequences from the text read: from 18 August 2024, rechargeable industrial batteries >2 kWh need an Annex IV performance/durability document, minimum values to follow by delegated act; from 18 February 2027, industrial >2 kWh needs an electronic battery passport via QR code; carbon-footprint and recycled-content duties also attach >2 kWh on staggered dates [10]. Article 11 removability duties are written for portable/LMT batteries, and Article 12 safety duties for stationary storage systems [10] — so as read, the Regulation imposes sustainability/information duties on this pack more than direct safety-test duties; product safety would arrive via other EU law, not reviewed here (G12). Splitting into ≤5 kg modules changes the analysis but the strictest-category rule makes it a legal question, not a loophole (G12). **Verdict:** applies if placed on the EU market; industrial >2 kWh [10].

### 2.11 ISO 13482 and robot-specific requirements

ISO 13482 is the personal-care-robot safety standard — mobile servant,
physical assistant, and person carrier robots, earthbound, with physical
human–robot contact in scope [11]. Edition 2, retitled "Safety
requirements for service robots" and extended to personal and
professional/commercial service robots, was at under-publication stage
in the ISO catalogue as read, replacing the 2014 edition [11]. The
2014 edition's hazard list, as recorded in
`docs/safety-standards-personal-robots.md`, includes battery-charging
hazards and energy storage and supply hazards as named items the risk
assessment must address.

That is the robot-specific requirement, and its shape matters: ISO
13482 forces charging and stored energy into the hazard log; it does
not supply cell abuse tests, propagation criteria, or vent-gas limits.
Those must come from a pack regime chosen by analogy (§2.2, §2.4) and
from measurement (§3.4). UL 3100 shows the same delegation pattern on
the North American side for automated mobile platforms — fire, pinch,
and shock requirements at platform level, battery/BMS safety delegated
to UL 2580/2271/62133 [12] — though UL 3100 itself addresses industrial
material-handling platforms, not personal robots, and excludes
products intended to transport persons [12].

**Verdict:** ISO 13482 applies as the hazard framework; it is not a
battery test standard. Catalogue/abstract reading only; full text
paywalled [11][12].


## 3. Thermal runaway physics, with numbers

"Thermal runaway" names a chain, not a single temperature: exothermic
decomposition begins somewhere in the cell, self-heating accelerates,
the cell vents flammable and toxic gas, and if neighbouring cells are
heated past their own trigger the event propagates. The literature
reports several different temperatures along that chain — first
detectable self-heating, venting, separator collapse, rapid-runaway
trigger, peak cell temperature — and numbers from different definitions
are not interchangeable (G5). What follows keeps the definitions
attached to the numbers.

### 3.1 Onset and peak temperatures by chemistry

In temperature-ramp tests on commercial 18650 LFP and NCA cells, onset (first clear exothermic deviation) at 50–100% SoC was ~140 °C for LFP and 136–160 °C for NCA — close — but peak temperatures separated them decisively: LFP maxima 283–448 °C (440 °C at 100% SoC) against NCA 739–1,075 °C (896–933 °C at 100% SoC) [13]. Overcharge collapsed onset for both (65–80 °C), though overcharged LFP could not sustain runaway without continued external heating past 140 °C [13]. Accelerating-rate calorimetry work
on commercial LCO, LFP, and NCA 18650 cells reaches the same ordering
from the materials side: the LFP cathode remains stable above 500 °C
even when charged, while LCO and NCA cathodes are metastable, with NCA
showing the highest runaway rates; whole-cell onset falls and peak
heating rate rises with state of charge [14].

Two design-relevant readings:

- The chemistry gap is not marginal. LFP's peak temperature at 100% SoC is roughly 460–490 °C below NCA's in the same test series, even though onsets are similar — severity, not trigger temperature, is where the chemistries part [13][14].
- State of charge is a safety variable, not just a runtime variable:
  higher SoC lowers onset and raises heating rate [14], and measured
  gas volume from a 5 Ah NMC 21700 cell heated to failure rose from
  1.8 L at 5% SoC to 8.3 L at 100% SoC [15]. A pack habitually stored
  and charged to a lower ceiling is a measurably milder pack; the size
  of that benefit for the chosen cell is a lab measurement, not an
  assumption (E10, §7).

### 3.2 Vent gas volume and composition

The best comparative dataset found is a 213-test series across 29 cell
types and six chemistries under one method (external heating, inert
atmosphere, permanent gas measured at standard conditions, vapours
excluded) [15], with a companion LFP study across 3–230 Ah formats
[16]:

- **Nickel-based cells:** 1.29–1.89 L/Ah of permanent gas; main
  constituents hydrogen, carbon monoxide, and carbon dioxide, with
  hydrocarbons present [15]. Literature values for NMC heated in air at
  100% SoC run higher, 1.81–3.5 L/Ah [15].
- **LFP cells:** typically 0.7 L/Ah under inert external heating at
  100% SoC; 0.11–0.68 L/Ah overcharged; 0.3–0.5 L/Ah under nail
  penetration; composition roughly 40% hydrogen, 15% carbon dioxide,
  remainder carbon monoxide and flammable hydrocarbons [16]. LFP
  failure gas typically does not self-ignite, but can ignite from an
  external source depending on concentration [16], and its higher
  hydrogen fraction cuts against ignitability once mixed with air.
- **LTO-anode cells:** 0.8 L/Ah, with lower hydrogen and higher carbon
  dioxide fractions than nickel-based cells [15]. Note the per-Ah basis
  flatters LTO in pack terms: at 2.3 V nominal, a kWh of LTO contains
  far more amp-hours than a kWh of NMC, so per-Wh gas is comparable
  (§3.5).

Permanent gas is not the whole emission. Burning or heating commercial
lithium-ion batteries produced hydrogen fluoride at 20–200 mg per Wh of
nominal energy, with phosphoryl fluoride also measured [17]. HF is the
acute-toxicity driver in smoke from these events; the study reports an
IDLH of 0.025 g/m³ for HF [17].

### 3.3 Heat release and propagation timing

Fractional thermal runaway calorimetry on 2.6 Ah 18650 cells at 100% SoC: total yield ~48–52 kJ/cell (body 26–31 kJ, vent gas/ejecta 19–26 kJ) [18] — exceeding the ~34 kJ electrical store, because decomposition adds chemical energy. A NASA tabulation put 21700 runaway energy near 53 kJ/cell [18], lower per Wh; heat/Wh is a range with method attached (G7).

Propagation takes tens of seconds to minutes — the basis for segregation design. Five 38 Ah NMC/graphite cells: adjacent-cell propagation averaged 87 s at 100% SoC, 307 s at 50% [19]. 18650 modules: layer-to-layer ~240–280 s, jet flame at 100% SoC [20]. Barriers stretch or stop the chain (§5.3); SoC management stretches it too [19].

### 3.4 What UL 9540A measures

UL 9540A's levels — cell (runaway characteristics, gas composition/flammability), module (propagation tendency, heat/gas release rates, deflagration danger), unit (spread between modules), installation (fire-protection effectiveness) — answer one question at increasing scale: does one cell failure stay one cell failure, and what comes out if not [7]. The installation level here is a room with a person in it, which no ESS code contemplates; the cell/module levels are exactly what Xynthetix should commission from a lab (§7).

### 3.5 Worked estimate for the 2.35 kWh reference pack

Stored electrical energy: 2.35 kWh × 3.6 MJ/kWh = **8.46 MJ**
(2.25 kWh → 8.10 MJ). Everything below is an order-of-magnitude
estimate derived from the cited per-Ah/per-Wh data, assuming — as a
bounding case — that every cell in the pack fails. The design goal in
§5 is that this assumption never becomes true; the estimate sizes what
segregation and venting must prevent or survive.

**Vent gas (permanent gas, standard conditions, vapours excluded):**

- LFP: cell amp-hours summed = 2,350 Wh ÷ 3.2 V ≈ 734 Ah.
  At 0.7 L/Ah [16] → **≈510 L**. Across the literature range
  0.5–1.5 L/Ah [16] → ≈370–1,100 L.
- Nickel-based: 2,350 Wh ÷ 3.63 V ≈ 647 Ah. At 1.29–1.89 L/Ah [15]
  → **≈840–1,220 L**. Cross-check: the measured 8.3 L from one 5 Ah
  21700 cell at 100% SoC [15] scales to roughly 1,070 L for
  2.35 kWh (647 Ah ÷ 5 Ah × 8.3 L) — inside the range above.
- LTO: 2,350 Wh ÷ 2.3 V ≈ 1,022 Ah. At 0.8 L/Ah [15] → ≈820 L, from a
  pack that would also weigh over 22 kg in cells alone (§4.3).

At roughly 40% hydrogen for LFP [16], the LFP bounding case contains on
the order of 200 L of hydrogen plus carbon monoxide and hydrocarbons —
a flammable, toxic volume comparable to a large bathtub, released into
whatever space the body occupies, if segregation fails completely.

**Heat:** at the 18650 calorimetry scale (~5.3 kJ/Wh) [18], whole-pack
thermal yield is on the order of **12 MJ**; at the 21700 tabulation
scale (~2.9 kJ/Wh) [18], on the order of **7 MJ**. Either figure is
comparable to or larger than the 8.46 MJ electrical store, and neither
includes combustion of vented gas with room air. For scale only: 7–12
MJ released over minutes inside an insulated soft body is not a
survivable contact event for a person holding it, which is why §5
treats propagation prevention and gas routing, not insulation, as the
safety mechanisms.

**Hydrogen fluoride:** at 20–200 mg/Wh [17], whole-pack burning
extrapolates to **47–470 g HF**. Against the reported IDLH of
0.025 g/m³ [17], even the low end is a severe room-contamination event
if released indoors. This extrapolation assumes burning conditions like
the study's and complete pack involvement; it is a bounding estimate,
not a prediction (G6).

**Single-cell scale, for contrast:** one 15 Ah LFP cell (§4.1) failing
alone yields on the order of 10 L of permanent gas (15 Ah × 0.7 L/Ah
[16]); one 5 Ah nickel-based 21700 yields a measured 8.3 L at 100% SoC
[15]. The difference between a bad minute and a catastrophe is whether
the event stops at one cell or one module — a factor of roughly fifty
in gas volume. That ratio is the quantitative case for segregation.

## 4. Chemistry choice for a body held against people

### 4.1 LFP (lithium iron phosphate)

Buyable examples: EVE LF280K prismatic — 280 Ah, 3.2 V, 896 Wh, ~5.42 kg (≈165 Wh/kg cell), 6,000 cycles 0.5C/0.5C to 80%, 1C max continuous, 3.65 V charge cutoff [22]; 32140 cylindrical — 15 Ah, 3.2 V, 48 Wh, ~275–300 g (≈160–175 Wh/kg), 2,000–3,500 claimed cycles by maker/conditions [23]; power-optimised ANR26650M1-B — 2.5 Ah, 3.3 V, 76 g (≈109 Wh/kg), 50 A continuous, >1,000 cycles at 20 A/100% DoD [24]. Reference pack from 32140s: ~49 cells, ~14.5 kg cells alone [23]; realistic pack 17–19 kg vs 13 kg nickel planning figure. LF280K granularity (896 Wh/cell) is wrong for a body but proves modern LFP specific energy. Safety case: §3 stability/gas advantages [13][14][15][16], longest cycle life [22][23]. Against: mass, and flat discharge curve making voltage-based SoC estimation poor — a BMS constraint, not a safety defect.

### 4.2 Nickel-based INR (NMC/NCA class)

Samsung INR21700-50E: 4.9 Ah min, 3.63 V nominal, 4.2 V charge, 9.8 A max continuous discharge, ~69 g (≈255–261 Wh/kg cell), 80% capacity after 500 cycles (0.5C/1C), charging 0–45 °C [21]. Cathode composition not stated in material read — called nickel-based INR, not asserted NMC/NCA (G5). Reference pack: ~132 cells, ~9.1 kg cells, matching the 13 kg planning figure with overhead. Costs are §3's: lower onset, far higher peak [13], ~double LFP's gas/Ah [15][16], and 500-cycle life [21] — under two years daily — vs LFP's 2,000–6,000 [22][23].

### 4.3 LTO (lithium titanate)

Toshiba SCiB: 20 Ah cell, 2.3 V, 89 Wh/kg, ~515 g, over 70% capacity after 20,000 harsh cycles, >80% charge in six minutes under specified conditions, discharge at −30 °C with low-temperature charging claimed; higher-energy variants 96–106 Wh/kg [25]. Arithmetic ends it as a main pack: 2,350 Wh is ~26 kg of cells at 89 Wh/kg, ~22 kg at 106 Wh/kg [25]. Honest niche: a small high-cycle buffer, if a future architecture wants a second chemistry to protect and charge — a design inference, not a sourced recommendation.

### 4.4 Low-temperature charging and lithium plating

Every graphite-anode cell read for this note forbids or restricts
charging at and below 0 °C: the Samsung 50E specifies charging at
0–45 °C [21], and LFP vendor data likewise starts charging at 0 °C
[22][23]. The mechanism is lithium plating — at low temperature,
intercalation into graphite slows and metallic lithium deposits on the
anode instead, permanently losing capacity and creating a
short-circuit precursor. (The plating literature was reviewed only in
secondary summary for this note; the datasheet limits above are the
primary-source basis, and a peer-reviewed plating source is G10.)

Design consequence: the BMS must inhibit or severely derate charging
based on measured cell temperature — the coldest cell, not room
temperature and not skin temperature. A warm body helps only while it is
warm; a body cold-soaked in storage, transported in winter, or charged
in an unheated room presents a cold pack to the charger. LTO's
low-temperature charging [25] is a genuine differentiator that its mass
makes unusable at main-pack scale.

### 4.5 Recommendation

**LFP for the main pack, sized honestly.** Accept the 17–19 kg pack or
shrink the energy target; do not recover the mass by switching chemistry
and keeping the runtime claim. The safety margin bought — higher onset,
lower peak, half the gas per Ah, non-self-igniting vent gas, multiples
of the cycle life [13][14][15][16][22][23] — is the margin that matters
for a body whose failure mode includes being held. Nickel-based cells
remain defensible only in a variant whose hazard analysis explicitly
prices the §3.5 numbers and whose segregation is proven by test, not
asserted.

## 5. Pack architecture safety

### 5.1 Cell fusing

In a parallel group a shorted cell is fed by its neighbours; fault energy is the group's. Countermeasure: a fusible interconnect per cell, carrying normal current and opening under short-circuit current [27]. Patent literature describes the principle and complications (arcing during clearing) [27] — prior art, not performance evidence; do not copy an implementation without design/legal review. Many small cells (49–132, §4) give fine fault granularity and a place for per-cell links; few large prismatics concentrate 896 Wh per fault unit [22]. Small-format cells with per-cell/subgroup fusible links are the defensible default.

### 5.2 BMS and second-level protection

Required functions are conventional in one monitor/protector IC: per-cell over/undervoltage, charge/discharge overcurrent, short-circuit detection, over/under-temperature, temperature sensing, balancing, open-wire detection [26]. Two generalisable points: **autonomy** — protection acts without the main robot controller, so a hung controller leaves a pack that still disconnects (the heater doc's fail-cold principle, applied to stored energy); **second-level protection** — serious faults permanently disable the pack rather than log-and-retry. TI's BQ76952 Permanent Fail checks can disable protection FETs indefinitely and assert a fuse output to blow an in-line fuse, across safety voltage/current/temperature, FET-failure, and second-level-protector checks [26]. Balancing is not a substitute for per-cell overvoltage protection and must not mask a rising cell [26].

### 5.3 Segregation, barriers, and vent paths in a soft envelope

The pack must not be a bag of cells inside insulation. Minimum
architecture: cells in rigid or semi-rigid sealed modules; modules
separated by thermal barriers; each module with a vent path that routes
gas out of the body away from the person's face and torso contact zone;
the whole assembly placed away from the primary contact zone where the
body plan allows — the placement rule already stated in the
safety-standards doc §7.1.

Barrier evidence is setup-specific and must not be copied as a
thickness. In 18650-pack experiments with a heating-rod trigger,
aerogel felt barriers of 1 mm performed poorly and the threshold to
prevent propagation in that setup lay between 6 and 10 mm [28];
Cell format, spacing, vent
direction, compression, and enclosure heat paths all move the number.
What transfers is the method: choose a barrier system, then prove
non-propagation (or bounded propagation) for the actual module at a
test lab (§7).

Two soft-body-specific conflicts need explicit design answers:

- **Barriers trap normal heat too.** The insulation that slows
  propagation also slows rejection of operating and charging heat into
  an already insulated envelope. Thermal design must satisfy both the
  normal case (cell temperatures within datasheet limits at 235 W
  average duty and during charging [21][22]) and the fault case, and
  the two must not be traded off silently.
- **Vent paths fight sealing.** A module sealed against water (§5.6)
  still needs to relieve vent gas without pressurising the soft
  envelope or jetting across the contact zone. Burst membranes,
  one-way vent features, and ducted paths are the usual answers; none
  was validated for this body, and the flow behaviour is bench-testable
  with inert surrogates (E8) before any live test.

Off-gas detection is a credible additional layer. FM's laboratory work
found electrolyte-vapour detectors sensing venting before thermal
runaway, with a gap of roughly 5–20 minutes in some overcharge/
overheat scenarios, and stopping the abuse after detection prevented
runaway in those tests [29]. A sealed module cavity is a good sensing
volume. The limits are equally clear: warning time is abuse-mode
dependent, mechanical puncture may give none, and false positives from
skin, adhesive, heater, and cleaning-material vapours are unmeasured
for this body (G9, E7). Detection must trigger action — stop charge,
open contactors, alarm, move the body away from people if that can be
done safely — or it is decoration.

### 5.4 Charge control

Charging is the highest-risk routine operation: energy is being pushed
into the pack, often unattended, often for hours. The incident record
(§6) and CPSC guidance both point the same way — certified equipment,
the manufacturer's charger, presence while charging, never while
sleeping [30][31]. For Xynthetix, charge control should be:

- Termination and limits enforced in pack/charger hardware independent
  of the robot controller, with per-cell overvoltage protection as the
  backstop [26].
- Wrong-charger protection: keyed connector plus electronic
  identification, so a physically mating but electrically wrong supply
  cannot charge the pack. CPSC has warned specifically that
  "universal" chargers that fit can still be incompatible and ignite
  the battery [31].
- Temperature-gated charging from measured coldest-cell temperature
  (§4.4), and charge-rate derating as the pack ages or impedance rises.
- A charge ceiling below 100% SoC as the default, trading a small
  runtime fraction for the onset/gas benefits measured in §3.1
  [14][15][19], with full charge an explicit, time-limited mode.

### 5.5 Charging while in contact with a person

No standard read for this note contemplates it. UL 2849 evaluates an
e-bike's electrical system, not a rider holding the battery [5]; ISO
13482 names charging hazards for personal care robots without supplying
contact-charging criteria [11]; CPSC guidance for micromobility says be
present and awake while charging [31] — for a device across the room.

Recommendation: **prohibit charging while the body is held, worn, or in
sustained contact, and prohibit unattended/overnight charging in the
same room as a sleeping person, until pack thermal behaviour, charger
fault response, and contact-surface temperatures during charging are
measured and a hazard analysis says otherwise.** If a future use case
demands contact charging, it arrives as a distinct operating mode with
its own limits (reduced rate, surface-temperature ceiling, automatic
disconnect on fault or off-gas detection [29]), not as a relaxation of
the default.

### 5.6 Hot-swap connectors, mechanical abuse, water ingress

A removable pack trades charge-in-place risk for connector risk: partial insertion, mis-mating, DC interruption erosion, inrush, exposed live terminals. No connector standard/datasheet was read, so these are design targets to verify, not sourced limits (G10): recessed touch-proof terminals, keying, presence interlock (output dead until seated), precharge/current-limited first contact, load-removal before power contacts separate, temperature-rise verification at max continuous current. A removed pack is also a transport/storage object: UN 38.3 summary [8], terminal protection, storage SoC limits.

Mechanically, UN 38.3 T.6 crush applies to cells for transport [8], not to a 75–100 kg body landing on its pack. Rules: pack out of crush zones and thin tissue over hard structure; enclosure spreads load without becoming a hard impact hazard against the person — both sides in the hazard log; deformation-level falls retire the pack pending inspection.

Water (rain, spills, sweat, cleaning, condensation, immersion after a fall) is a slower failure path. Soft skin is not an ingress-rated enclosure; the module needs its own sealing and sealed connectors, with venting that does not admit water (§5.3). No IP rating is claimed — IEC 60529 was not read (G10) — and ingress must not be treated as fire protection: a flooded module is a delayed corrosion/short hazard.

## 6. Incident landscape (brief)

- **Micromobility, US, 2019–2023:** CPSC staff identified 24 deaths and an estimated 42 nonfatal medically attended injuries from reported incidents a draft lithium-ion rule could have addressed; the draft would incorporate UL 2272/2849/2271 with modifications [30].
- **Uncertified e-bike batteries, 15 April 2024:** CPSC warned against Unit Pack Power U004/U004-1 after 13 US overheating reports including seven fires; no accredited-lab UL certification; manufacturer refused acceptable recall [31]. Absence of pack evaluation is itself the hazard pattern.
- **Universal chargers, 2024:** CPSC warned that fitting-but-incompatible chargers can ignite batteries, with 156 fire/thermal reports 1 Jan 2023–16 May 2024 in that area [31] — basis for §5.4.
- **ESS explosion, Arizona, 19 April 2019:** APS/DNV investigation (as reported) found cascading runaway from an internal cell failure, suppression operating as designed but unable to stop propagation, inadequate cell barriers, and flammable gas accumulating unventilated, igniting on door opening ~3 hours later [32]. Barriers, gas accumulation, delayed ignition: §5.3 in incident form.

No official humanoid-robot battery-fire series was found; these are analogies, not base rates (G11).

## 7. Recommendations, gaps, and experiments

### 7.1 Design-in-now recommendations (prioritised)

1. **Choose LFP for the main pack** and re-baseline mass/runtime
   honestly (§4.5). Record the chemistry decision and its §3 numbers in
   the hazard log.
2. **Adopt IEC 62619 and UL 2271 as design-reference regimes** (§2.2,
   §2.4), ISO 13482 as the hazard framework (§2.11), and UN 38.3-tested
   cells with test summaries on file (§2.8). Write "designed with
   reference to," never "compliant with," until full texts, a technical
   file, and lab testing exist.
3. **Segregated sealed modules, directed venting, barriers proven by
   lab test** (§5.3). Placement away from the torso contact zone;
   vent path away from face and contact surfaces.
4. **Autonomous BMS with second-level permanent disable** (§5.2),
   per-cell fusible links (§5.1), coldest-cell charge gating (§4.4),
   default charge ceiling below 100% SoC (§5.4).
5. **No charging in contact, no unattended overnight charging** (§5.5);
   keyed, electronically identified charger (§5.4); off-gas detection
   in the module cavity wired to action (§5.3).
6. **EU decision early:** if EU sale is ever intended, the pack is
   industrial >2 kWh with passport and documentation duties from the
   Regulation's dates (§2.10); design data collection (performance
   parameters, recycled content, carbon footprint) in from the first
   pack rather than reconstructing it later.
7. **Retirement rules:** defined cycle/impedance/temperature-spread
   limits, post-fall and post-fault removal, storage SoC and terminal
   protection for removed packs (§5.6).

### 7.2 Gaps

- **G1.** No battery pack standard written for a human-scale personal/
  humanoid robot was found; every regime in §2 is borrowed or adjacent.
- **G2.** IEC/UL/IEEE/ISO full texts are paywalled; scope-only reading
  cannot establish clause-level requirements or pass criteria.
- **G3.** No Wh cap was read in IEC 62133-2 or UL 2054 scope text; the
  "portable" boundary for a removable robot module needs authoritative
  interpretation.
- **G4.** UN 38.3 primary Manual text not opened; test list and summary
  duty rest on a laboratory guide [8].
- **G5.** Onset temperatures are definition-dependent (first
  self-heating vs trigger vs peak) and cell-specific; Samsung 50E
  cathode composition unverified from datasheet material read [21].
- **G6.** Gas yields are mostly single-cell, inert-atmosphere,
  permanent-gas measurements [15][16]; whole-pack gas in air with
  vapours, combustion, HF, and burning soft materials is unmeasured.
- **G7.** Heat release per Wh varies with chemistry, format, SoC, and
  method [18]; small-cell calorimetry may not scale to the chosen pack.
- **G8.** Barrier thickness results are setup-specific [28]; no data
  for cells inside a flexing, warm, insulated soft-tissue analogue.
- **G9.** Off-gas warning time is abuse-mode dependent [29]; false
  positives from body materials and puncture-case performance unknown.
- **G10.** Hot-swap connector limits, charge-in-contact criteria,
  fall/crush severities, IP rating (IEC 60529 unread), and a primary
  lithium-plating source are all outstanding.
- **G11.** No official incident base rate exists for humanoid-robot
  packs; §6 is analogy.
- **G12.** EU treatment of split ≤5 kg modules, removable packs, and
  product-safety law beyond Regulation (EU) 2023/1542 needs legal
  review before product decisions [10].

### 7.3 Bench experiments (cheap, no pack burning)

- **E1. Insulated thermal soak.** Resistive dummy pack at normal and
  fault heat loads inside a torso analogue; map cell, module, and skin
  temperatures and cooling paths.
- **E2. BMS fault injection.** Cell simulator/bench supply: over/under-
  voltage, overcurrent, thermistor open/short, balancing failure,
  charger overvoltage. Verify autonomous disconnect and second-level
  permanent disable [26].
- **E3. Cold-charge gating.** Cold plate/chamber; verify charge inhibit
  or derate at the datasheet minimum from the coldest-cell sensor
  [21][22].
- **E4. Connector endurance.** Dummy load: contact resistance,
  temperature rise, inrush/precharge, partial insertion, interlock
  behaviour. No live-pack short-circuit tests outside a lab.
- **E5. Enclosure ingress.** Empty/dummy module splash/spray/immersion
  analogue with dye tracing and insulation-resistance checks. Never
  immerse a live lithium pack as a home experiment.
- **E6. Dummy-pack drop/crush screening.** Inert mass/volume analogue in
  the body structure; measure deformation and load paths at §1 fall
  energies.
- **E7. Off-gas false-positive survey.** Sensor exposed to skin, heater,
  adhesive, and cleaning-material vapours in a small chamber with safe
  surrogates only [29].
- **E8. Vent-path flow test.** Inert gas/smoke surrogate in a dummy
  module; verify routing away from contact zone and no envelope
  pressurisation.
- **E9. Interconnect fatigue.** Flex/vibration cycling of busbars, sense
  leads, and fusible links with continuity/resistance monitoring.
- **E10. Ageing and SoC-ceiling study.** Cycle a small representative
  module within datasheet limits at candidate charge ceilings; log
  capacity, impedance, temperature spread, balancing behaviour; derive
  retirement criteria.

**Outsource to an accredited test laboratory, without exception:**
single-cell thermal runaway, nail penetration, crush, and overcharge to
failure; module propagation testing; UL 9540A-style cell/module
characterisation [7]; UN 38.3 type testing [8]; IEC 62619/UL 2271 abuse
tests [2][4]. Any test intended to vent, ignite, or rupture a lithium
cell or pack is not a home or workshop experiment.

## 8. What this document does not establish

This note establishes no compliance or certification; substitutes for no full text, hazard analysis, technical file, or lab testing; validates no specific cell, module, barrier, connector, or charger; and makes neither contact charging, unattended charging, nor operating a damaged pack acceptable. Estimates are bounding calculations under stated assumptions, not predictions.

## Sources

[1] IEC, "IEC 62133-2:2017," IEC Webstore catalogue/abstract.
https://webstore.iec.ch/en/publication/32662
[2] BSI Knowledge, "BS EN IEC 62619:2022 — safety requirements for
secondary lithium cells and batteries for industrial applications,"
catalogue/scope page.
https://knowledge.bsigroup.com/products/secondary-cells-and-batteries-containing-alkaline-or-other-non-acid-electrolytes-safety-requirements-for-secondary-lithium-cells-and-batteries-for-use-in-industrial-applications-2
[3] U.S. FDA Recognized Consensus Standards entry reproducing the
scope/abstract of UL 2054 Third Edition (17 Nov 2021), Household
and Commercial Batteries.
https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=45758
[4] Standards Council of Canada, notice of intent for
ANSI/CAN/UL/ULC 2271, Standard for Safety for Batteries for Use in
Light Electric Vehicle (LEV) Applications, with scope text.
https://scc-ccn.ca/standards/notices-of-intent/ulc-standards/standard-safety-batteries-use-light-electric-vehicle-lev
[5] UL Solutions, "Panasonic Receives UL's First e-Bike Electrical System
Safety Certification" (UL 2849).
https://www.ul.com/news/panasonic-receives-uls-first-e-bike-electrical-system-safety-certification
[6] UL Solutions, "Battery Module and Pack Testing" (UL 2271, UL 2580,
UL 9540 service descriptions).
https://www.ul.com/services/battery-module-and-pack-testing-manufacturers
[7] UL Solutions, "UL 9540A Test Method."
https://www.ul.com/services/ul-9540a-test-method
[8] cetecom advanced, "UN 38.3 Testing — Lithium Battery Transport,"
test-laboratory guide.
https://cetecomadvanced.com/en/professional-article/testing-according-safe-lithium-ion-batteries-in-transport/
[9] IEEE Standards Association, "IEEE 1725, Standard for
Rechargeable Batteries for Cellular Telephones," abstract page.
https://standards.ieee.org/findstds/standard/1725-2011.html
[10] Regulation (EU) 2023/1542 concerning batteries and waste
batteries, EUR-Lex (consolidated text read; Official Journal text
linked).
https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1542
[11] ISO, "ISO 13482, Robotics — Safety requirements for service
robots," catalogue page, edition 2 under publication.
https://www.iso.org/standard/83498.html
[12] UL Standards & Engagement, "Introducing the Standard for Safety
for Automated Mobile Platforms" (UL 3100).
https://ulse.org/news/ul-standards-engagement-robotics-introducing-standard-safety-automated-mobile-platforms-amps/
[13] Golubkov et al., thermal-runaway experiments on commercial 18650
LFP and NCA cells, RSC Advances 2015.
https://pubs.rsc.org/en/content/articlelanding/2015/ra/c5ra05897j
[14] Barkholtz et al., multi-scale thermal stability of commercial
18650 cells (OSTI record).
https://www.osti.gov/pages/servlets/purl/1559489
[15] "The Effects of Cell Chemistry, State of Charge, and Abuse Method
on Gas Generation in Lithium-Ion Batteries," Batteries 2025, 11, 320.
https://www.mdpi.com/2313-0105/11/9/320
[16] Howard et al., "Comprehensive Study of the Gas Volume and
Composition Produced by Different 3–230 Ah Lithium Iron Phosphate
(LFP) Cells…," Batteries 2025, 11, 267.
https://www.mdpi.com/2313-0105/11/7/267/pdf
[17] Larsson et al., "Toxic fluoride gas emissions from lithium-ion
battery fires," Scientific Reports 2017.
https://www.nature.com/articles/s41598-017-09784-z?error=cookies_not_supported
[18] Colella et al., "Energy Release Quantification for Li-Ion
Battery Failures," In Compliance Magazine (fractional thermal
runaway calorimetry; NASA 21700 tabulation as reported there).
https://incompliancemag.com/energy-release-quantification-for-li-ion-battery-failures/
[19] "Thermal runaway propagation in large-format lithium-ion cells"
https://www.sciencedirect.com/science/article/abs/pii/S030438941930398X
[20] Zhong et al., 18650 module thermal-runaway propagation, Journal of
The Electrochemical Society.
https://iopscience.iop.org/article/10.1149/2.0461809jes/pdf
[21] Samsung SDI, INR21700-50E datasheet (vendor-hosted PDF).
http://www.aeroelectric.com/Mfgr_Data/Batteries/LithiumCells/Samsung/INR21700-50E.pdf
[22] EVE LF280K 280 Ah LiFePO4 cell, vendor specification page.
https://battcrate.com/products/cells/eve-lf280k-280ah-lifepo4-cell/
[23] 32140 LiFePO4 15 Ah cell, vendor specification page.
https://coremax-tech.com/product/32140-lifepo4-battery-15ah/
[24] A123/Lithium Werks ANR26650M1-B datasheet (vendor-hosted PDF).
https://www.nkon.nl/amfile/file/download/file/169/product/6039/
[25] Toshiba, SCiB high-energy cells product page.
https://www.global.toshiba/ww/products-solutions/battery/scib/product-next/product/cell/high-energy.html
[26] Texas Instruments, BQ76952 3-series to 16-series battery
monitor and protector, product page and datasheet (Permanent Fail
/ FUSE behaviour).
https://www.ti.com/product/BQ76952?HQS=null-null-ve-ve_gen-vanity-pf-bq76952-kr
[27] EP 2416405 A1, fusible cell interconnect patent publication.
https://patentimages.storage.googleapis.com/1a/91/8e/76b6a27ba3e02e/EP2416405A1.pdf
[28] "Study on the Blocking Effect of Aerogel Felt Thickness on
Thermal Runaway Propagation of Lithium-Ion Batteries," Fire
Technology 2023, 59, 381–399 (abstract record).
https://www.mbrl.ae/web/guest/asset-details?documentId=summon____FETCH-LOGICAL-c319t-e5d75d8d14c4e3552bfc30a1771cc1f61a8a2e950e15991ec0735cbd2d9e41e73
[29] FM, "What Businesses Should Know About Lithium-Ion Off-Gas
Detection," research summary.
https://www.fm.com/insights/what-businesses-should-know-about-lithium-ion-off-gas-detection
[30] U.S. CPSC, lithium-ion batteries preliminary regulatory analysis
https://www.cpsc.gov/s3fs-public/LithiumIonBatteriesPreliminaryRegulatoryAnalysis.pdf?VersionId=HosHY3jKbufW4t8hsX.Htpj7SDC4Jss2
[31] U.S. CPSC, "CPSC Urges Consumers to Not Buy or Use 'Universal'
https://www.cpsc.gov/Newsroom/News-Releases/2024/CPSC-Urges-Consumers-to-Not-Buy-or-Use-Universal-Chargers-with-Micromobility-Products-Due-to-Fire-Hazard
[32] Renewable Energy World, "APS Completes Investigation Following
2019 Battery Storage Fire Disaster" (secondary reporting of the
APS/DNV investigation).
https://www.renewableenergyworld.com/energy-storage/battery/aps-completes-investigation-following-2019-battery-storage-fire-disaster/
