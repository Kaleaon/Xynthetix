# TCP Deep Dive — Twisted & Coiled Polymer (Coiled Nylon) Artificial Muscles

**Date:** 2026-12-07 (Monday — artificial muscles)
**Status:** research note, sourced. Artificial-muscles workstream backlog item: "TCP / coiled nylon: fabrication, strain/force data, thermal efficiency and cooling limits." Companion to [artificial-muscle-landscape.md](artificial-muscle-landscape.md) and [knee-extensor-problem.md](knee-extensor-problem.md); it deepens the TCP rows of both and does not repeat them. Every quantitative claim below is cited to a source that was opened and read for this note; back-of-envelope arithmetic is labelled *[computed]*, with its assumptions stated. Where the literature disagrees with itself, the disagreement is reported, not smoothed over.

## 1. The physics in one paragraph

A TCP muscle starts as an ordinary high-strength polymer fibre — fishing line or sewing thread — whose polymer chains are highly oriented along the fibre. Heated, the chains contract along the fibre and the fibre expands radially (large, anisotropic thermal expansion); an uncoiled nylon 6,6 fibre contracts up to ~4% on heating, about the same as a commercial NiTi wire [1]. Twist insertion converts that small axial contraction into a large one: the fibre is twisted until it coils on itself (self-coiling) or is coiled around a mandrel, and the coil geometry amplifies the fibre's untwisting torque into tensile stroke [1]. Two chiralities matter. In a **homochiral** muscle the twist direction and the coil handedness agree, and the muscle **contracts** on heating; in a **heterochiral** muscle they oppose, and it **expands** on heating [1]. The stroke/force trade-off is governed by the **spring index** C (coil diameter ÷ fibre diameter): a large-index coil (C = 5.5) gives huge stroke at tiny load, a tight coil (C = 1.1) gives small stroke at high load [1]. The mechanism is thermal, so everything downstream — efficiency, bandwidth, cycle life — is a heat-transfer problem wearing a mechanics costume.

## 2. Fabrication

### 2.1 Precursors

The founding paper's Table 1 is still the best compact fabrication reference, and its numbers are worth quoting whole [1]:

| Precursor | Diameter | Load during coiling | Twist to coil |
|---|---|---|---|
| Nylon 6 monofilament fishing line | 270 µm | 17 MPa | 1,430 turns/m |
| Nylon 6,6 monofilament sewing thread | 127 µm | 16 MPa | 3,020 turns/m |
| Nylon 6,6 silver-plated multifilament sewing thread | 180 µm | 14 MPa | 2,430 turns/m |
| Polyethylene braided fishing line | 130 µm | 37 MPa | 2,270 turns/m |

Twist density is of order **1,400–3,000 turns/m**, rising as the fibre gets finer. The same paper reports precursor fibres from ~25 µm to 1 mm diameter, at a quoted raw-material cost of ~$5/kg (2014) [1]. Later work widens the precursor set considerably: linear low-density polyethylene (LLDPE) monofilament, extruded and drawn 1:5 in-house [2]; polyoxymethylene (POM) blended with thermoplastic polyurethane (TPU), melt-spun, hot-drawn and heat-set [3]; wool yarn functionalised with MXene/cellulose nanofibres [4]; polyester yarn with a thermoresponsive hydrogel [5]. Spectra/UHMWPE appears in the literature as **twisted-string actuator** (TSA) string rather than as a TCP precursor — stiff UHMWPE strings overtwisted into coils reach ~70% strain, but they are motor-twisted, not thermally driven, and are a cousin technology, not a TCP variant (§7.6) [6].

### 2.2 Twist insertion, self-coiling vs mandrel coiling

Two coiling routes exist, and the choice sets the spring index and therefore the stroke/force point (§3).

- **Self-coiling (twist-induced).** The fibre is twisted under a hanging load until it spontaneously coils. The applied load during coiling matters: too little and the fibre snarls; too much and it breaks or will not coil [1]. Coiling loads in the founding paper were 14–37 MPa depending on precursor (§2.1) [1]. Witham et al. (2025) give the most instrumented account: LLDPE monofilament is first **pretrained** into a loose helix (looped around a 1.5 mm rod and pulled through five times, "like curling ribbon with scissors") so coil nucleation is consistent, then twisted on a rheometer with twist, torque, length, force and temperature all measured; it took on average **70 ± 3 revolutions to form each coil**, giving a linear twist density of **1.75 ± 0.08 turns/mm** (pitch 0.57 ± 0.03 mm/turn) and a fibre bias angle of **38 ± 1°** [2]. Twisting and coiling shrank the fibre 33% from its untwisted length and raised its density from 0.96 ± 0.02 to 1.2 ± 0.1 g/cm³ [2].
- **Mandrel coiling.** The twisted fibre is wrapped around a mandrel of chosen diameter and then annealed; this is how large spring indices are reached — the founding paper's 49% contraction came from a nylon 6 fibre with C = 5.5 formed on a mandrel [1]. Mandrel-coiled fishing-line muscles with a nichrome heater (TCPFL(NR)) are the form used in the most recent device papers [7]. Mandrel coiling is also the route for the first POM-fibre muscle, built by "merged/twisted/coiled processes" [3].

Either way, adjacent coils touch immediately after coiling and must be separated — by increasing the applied load or reducing twist — or the muscle cannot contract, because coil contact blocks the stroke [1]. Once coils contact during actuation the muscle's behaviour inverts: it expands instead of contracting, and its nominal tensile modulus rises **24-fold** [1].

### 2.3 Heat-setting / annealing: the step that makes it a muscle

Freshly coiled fibre has "twist liveliness" — it wants to untwist. It is stabilised by preventing end rotation during actuation, by thermal annealing to set the structure, or by torque-balancing through plying (two-ply, Z-twist) [1]. Annealing conditions are material-specific and are reported inconsistently, which is a reproducibility problem (§10, G2):

- LLDPE: anneal at **100 °C for 30 min** with the coil length fixed at its room-temperature length under 2.5 N load [2].
- Nylon: the founding paper states thermal annealing sets the structure but does not give a temperature in the main text [1]. Later nylon work heat-sets during fabrication without always reporting the schedule — the 2024 ultra-long-muscle paper describes a "one-step annealing technique" integrated into continuous preparation, again without a temperature in the abstract [8].
- POM/TPU: melt spinning, hot drawing, then heat setting as part of fibre preparation, before merging/twisting/coiling [3].

**Rule of thumb for the bench (§11):** anneal below the fibre's melting point but above its expected operating temperature, with ends tethered and length fixed; record the schedule, because an unreported anneal is an unrepeatable muscle.

### 2.4 Making it electrically heatable

Bare nylon is an insulator, so Joule heating needs a conductor added by one of four routes [1]:

1. **Conductive precursor thread.** Silver-plated nylon sewing thread (e.g. Shieldex 117/17, §5) is itself the heater [1].
2. **CNT sheet wrapping.** Helically wrapping the fibre or coil in a forest-drawn carbon-nanotube sheet [1].
3. **A separate heater wire.** Nichrome wire co-coiled with the fishing line (TCPFL(NR)) [7], or a metal wire twisted with the fibres whose resistance change also serves as a temperature sensor (§5.3) [9].
4. **Conductive coatings.** Gold electrodes chemically bonded via a thiol (MPTMS) surface treatment [10]; PEDOT-Tos dip-coated layers for light-driven heating [11]; graphene/silver-nanoflower spray coatings for faster heat transfer [12]; graphene–mesoporous-carbon–nickel–PVA coatings on mandrel-coiled muscle [7].

Each route trades heating uniformity against durability: physically coated metal electrodes flake and heat unevenly under cyclic electrothermal loading, while the chemically bonded gold electrode survived 2,000 cycles at >12% strain [10].

### 2.5 Continuous and large-scale preparation

Hand fabrication — one fibre, one hanging weight, one motor — is the field's dirty secret: an exoskeleton study flatly reports that "maintaining quality control on muscle fabrication proved to be challenging" [13]. Two 2024–2025 developments attack this. Li et al. (2024) built the relationship between preparation parameters and actuating performance and demonstrated an efficient continuous method with integrated one-step annealing and on-line performance modulation, producing **ultra-long** TCP muscles and assembling them graphically on heat-resist films into soft-robot demonstrators (butterfly, flower, starfish) [8]. Witham et al. (2025) moved coiling and annealing onto a rheometer so tension, temperature, twist, torque and length are all measured during formation, explicitly so the parameters "can be determined accurately for large-scale production using textile manufacturing equipment" [2]. Neither paper yet reports a factory yield or a costed production line — the gap between "continuous in the lab" and "buyable by the metre" is still open (§8, G6).

### 2.6 The 2025–2026 fabrication shortcuts: large pitch without the multi-step dance

Two 2025–2026 papers change the fabrication picture enough to matter for any new bench programme. Xu et al. (2026) report a **self-induced large-pitch (SLiP)** method: large, stable initial coil pitches produced through a **single-step annealing process**, tuned only by annealing temperature and duration — no mandrel, no multi-step forming [14]. Xu et al. (2025) report a **multilevel helical fabrication scheme** that programmes second- and third-order helical hierarchies and chirality within a single fibre, with a regionally controlled twist method that spatially encodes hierarchy and chirality along one muscle [15]. Both are lab-scale, but they remove the two most fiddly fabrication steps (mandrel sizing and pitch setting) that made TCPs hard to reproduce.

## 3. Performance data

### 3.1 Strain and stress — the headline table

| Muscle / condition | Contraction | Stress / load | Source |
|---|---|---|---|
| Nylon 6,6, C = 1.1, optimal load | 9.3% | 50 MPa optimal load | [1] |
| Nylon 6,6, C = 1.7, optimal load | **21%** | 22 MPa optimal load | [1] |
| Nylon 6, mandrel coil C = 5.5 | **49%** | 1 MPa | [1] |
| Nylon 6,6, coiled, vs NiTi coils | — | 19 MPa vs 1.6 MPa for NiTi | [1] |
| Uncoiled nylon 6,6 fibre, thermal only | up to 4% | — | [1] |
| PE bundle, hydrothermal, 2 Hz | 4.5% | 140 MPa (7.2 kg) | [1] |
| Two-ply silver-plated nylon 6,6, in water, 5 Hz | ~10% | 22 MPa | [1] |
| LLDPE, rheometer-characterised | >40% | >0.3 MPa at rest length; withstands 8 MPa tension | [2] |
| POM/TPU, 14 V, 200× load-to-weight | 40.23% | (low-stress regime; see §3.2) | [3] |
| TCPFL(NR), nichrome heater, 60 mm | 20–42% (coated); max 48% | blocked stress ~10 MPa; max strain at 1.4 MPa | [7] |
| SLiP muscle, 2026 | **95.1%** contractile; 560% tensile (heterochiral) | — (stroke paper; force not headline) | [14] |
| 2nd-order hierarchical, homochiral | 88.1% | 3.6 MPa at 50% contraction (9× 1st-order) | [15] |
| 2nd-order hierarchical, heterochiral | 860.7% elongation | — | [15] |
| MXene wool yarn, photothermal | 83% contraction; >550% elongation (heterochiral) | lifts >3,400× own weight | [4] |
| Gel-yarn composite, RT → 50 °C water | 39% free strain | — | [5] |
| Au-electrode nylon-6 TCP | >12% | lifting 100 g, 2,000 cycles | [10] |
| PEDOT-Tos nylon-6 TCP, NIR light | up to 8.7% | — | [11] |
| Natural skeletal muscle (reference) | ~20% | ~0.3 MPa | [1], [2] |

Three readings of this table. **First, strain and stress trade against each other through the spring index**: 49% comes at 1 MPa and 9.3% at 50 MPa, from the same material family [1]. Any single-number claim ("TCP contracts 49%") that omits the load is meaningless, and the 2025–2026 hierarchical and SLiP results push the strain frontier (88–95% contraction) without yet publishing the matching high-load numbers [14], [15]. **Second, the force numbers are real but small in absolute terms**: the largest single-fibre forces in the literature are tens of newtons at most, and most device papers work in the 0.3–10 N range per muscle (the closed-loop self-sensing demo operated at 0.32–0.51 N [9]; the coated TCPFL(NR) blocked stress of ~10 MPa on a sub-millimetre fibre is a few newtons [7]). Force comes from bundling (§6). **Third, the 2025 LLDPE characterisation is the honest baseline**: >40% contraction, >0.3 MPa at rest length, 8 MPa survivable tension — beating biological muscle statically across the strain range, but with the authors' own caveat that dynamic assessment is still owed [2].

### 3.2 Work capacity and specific power

- **Maximum specific work: 2.48 kJ/kg** for the tightly coiled (C = 1.1) nylon 6,6 muscle — **64× natural muscle** (~40 J/kg) [1]. The same paper's hydrothermal PE muscle delivered 2.63 kJ/kg [1]. A 2016 perspective from the same group rounds this to ">2,000 J/kg" [16].
- **Average mechanical power during contraction: 27.1 kW/kg** — 84× the peak output of mammalian skeletal muscle (0.323 kW/kg) [1]. **Normalised to total cycle time: 5.3 kW/kg** (5.26 kW/kg in the PE hydrothermal demo) [1]. The two power figures differ because the first counts only the contraction phase; quote the 5.3 kW/kg figure when comparing with continuously-rated actuators, and the 27.1 kW/kg figure only for burst contraction.
- **Torsional work: 2.1 kJ/kg** from a twisted-but-uncoiled 860 µm nylon 6 fibre (1 kg lifted 7 mm by rotating a 2.8 mm axle 286°) [1]. Torsional TCPs are a real, separate actuator class, not a curiosity — the 2016 perspective reports torsional actuation spinning a paddle at **>100,000 rpm** [16].
- **Recent figures are lower, and the reason is instructive.** The POM/TPU muscle reports 34.69 J/kg work capacity [3] and the gel-yarn composite 8.8 mJ/g (= 8.8 J/kg) [5] — roughly 70× and 280× below Haines's 2.48 kJ/kg. These are not contradictions: both new muscles were tested at low load ratios (POM at 200× own weight), and specific work scales with the applied stress. The SLiP paper reports maximum specific power **3.5 kW/kg** with a contractile stroke rate of 40%/s [14] — in the same band as Haines's cycle-normalised figure, twelve years on. **The field has not beaten Haines 2014 on specific work; it has beaten it on strain, on fabrication, and on operating temperature.**
- **A negative result worth recording.** Witham et al. found their LLDPE muscle **extended on heating while under 4 MPa stress, performing no positive work** — a load-dependent sign flip that hanging-weight tests (blind to it) would miss, and a warning that TCP force–length behaviour is not monotonic [2].

### 3.3 Cycle life, creep, hysteresis

- **>1 million cycles** at 1 Hz, 20% duty, raising/lowering a 10 g weight (22 MPa nominal stress), driven by a 30 V/cm square wave. Creep was **<2% over 1.2 million cycles**, stroke amplitude negligibly affected, creep rate decreasing with cycling [1]. This is the best cycle-life figure in the soft-actuator field for a thermally driven muscle, and it is the reason TCPs stay in the conversation.
- **Coated TCPFL(NR): >75,000 cycles at 0.1 Hz in air** [7]. Au-electrode TCP: 2,000 cycles at >12% strain [10]. PEDOT-Tos TCP: 3,000 cycles under NIR [11]. Hydrothermal nylon: 1,500 reversible cycles in water [1]. The spread (2,000 to >1,000,000) tracks electrode durability and thermal dose, not the polymer itself.
- **Hysteresis: <1.2 °C** for coiled nylon vs **27 °C** for a NiTi wire muscle, measured at a slow 2 °C/min scan — plus a far more linear temperature dependence [1]. This is TCP's genuine control advantage over SMA: the same input temperature gives the same stroke going up and down.
- **Creep and temperature ceiling are material-specific.** LLDPE creeps irreversibly above **65 °C** at −0.4 strain [2]; nylon's operating band in the founding paper was 20–120 °C [1]. The epoxy-core shell composite proposed in a 2025 finite-element study is explicitly a creep countermeasure, tuned by epoxy volume fraction [17].
- **High-cycle performance is an active 2024–2025 topic**, including a 2024 SSRN preprint titled "High Cycle Performance of Twisted and Coiled Polymer Actuator" — noted here as *not read in full; do not cite its numbers until verified* (§10, G7).

## 4. Thermal efficiency and cooling limits

### 4.1 Efficiency: the ~1% figure, verified

The founding paper measured maximum energy-conversion efficiency during contraction at **1.08% for coiled nylon and 1.32% for coiled polyethylene**, against ~20% for natural muscle, and noted these are "similar to those of commercial shape-memory metals, which can reach 1 or 2%" [1]. No later paper found in this survey reports a materially better electrothermal efficiency for a nylon TCP; the 2024–2026 literature improves strain, temperature range, and cooling, not the thermodynamic conversion. Treat **~1%** as the standing figure for any power budget. The physics is unforgiving: the muscle is a resistor that happens to move. Nearly all input energy becomes heat in the fibre, and the heat must then be removed before the next stroke.

### 4.2 Heating and cooling times — the bandwidth budget

Cycle rate falls with fibre diameter, because heating is fast (power in) and cooling is passive (heat out through a small surface) [1]:

| Condition | Cycle rate / time | Muscle | Source |
|---|---|---|---|
| Air, electrothermal, 1 Hz demo | 1 Hz, 20% duty, >1M cycles | nylon 6,6, ~127–180 µm | [1] |
| Immersed in water | **5 Hz**, ~10% stroke at 22 MPa | two-ply silver-plated 180 µm nylon | [1] |
| In helium | **>7.5 Hz** | 26 µm CNT-wrapped nylon 6,6 | [1] |
| Hydrothermal, silicone tube, fast water flow | 2 Hz, 4.5% at 140 MPa | PE bundle, 4 × 800 µm lines | [1] |
| Fabric air channel, passive (no channel) | cooling **21.71 ± 1.24 s**; heating 3.46 ± 0.71 s | TCA in wearable study | [18] |
| Fabric air channel, miniature pump | cooling **12.54 ± 2.31 s** (−42%); heating 3.76 s (+9%); stroke −28% | same TCA, 10 × 8 mm channel | [18] |
| Graphene/Ag-nanoflower coating, pulsed 40% duty | total cycle time **−38%**; 3× displacement oscillation amplitude | nylon sewing-thread TCA | [12] |
| Coated TCPFL(NR), air | >75,000 cycles at **0.1 Hz** | 60 mm mandrel-coiled | [7] |

Two conclusions. **First, cooling is the bottleneck, by an order of magnitude.** Heating a wearable-scale TCA takes ~3.5 s; cooling it takes ~22 s passively, ~12.5 s with forced air through a fabric channel — and the channel costs 28% of the stroke [18]. A full-stroke cycle for a millimetre-scale wearable muscle is therefore a ~15–25 s affair in air, i.e. **~0.05 Hz**, unless the fibre is very fine (tens of µm, where Haines reached 5–7.5 Hz only in water or helium) [1]. **Second, bandwidth claims must state the medium and the diameter.** "TCP cycles at 5 Hz" (water, 180 µm) and "TCP cycles at 0.05 Hz" (air, wearable scale) are both true and both useless without those qualifiers.

### 4.3 Why cooling dominates, and what helps

The fibre's surface-to-volume ratio falls as diameter grows, while its thermal mass grows with volume — so large fibres heat and cool slowly, and the effect is worse because polymers conduct heat poorly [1]. Published cooling aids, with measured effects:

- **Forced air through fabric channels:** −42% cooling time, at the cost of +9% heating time and −28% stroke (the channel insulates as well as ventilates) [18]. Best channel in the study was 10 mm wide × 8 mm high; performance improved with channel size.
- **Thermally conductive coatings:** graphene + silver nanoflowers cut total cycle time 38% and tripled the displacement oscillation amplitude under 40%-duty pulsed current [12]. A graphene–mesoporous-carbon–nickel–PVA coating cut power consumption 6–9% and extended air operation past 75,000 cycles [7].
- **Liquid immersion:** water gives 5 Hz at 22 MPa [1]; a silicone tube with fast water flow gives 2 Hz at 140 MPa [1]. Effective, but it converts the actuator into a hydraulic system with a pump, seals, and a water supply — the muscle is no longer the system.
- **Helium atmosphere:** >7.5 Hz for a 26 µm fibre [1]. A laboratory curiosity for a body, but a legitimate benchmark for sealed, gas-filled actuator housings.
- **Antagonistic pairing:** two TCPs pulling against each other (flexor/extensor) return the joint without waiting for either muscle to cool — the 2024 Surena-V finger uses this to control joint angle with no steady-state error and no spring or cooling provision at all [19]. This does not raise the cycle rate of either muscle; it removes the need for a passive return stroke.
- **Lowering the operating temperature:** the 2026 gel-yarn composite actuates 39% between room temperature and **50 °C**, against the >80 °C typical of conventional TCPs — a smaller ΔT means less heat to dump per cycle, even though the work density (8.8 J/kg) is far lower [5]. This is the most promising direction for the efficiency-adjacent problem: if the muscle works cooler, the cooling problem shrinks with it.

### 4.4 The heat has to go somewhere

At body scale this is the decisive constraint, worked in §6. In brief: at ~1% efficiency, every joule of mechanical work is accompanied by ~100 J of heat, and a body that insulates its muscles (skin, fur, clothing — all thermal insulators by design) traps that heat. No paper in this survey demonstrates a closed thermal loop for a TCP bundle at human-muscle scale: heat rejection is reported per-fibre, in air, in water, or in helium — never as a system budget inside an insulated body.

## 5. Drive electronics and control

### 5.1 Voltages, currents, resistance

There is no single TCP drive voltage: it scales with heater resistance, which scales with length and with the conductor chosen.

- **Silver-plated nylon thread (the common Joule heater).** Shieldex 117/17 — the yarn used in the 2018 spastic-hand exoskeleton study [13] — is nylon 6.6 plated with 99.9% pure silver, 117 dtex raw / 135 dtex silverised, tenacity ≥48 cN/tex, elongation 24%, and electrical resistivity **<1.5 kΩ/m** ([Shieldex datasheet](https://www.shieldex.de/wp-content/uploads/2021/05/Y-VTT_Datasheet-Shieldex-117-17-V6.pdf)). A 0.5 m muscle of this yarn is therefore <750 Ω before twisting (twisting shortens it and changes the resistance; the as-coiled resistance must be measured, not calculated from the datasheet — §11, E2).
- **Founding-paper drive:** the >1M-cycle muscle was driven by a **30 V/cm square wave, 20% duty, at 1 Hz**, voltage normalised to coil length [1]. Voltage scales with length on this scheme — a point the literature rarely states plainly, with the consequence worked in §6.
- **Nichrome-heater muscle (TCPFL(NR)):** a 60 mm actuator ran at **0.27 A / 2.16 W** (i.e. ~8 V, ~30 Ω) with strain 20–42% depending on load [7]. This is the most bench-friendly drive point in the survey: single-digit volts, sub-amp current, ordinary bench-supply territory.
- **POM/TPU muscle:** maximum strain at **14 V** actuating voltage (fibre length not stated in the abstract — do not scale from this number) [3].
- **Jellyfish robot (Jelly-Z):** thrust and cost of transport were characterised against input current, with a maximum vertical swimming speed of 7.3 mm/s — a system-level drive characterisation, but the abstract does not state the voltage/current values; the full text (open access) is the place to take them from [20].

### 5.2 Control approaches

TCP control is electrothermal control, and the literature has converged on three layers:

1. **Open-loop power shaping.** The 2017 humanoid hand used short high-power pulses for fast finger movements and characterised stroke/force against power magnitude, waveform (pulsed vs square wave) and pulse duration [21]. Pulse-then-hold is the standard trick: overdrive to heat fast, then drop to a holding power.
2. **Model-based feedback.** Luong et al. (2018) built a nonlinear model of a conductive supercoiled polymer actuator (including hysteresis modelling) and a sliding-mode controller; tracking errors were **~10× smaller than a PID controller** on the same one-degree-of-freedom manipulator, and more robust to sensor noise and modelling error [22].
3. **Antagonistic control.** Two TCPs in opposition, one PD controller on joint angle (potentiometer feedback), no spring return and no cooling provision — demonstrated on the Surena-V finger with no steady-state error or oscillations [19]. The force-to-voltage transfer function fitted the data to 88.02% accuracy [19].

### 5.3 Self-sensing: three distinct mechanisms, do not conflate them

- **Resistance thermometry.** The heater wire's resistance changes with temperature; monitoring it gives temperature feedback without an added sensor, though friction between actuator and heater wire can make the temperature–strain relation nonlinear [19]. Zhang et al. (2026) built a full framework on this: temperature self-sensing plus principal-component analysis of input-power vs finger-trajectory data, with a predictive thermal-regulation model and no external temperature sensors; across grasp-maintenance tasks it cut mean fingertip dispersion by **37.5–42.1% in X and 8.1–14.7% in Y** versus open-loop actuation [23].
- **Inductance self-sensing.** Van der Weijde et al. (2019) drove the muscle and simultaneously measured inductance; a model maps inductance to deflection, and with a simple force model estimates both deflection and force — 95% confidence interval **2.14 mm** on deflection (operating range 10–30 mm) and **29.0 mN** on force (range 0.32–0.51 N) [9]. Closed-loop control of a Joule-heated TCP without added sensors was concluded feasible.
- **Strain self-sensing (added sensing layer).** A stretchable optomechanical film integrated into the coil changes colour with strain, read optically; stable over 200 cycles [24]. Gong et al. (2023) used a two-step conductive treatment of commercial yarn to cut resistivity from **172.39 to 1.27 Ω·cm**, with a strain-sensing gauge factor up to **1.5** and good linearity for stretch, pressure and actuation-sensing [25]. These sense *strain*, not temperature — the complementary channel to resistance thermometry, and the combination (temperature + strain) is what a real controller wants.

## 6. Suitability at human-muscle scale

Reference demand from [knee-extensor-problem.md](knee-extensor-problem.md): one knee at 100 kg body mass, 200 Nm reference peak, **4,348 N** tendon force at the measured 46 mm patellar-tendon moment arm, **96 mm** tendon excursion, **~200 J** per knee extension.

### 6.1 The paper pass

- **Force:** at 22 MPa (the C = 1.7 optimal load [1]), area = 4,348 N ÷ 22×10⁶ Pa = **198 mm²** of fibre cross-section *[computed]* — a solid bundle ~16 mm in diameter. At the 50 MPa tight-coil point it is 87 mm²; at the 19 MPa figure, 229 mm² *[computed]*.
- **Mass:** at 2.48 kJ/kg specific work, 200 J needs **81 g of fibre** *[computed]* — the same figure the knee note derived.
- **Stroke:** at 21% strain the bundle rest length for 96 mm is **457 mm** — it fits a thigh (400–450 mm) only borderline, exactly as the knee note found *[computed]*.
- **Single-fibre forces** *[computed from §3]*: an 860 µm nylon 6 line gives ~12.8 N at 22 MPa (→ ~340 fibres for one knee); a 180 µm silver-plated thread gives ~0.56 N (→ ~7,800 fibres); a 127 µm sewing thread gives ~0.28 N (→ ~15,500 fibres). Bundling is not optional, and the bundle's heater wiring, cooling paths, and failure tolerance scale with the fibre count.

### 6.2 The thermodynamic veto, quantified

At the measured 1.08% efficiency [1], one 200 J knee extension needs 200 ÷ 0.0108 ≈ **18.5 kJ of electrical input, of which ~18.3 kJ becomes heat in the muscle** *[computed]*. Walking at one extension per second per knee, that is **~18.5 kW of heat per knee** to reject — against a human body whose whole metabolic output is ~100 W at rest and ~1 kW at peak exercise. Even the *cooling time* fails independently of the power: a wearable-scale TCA needs 12.5 s of forced-air cooling per full stroke [18], against a ~1 s gait cycle. The hierarchical modelling paper (2026) claims volumetric energy density is scale-invariant with bundle radius — force scales linearly by upsizing without efficiency loss [26] — but that is a *modelling* result, and scale-invariant efficiency at 1% is still 1%.

**The stroke/force trade-off bites a second time at knee scale.** The 49% strain that makes TCP look thigh-fitting is available only at 1 MPa [1]; at that stress the same 198 mm² bundle produces 198 N, i.e. ~9 Nm — not a knee. The 21% / 22 MPa point is the honest design point, and it is the one that needs 457 mm *[computed]*.

### 6.3 What TCP can and cannot do at body scale

| Role | Verdict | Reason |
|---|---|---|
| Knee / hip prime mover | **No** | 18.5 kJ heat per extension; ~0.05 Hz full-stroke bandwidth in air; 457 mm at the honest design point |
| Finger / hand flexor | **Yes — demonstrated** | 2017 TCP hand (16 DOF) [21]; 2024–2026 antagonistic fingers [19]; 2026 self-sensing hand [23] |
| Posture / trim / slow holding | **Plausible** | High force density, low duty; heat budget tolerable if actuations are minutes apart |
| Torsional actuators (wrists, neck, tails) | **Plausible** | 2.1 kJ/kg torsional work [1]; >100,000 rpm paddle [16]; low absolute force needed |
| Skin / textile actuation (porosity, compression) | **Yes — demonstrated** | Breathing textiles, window shutters [1], [16]; compression stocking with 0.6 mm TCPAs (secondary report — see §10, G8) |
| Underwater actuators | **Yes — demonstrated** | 5 Hz in water [1]; Jelly-Z swims at 7.3 mm/s on TCPFL [20]; water is the coolant |
| Fast cyclic joints (gait, running) | **No** | Cooling-limited to ~1–2 Hz even in ideal media for small fibres; ~0.05 Hz at wearable scale in air |

The knee note's verdict stands and is now quantified: **TCP passes on paper and fails on thermodynamics; it gets one small experiment, not a design slot** [knee-extensor-problem.md §3, §5]. The experiment that matters is the heating/cooling loop at finger scale, not a bigger bundle.

## 7. Variants

### 7.1 Self-sensing TCP — §5.3. Three mechanisms (resistance thermometry, inductance, added strain-sensing layers), all demonstrated, none yet standardised. The 2026 self-sensing hand framework is the most complete system-level demonstration [23].

### 7.2 Moisture- and humidity-driven TCP

Nylon absorbs water, and the founding paper already drove a nylon muscle hydrothermally (1,500 cycles in water) while noting polyethylene needs a surfactant to wet [1]. The 2016 perspective explicitly lists smart textiles that change breathability in response to temperature **and moisture** as a target application [16]. The strongest recent result is the MXene-functionalised wool yarn (2024): <1 wt% MXene/cellulose-nanofibre composite in self-plied twisted wool, lifting **>3,400× its own weight under moisture and photothermal stimulation**, with homochiral/heterochiral coils giving >550% elongation or 83% contraction [4]. Moisture actuation is slow (sorption/desorption kinetics) and environment-dependent — a feature for clothing, a bug for a joint — but it is the only TCP drive that needs no electrical power at the muscle.

### 7.3 Light-driven TCP

PEDOT-Tos-coated nylon-6, driven by a small NIR LED array: up to 8.7% strain, reversible, 3,000 cycles, remote control with no wiring to the muscle and no electromagnetic interference [11]. The MXene wool yarn is also photothermally driven [4]. Light drive trades the heater wire for line-of-sight and an LED power budget; it is attractive for skin-surface actuators and useless inside a body.

### 7.4 TCP in braided, knitted and woven structures

The founding paper already wove TCPs: a **braid of 32 two-ply coiled 102 µm fibres** (Fig. 1D) and actuating textiles whose porosity changes with temperature [1]. The 2026 review by He et al. gives this a framework: a four-tier hierarchy (fibre → yarn → fabric → system) and a systematic account of how woven, knitted, braided and non-woven architectures amplify, redirect or constrain the intrinsic stroke and force of TCPAs and other active polymers, with wearability, durability and system integration named as the grand challenges [27]. For Xynthetix this is the direct bridge to the braiding workstream: a TCP *inside* a braid is a tendon that contracts; a braid *of* TCPs is a muscle with built-in load sharing; a knitted TCP sheet is a variable-porosity skin. None of the three has a published force/stroke characterisation at the fabric level in this survey — that is a gap, not a result (§10, G5).

### 7.5 Hierarchical and large-pitch TCP — §2.6, §3.1. SLiP (95.1% contraction, single-step anneal) [14] and programmable helical hierarchy (88.1% contraction, 9× payload, 860.7% heterochiral elongation) [15] are the two most important TCP papers since 2014 for Xynthetix purposes, because they attack fabrication complexity and the stroke/payload trade-off respectively. Both are 2025–2026 and neither yet reports cycle life at the new geometries.

### 7.6 Cousins and spin-offs

- **Overtwisted twisted-string actuators (TSAs):** uniform coils formed by overtwisting give ~70% strain (stiff UHMWPE) and ~60% (compliant supercoiled polymer), >2× regular twisting, demonstrated in a robotic bicep [6]. Motor-twisted, not thermally driven — include in any TSA comparison, do not quote as TCP data.
- **Twistocaloric cooling:** the same twisted/coiled fibres, run in reverse as a cooling cycle — Wang et al., *Science* 2019, on natural rubber, polyethylene and NiTi fibres [28]. The twistocaloric effect is the thermodynamic mirror of TCP actuation, and it is the reason a TCP bundle is also, unavoidably, a heat pump you did not ask for.
- **TCP-driven soft robots:** Jelly-Z jellyfish (7.3 mm/s, 0.05 body lengths/s, first TCPFL jellyfish robot) [20]; a predictive ventricle-pump framework driven by TCPAs, validated against a circulatory loop [29]; butterfly/flower/starfish demonstrators from ultra-long muscles [8].

## 8. Commercial availability

**No vendor selling finished TCP actuators was found in this survey (December 2026).** What is buyable is the *precursor stack*: nylon fishing line and sewing thread (commodity, ~$5/kg quoted 2014 [1]); silver-plated nylon yarn (Shieldex 117/17 and siblings, sold by the cone for e-textiles — §5.1); nichrome wire (commodity). The nearest commercial neighbours are *not* TCP: Delta Robotics sells ThermoFlex, a Nitinol SMA artificial muscle (Mk.I kit, lifts 25 lbs in under 2 s, USB-C/CAN, Python API) — shape-memory alloy, not coiled polymer ([RobotToday supplier page](https://robottoday.com/suppliers-discovery/delta-robotics)). Industrial interest is visible in patent filings — US patent application US20250153639A1 covers a mandrel-coiled TCPFL actuator for side-mirror/backup-camera position control ([PatSnap record](https://eureka.patsnap.com/patent/US20250153639A1)) — but a filing is not a product. **Working assumption for the programme: TCPs are a make-it-yourself actuator. Budget fabrication labour and quality control, not a purchase order.** If a vendor appears, the test is whether they sell a *characterised muscle* (force/stroke/cycle-life datasheet) or just the precursor yarn.

## 9. Xynthetix implications

1. **The knee verdict is unchanged and now quantified.** 81 g of fibre and 198 mm² pass on paper; 18.5 kJ of heat per extension and a 12.5 s cooling time veto it. Do not put TCP in a knee design. The knee note's "one small experiment, not a design slot" stands [knee-extensor-problem.md §5].
2. **Fingers and hands are the right first TCP system.** Three independent demonstrations (2017 hand [21], 2024 antagonistic finger [19], 2026 self-sensing hand [23]) plus the cheapest possible fabrication make a TCP finger the programme's lowest-cost actuator experiment. The antagonistic pair is the key design choice: it removes the spring return and the cooling wait for the return stroke.
3. **Adopt the 2025–2026 fabrication methods, not the 2014 hand method.** SLiP single-step annealing [14] and the Witham rheometer-characterised protocol [2] are the reproducible routes; the 2018 exoskeleton paper's quality-control warning [13] is what happens without them. Any bench programme should replicate Witham's measured protocol first (LLDPE, 100 °C / 30 min anneal, 1.75 turns/mm) and only then vary parameters.
4. **The thermal experiment is the programme's TCP priority, and it is cheap.** One muscle, one thermocouple, one load cell, still air vs forced air vs water: measure heating time, cooling time, stroke and efficiency. It answers whether any TCP role beyond fingers is worth pursuing, and it costs less than a single motor.
5. **TCP belongs in the textile programme, not just the muscle programme.** Braided TCP tendons and knitted TCP skins connect directly to the `.braid` spec and the sleeve work; the fabric-level force/stroke characterisation does not exist yet in the literature, so the programme can originate it (§10, G5).
6. **Correct the record.** The knee note says "the newest TCP paper found (November 2026) is an antagonistic TCP finger (arXiv 2611.37099)". That is now superseded: the newest TCP papers are Xu et al. SLiP (Feb 2026) [14], Zhang et al. self-sensing hand (Sep 2026) [23], and Aloko et al. gel-yarn (Nov 2026) [5]. The knee note should be patched on the next verification pass.
7. **Do not budget TCP efficiency above 1%.** No later paper improves it. Any system power budget that assumes better is wrong.
8. **Safety note for bench work.** Operating temperatures of 80–120 °C in a wearable, plus silver-plated yarns at tens of volts over tens of centimetres, mean burn and short-circuit hazards that a finger-scale experiment must design around (insulation, current limiting, temperature cut-out) — see [safety-standards-personal-robots.md](safety-standards-personal-robots.md) for the programme's safety frame.

## 10. Gaps

- **G1 — No efficiency improvement in a decade.** 1.08% (nylon) / 1.32% (PE) from 2014 [1] still stands. Is there a fundamental thermodynamic ceiling for electrothermal TCPs, or has nobody tried a low-temperature, high-strain material combination at high load? The gel-yarn result (50 °C operation [5]) suggests the temperature axis is underexplored.
- **G2 — Annealing schedules are under-reported.** Nylon heat-setting temperatures are routinely omitted from methods sections. A compiled table of precursor × anneal temperature × time × resulting creep would be immediately useful and does not exist.
- **G3 — No bundle-scale thermal data.** Every cooling figure is per-fibre in air/water/helium. A 340-fibre knee-scale bundle's heating uniformity, hot spots, and cooling time have never been measured — and the bundle's interior fibres cannot be air-cooled at all.
- **G4 — No standard test protocol.** Stroke, stress, work and cycle life are reported at wildly different loads, temperatures, duty cycles and media, which is why §3.1 needs a table with conditions attached to every number. Witham et al. (2025) propose a rheometer-based protocol [2]; it has not been adopted as a standard.
- **G5 — No fabric-level characterisation.** Braided/knitted/woven TCP assemblies have no published force/stroke/efficiency data at the fabric level [27]. The programme's braiding workstream is positioned to originate this.
- **G6 — No commercial supply chain.** No vendor sells a characterised TCP muscle (§8). The cost of fabrication labour and QC at volume is unmeasured.
- **G7 — High-cycle claims need verification.** A 2024 SSRN preprint on high cycle performance was found but not read in full; its numbers are not used in this note. The >1M-cycle figure [1] is for one small muscle at 20% duty — cycle life at high duty, high load, and large diameter is unmeasured.
- **G8 — Secondary-source claims not verified.** An active-compression stocking using 0.6 mm TCPAs was seen only in a secondary summary; the primary paper was not located in this pass. Do not cite it until found.
- **G9 — Force at mid-stroke for bundled muscles.** Single-fibre force–stroke curves exist; bundled-muscle force collapse with stroke (the DMSP-10 problem in the knee note) has no TCP equivalent measurement.
- **G10 — Long-term ageing.** Nylon absorbs water and creeps; the POM result (94.11% strain retention in alkali vs 53.56% for nylon 6,6 [3]) hints at a durability story that has not been run as a head-to-head ageing study.

## 11. Cheap bench experiments

- **E1 — The thermal loop (the decisive one).** One silver-plated nylon 6,6 muscle (Shieldex 117/17, §5.1), one hanging load, one thermocouple, one ruler/load cell. Drive at fixed power; record heating time, cooling time, stroke, and input energy per cycle in still air, forced air, and water. Cost: yarn + a bench supply. Answers whether the cooling veto is as bad at finger scale as the literature says.
- **E2 — Resistance map.** Measure resistance per metre of Shieldex 117/17 before twisting, after twisting, after coiling, and hot vs cold. The datasheet gives <1.5 kΩ/m for the raw yarn only; the as-coiled, hot resistance is the number a drive circuit actually needs, and it is not in the literature.
- **E3 — Replicate Witham.** LLDPE monofilament, pretrain, twist to 1.75 turns/mm, anneal 100 °C for 30 min at fixed length [2]. If the replication hits >40% contraction and >0.3 MPa at rest length, the bench protocol is sound; if not, the failure mode is itself the finding.
- **E4 — Antagonistic finger.** Two TCPs, one flexor, one extensor, PD control on a potentiometer, following [19]. Tests the only return-stroke solution that does not wait for cooling.
- **E5 — SLiP pitch ladder.** One precursor, one anneal step, varying only annealing temperature and duration per [14]; map pitch vs contractile strain. Tests whether the 2026 shortcut reproduces on the bench.
- **E6 — Braided TCP tendon.** Three two-ply TCPs braided to the `.braid` spec; measure bundle force/stroke vs the sum of singles. First fabric-level TCP data point in the programme (G5).

## Sources

All URLs below were opened and read on 2026-12-07 (paper PDFs, PubMed records, arXiv abstracts/full text, vendor datasheets, or supplier pages). Figures marked *[computed]* are arithmetic from cited figures, not measurements.

1. Haines et al. 2014, *Science* 343:868–872, "Artificial muscles from fishing line and sewing thread" — paper PDF: http://fennetic.net/irc/ray_baughman_coiled_monofilament_fishing_line_actuator_muscle.pdf ; DOI: https://doi.org/10.1126/science.1246906 ; PubMed: https://pubmed.ncbi.nlm.nih.gov/24558156/
2. Witham et al. 2025, *Adv. Intell. Syst.* 7(2):2400334, "Coil Formation and Biomimetic Performance Characterization of Twisted Coiled Polymer Artificial Muscles" — PMC full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11951852/ ; PubMed: https://pubmed.ncbi.nlm.nih.gov/40162039/
3. Kong, Zhao & Ye 2025, *Small* 21(30):e2502065, "A Novel Polyoxymethylene Fiber-Based Artificial Muscle Enabled Stable Actuating Behavior" — PubMed: https://pubmed.ncbi.nlm.nih.gov/40420742/
4. Zhan et al. 2024, *Adv. Sci.* 11(25):e2402196, "Dual-Responsive MXene-Functionalized Wool Yarn Artificial Muscles" — PubMed: https://pubmed.ncbi.nlm.nih.gov/38650164/
5. Aloko, Spinks & Foroughi 2026, *Macromol. Rapid Commun.* 47(21):e70432, "Thermoresponsive Gel-Yarn Composites Enable Low-Temperature Tensile Actuation in Twisted and Coiled Polymer Artificial Muscles" — PubMed: https://pubmed.ncbi.nlm.nih.gov/42743417/
6. Konda, Bombara & Zhang 2023, *Soft Robotics* 10(4):760–769, "Overtwisting and Coiling Highly Enhance Strain Generation of Twisted String Actuators" — PubMed: https://pubmed.ncbi.nlm.nih.gov/37192497/
7. Matharu, Song, Gandhi & Tadesse 2024, *Biomimetics* 9(8):458, "Fabrication and Characterization of Graphene-Mesoporous Carbon-Nickel-Poly(Vinyl Alcohol)-Coated Mandrel-Coiled TCP(FL)(NR) Artificial Muscle" — PubMed: https://pubmed.ncbi.nlm.nih.gov/39194437/
8. Li, Cheng & Wu 2024, *Soft Robotics* 11(3):519–530, "Effective On-Line Performance Modulation and Efficient Continuous Preparation of Ultra-Long Twisted and Coiled Polymer Artificial Muscles for Engineering Applications" — PubMed: https://pubmed.ncbi.nlm.nih.gov/38190210/
9. van der Weijde, Vallery & Babuška 2019, *Soft Robotics* 6(5):621–630, "Closed-Loop Control Through Self-Sensing of a Joule-Heated Twisted and Coiled Polymer Muscle" — PubMed: https://pubmed.ncbi.nlm.nih.gov/31145024/
10. Yun et al. 2022, *Polymers* 14(17):3601, "A Thermo-Mechanically Robust Compliant Electrode Based on Surface Modification of Twisted and Coiled Nylon-6 Fiber for Artificial Muscle with Highly Durable Contractile Stroke" — PubMed: https://pubmed.ncbi.nlm.nih.gov/36080677/
11. Hwang et al. 2022, *Polymers* 14(3):432, "A NIR-Light-Driven Twisted and Coiled Polymer Actuator with a PEDOT-Tos/Nylon-6 Composite for Durable and Remotely Controllable Artificial Muscle" — PubMed: https://pubmed.ncbi.nlm.nih.gov/35160422/
12. Piao & Suk 2020, *Sci. Rep.* 10:17553, "Graphene/silver nanoflower hybrid coating for improved cycle performance of thermally-operated soft actuators" — PubMed: https://pubmed.ncbi.nlm.nih.gov/33067504/
13. Bahrami & Dumond 2018, *EMBC* 2018:1853–1856, "Testing of Coiled Nylon Actuators for Use in Spastic Hand Exoskeletons" — PubMed: https://pubmed.ncbi.nlm.nih.gov/30440757/
14. Xu et al. 2026, *Bioinspir. Biomim.* 21(1), "Self-induced large pitch artificial muscles with giant stroke for soft robotic applications" — PubMed: https://pubmed.ncbi.nlm.nih.gov/41529407/
15. Xu et al. 2025, *ACS Appl. Mater. Interfaces* 17(51):70059–70070, "Programmable Helical Hierarchy in Coiled Polymer Artificial Muscles" — PubMed: https://pubmed.ncbi.nlm.nih.gov/41363095/
16. Haines et al. 2016, *PNAS* 113(42):11709–11716, "New twist on artificial muscles" — PubMed: https://pubmed.ncbi.nlm.nih.gov/27671626/
17. "Actuation mechanisms in twisted and coiled polymer actuators using finite element model" (2025, arXiv:2501.02710) — modelling study; CTE-anisotropy mechanism and epoxy-core creep countermeasure — https://arxiv.org/abs/2501.02710
18. Lizotte & Trejos 2022, *Front. Rehabil. Sci.* 3:1016355, "Active cooling of twisted coiled actuators via fabric air channels" — PubMed: https://pubmed.ncbi.nlm.nih.gov/36530795/
19. "Control of a Biomimetic Robotic Finger Using Antagonistic Twisted and Coiled Polymer Actuators: Simulation and Experimental Validation" (ICRoM 2024; arXiv:2611.37099) — full text read — https://arxiv.org/abs/2611.37099
20. Matharu et al. 2023, *Sci. Rep.* 13:11086, "Jelly-Z: swimming performance and analysis of twisted and coiled polymer (TCP) actuated jellyfish soft robot" — PubMed: https://pubmed.ncbi.nlm.nih.gov/37422482/
21. Wu et al. 2017, *Bioinspir. Biomim.* 12(2):026004, "Compact and low-cost humanoid hand powered by nylon artificial muscles" — PubMed: https://pubmed.ncbi.nlm.nih.gov/28157716/
22. Luong et al. 2018, *Soft Robotics* 5(2):190–203, "Nonlinear Tracking Control of a Conductive Supercoiled Polymer Actuator" — PubMed: https://pubmed.ncbi.nlm.nih.gov/29189106/
23. Zhang et al. 2026, *Bioinspir. Biomim.* 21(5), "Integrated bio-inspired synergistic framework with self-sensing control for anthropomorphic coordination of TCP-driven hands" — PubMed: https://pubmed.ncbi.nlm.nih.gov/42526499/
24. "Study on the Twisted and Coiled Polymer Actuator with Strain Self-Sensing Ability" (2020, *ACS Appl. Mater. Interfaces*) — abstract via Crossref — https://doi.org/10.1021/acsami.0c01179 ; PubMed: https://pubmed.ncbi.nlm.nih.gov/32141730/
25. Gong et al. 2023, *Polymers* 15(3):552, "Self-Aware Artificial Coiled Yarn Muscles with Enhanced Electrical Conductivity and Durability via a Two-Step Process" — PubMed: https://pubmed.ncbi.nlm.nih.gov/36771853/
26. "Mechanics of hierarchical twisted and coiled polymer artificial muscles: Decoupling force from kinematic limits" (2026, arXiv:2602.06067) — modelling study — https://arxiv.org/abs/2602.06067
27. He, Yu & Fei 2026, *Polymers* 18(15):1881, "Polymer-Driven and Hybrid Actuation Fabrics: Integrating Responsive Polymeric Materials and Hierarchical Textile Architectures" — PubMed: https://pubmed.ncbi.nlm.nih.gov/42589810/
28. Wang et al. 2019, *Science* 366:216–221, "Torsional refrigeration by twisted, coiled, and supercoiled fibers" — DOI: https://doi.org/10.1126/science.aax6182 ; PubMed: https://pubmed.ncbi.nlm.nih.gov/31601765/
29. "A Predictive Design Framework for a Soft Robotic Ventricle using Contractile Actuators" (2026, arXiv:2609.09706) — TCPA-driven ventricle pump, AWK3 model — https://arxiv.org/abs/2609.09706
30. Zhou et al. 2021, *Acc. Chem. Res.* 54(11):2624–2636, "The Power of Fiber Twist" — review — PubMed: https://pubmed.ncbi.nlm.nih.gov/33982565/
31. "The mechanics and physics of twisted and coiled polymer actuators" (2024, arXiv:2404.00802) — two-phase microstructure + Kirchhoff rod model — https://arxiv.org/abs/2404.00802
32. Shieldex 117/17 conductive yarn datasheet (Statex) — resistivity <1.5 kΩ/m — https://www.shieldex.de/wp-content/uploads/2021/05/Y-VTT_Datasheet-Shieldex-117-17-V6.pdf
33. Delta Robotics / ThermoFlex (Nitinol SMA muscle — nearest commercial neighbour, not a TCP product) — https://robottoday.com/suppliers-discovery/delta-robotics
34. US patent application US20250153639A1, "Twist Coiled Polymer Actuator Inside Side Mirror or Backup Camera for Position Control" — https://eureka.patsnap.com/patent/US20250153639A1
35. Repo-internal demand numbers: [knee-extensor-problem.md](knee-extensor-problem.md) (200 Nm / 4,348 N / 96 mm / ~200 J; 46 mm moment arm) and [artificial-muscle-landscape.md](artificial-muscle-landscape.md) (TCP survey rows).
