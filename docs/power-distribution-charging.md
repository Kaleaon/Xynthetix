# Power distribution & charging interface for a soft body

Status: research note, 2026-12-17. Fills gap G10 of
`battery-safety-soft-body.md` (hot-swap connector limits unread; no IP
rating claimed). Companion docs, not duplicated here:
`power-thermal-budget.md` (reference body: 1.75 m, 75 kg, ~1.9 m² skin,
~235 W average, 2.35 kWh nameplate / ~13 kg pack for 8 h at
180 Wh/kg, 80% usable assumed there), `battery-safety-soft-body.md`
(§5.5: no charging while held/in contact, no unattended/overnight
charging in the same room as a sleeping person, until measured hazard
analysis says otherwise; §5.6 connector targets),
`skin-heater-technology-comparison.md` (heater loads, context only).
Every factual claim carries a numbered source; only pages/datasheets
actually opened are cited, and secondary summaries are labelled as
such. Arithmetic shows formulas/inputs. Assumed values (peaks,
efficiencies, capacitance) are labelled assumptions, not measurements.

## Headline findings

1. **48 V-class nominal bus, maximum voltage kept below 60 V DC.**
   60 V DC is the IEC 62368-1 ES1 limit below 1 kHz [1] and the
   SELV/ELV boundary in Bel's guide (hazardous = above 60 V DC
   without limited current; SELV accessible parts ≤60 V DC beyond
   200 ms under single fault) [2]. At 235 W: 4.9 A at 48 V vs 9.8 A
   at 24 V, 19.6 A at 12 V; at assumed 1 kW burst: 20.8 / 41.7 /
   83.3 A (arithmetic, §1).
2. **Wiring loss is a non-issue at 48 V, a driver at 12 V.** Worst
   case 3 m loop (1.5 m torso-to-foot and back) carrying all 235 W:
   14 AWG drops 0.25% / loses 0.60 W at 48 V, but 4.06% / 9.53 W at
   12 V; at assumed 600 W, 12 V/14 AWG drops 10.36%, loses 62.1 W
   (from [4], §2). That loop's copper is 56 g (14 AWG), 89 g
   (12 AWG), 141 g (10 AWG) [4][5] — mass doesn't justify lower voltage.
3. **No catalogue connector gives current + sealing + interlock +
   touch-proofing at once.** XT90: 40–45 A continuous [10]; Anderson
   PP45: 45 A (conditions §4), ~0.525 mΩ [11]; neither sealed
   (Anderson finger-proof = IP20 [11]). Sealed Bulgin 6000:
   IP66/IP68/IP69K mated, 16 A, but contact R only <10 mΩ [12] —
   at that bound a pair dissipates 3.1 W at 12.5 A (arithmetic).
   Magnetic pogo (5.2 A/pin, ≤20 mΩ/pin [14]) dissipates ~1.0 W/pair
   at 5 A: dock signalling/low power, not main bus.
4. **Hot-swap must be sequenced, not just rated:** ground
   first-mate/last-break, power second, presence/enable
   last-mate/first-break so conversion disables before main contacts
   separate [15]; Anderson pre-mate ground + 45 A/72 V hot-plug
   rating [11]; anti-spark resistor-first XT variants [10] (§4.6).
5. **USB-C EPR is opportunity charging, not primary.** PD 3.1 EPR:
   240 W (48 V×5 A); prior PD/SPR: 100 W (20 V×5 A) [16]. Refilling
   1.88 kWh usable at assumed 90% efficiency: ~8.7 h at 240 W,
   ~20.9 h at 100 W, before taper (arithmetic, §5). Dedicated
   e-bike-class charger (Grin Satiator 360 W, 7 A into 48 V, 3-pin
   XLR with temperature sense [17]): ~5.8 h; 500 W dock: ~4.2 h.
6. **Qi2 fails by an order of magnitude:** 15 W original, 25 W Qi2
   25W [18]. Lossless 25 W needs 75.2 h for 1.88 kWh and covers
   ~11% of the 235 W draw (arithmetic).
7. **Star at 48 V, per-branch eFuse, right-sized point-of-load
   conversion.** 48→12 V example (Vicor DCM3717, 40–60 V in,
   12.2 V out, 1000 W) peaks 96.5% but draws 5.4–7.5 W no-load
   [19] — oversizing is a standing loss. TI TPS1663 eFuse
   (4.5–60 V, 0.6–6 A, 31 mΩ) [20] fits a limb branch (288 W ceiling
   at 48 V, arithmetic), not the whole-body main.
8. **Flex life is a specified system, not a wire adjective.**
   chainflex CF30 guarantees 5–10M cycles only within specified
   radius/temperature/travel/torsion; e-chain min radius 7.5× cable
   diameter, growing with cycle target [6]. Generic flexible/
   silicone wire has no cycle rating [7]; joints need service loops
   and a flex test (E2).

## 1. Bus voltage: 12 / 24 / 48 V

### 1.1 The 60 V DC boundary

- IEC 62368-1 (ICT/AV, incl. battery appliances to 600 V): below
  1 kHz, ES1 limit 30 V RMS / 42.4 V peak / **60 V DC**; ES2 limit
  50 V RMS / 70.7 V peak / 120 V DC. ES1 "could be detected but
  would not be painful", no safeguards required for ordinary users;
  ES2 requires ≥1 safeguard. Compliance is by voltage *or* current
  limit [1].
- Bel guide: hazardous voltage = above 42.2 V AC peak or **60 V DC**
  without limited-current circuit; ELV ≤42.4 V AC peak / 60 V DC;
  SELV accessible parts shall not exceed 42.4 V AC peak / 60 V DC
  for >200 ms under single fault, absolute 71 V AC peak / 120 V DC [2].

Both are manufacturer explanations, not standard texts; which family
legally applies is unresolved (G1). Adopted rule: **every accessible
DC voltage — full-charge pack, charger open-circuit, transients —
stays below 60 V DC.** That constrains *maximum*, not nominal,
voltage, so pack series/chemistry choice interacts with the
battery-safety doc (G2). Chargers capable of more (Satiator 63 V max
[17]) must be profile-locked/interlocked below 60 V for this body
(battery-safety §5.4: keyed connector + electronic charger ID;
wrong-but-fitting chargers are a known hazard).

### 1.2 Currents

Average 235 W (companion doc). Peaks are **assumptions**: 600 W
sustained-effort, 1 kW burst. I = P/V:

| Power | 12 V | 24 V | 48 V |
|---|---|---|---|
| 235 W average | 19.6 A | 9.8 A | 4.9 A |
| 600 W assumed | 50.0 A | 25.0 A | 12.5 A |
| 1 kW assumed | 83.3 A | 41.7 A | 20.8 A |

Drop, I²R loss, connector heating and hot-swap erosion scale with I
or I²: 12→48 V is 4× less current, 16× less resistive loss in the
same conductor. 24 V leaves 25–42 A peaks, so every joint crossing
is a high-current part. 48 V keeps even 1 kW at 20.8 A, inside one
XT60's 30 A continuous [10] / PP45's 45 A [11] with derating margin.

### 1.3 Shipped-humanoid example

RobotShop's Unitree G1 EDU Ultimate (U3) listing reports: 9000 mAh
quick-release battery (~2 h), 54 V/5 A charger, 13-string lithium
battery, outputs 58 V/5 A (battery), 24 V/5 A, 12 V/5 A via XT30UPB-F,
full joint hollow routing claimed [3]. Retailer listing, not a
Unitree datasheet — figures are listing-reported. It demonstrates
the recommended pattern (48 V-class 13S pack, derived 24/12 V rails,
XT connectors); it does not prove all humanoids use 48 V (G3). The
58 V figure is noted, not interpreted.

### 1.4 Recommendation

48 V-class nominal; maximum <60 V DC (§1.1); 24/12/5/3.3 V derived
near loads (§6). 12/24 V mains rejected on current alone.

## 2. Wiring: drop, loss, mass, ampacity

### 2.1 Inputs

Copper ρ₂₀ = 1.7241×10⁻⁸ Ω·m, α = 0.00393/°C, R = ρL/A; stranded
same-AWG ≈2.5% more resistance than solid [4]. Density 8.96 g/cm³
[5], so Cu mass/m = area(mm²)×8.96 g (1 mm²×1 m = 1 cm³).

| AWG | Area mm² | mΩ/m 20 °C | Cu g/m | 3 m loop mΩ | 3 m Cu g |
|---|---|---|---|---|---|
| 10 | 5.261 | 3.277 | 47.1 | 9.83 | 141 |
| 12 | 3.309 | 5.211 | 29.6 | 15.63 | 89 |
| 14 | 2.081 | 8.285 | 18.6 | 24.86 | 56 |
| 16 | 1.309 | 13.17 | 11.7 | 39.51 | 35 |
| 18 | 0.823 | 20.95 | 7.4 | 62.85 | 22 |

Areas/resistances [4]. Example: 14 AWG loop R = 3×8.285 = 24.86 mΩ,
mass = 3×2.081×8.96 = 56 g. Tables use solid-equivalent 20 °C;
multiply ×1.025 stranding [4] and ×(1+0.00393ΔT) temperature — at
60 °C conductor, combined ×1.19 (arithmetic). Insulation/seal mass
excluded (G4).

### 2.2 Drop and loss, 3 m loop, whole load at far end

Worst case by construction; real branches carry a fraction (unknown,
G5), drop scaling with branch I, loss with I². ΔV = IR, loss = I²R.

**48 V** — ΔV (loss), AWG 10/12/14/16/18:
235 W/4.9 A: 0.048 V (0.24 W), 0.077 (0.37), 0.122 (0.60),
0.193 (0.95), 0.308 (1.51) — 0.10–0.64% drop.
600 W/12.5 A: 0.123 (1.54), 0.195 (2.44), 0.311 (3.88), 0.494
(6.17), 0.786 (9.82) — 0.26–1.64%.
1 kW/20.8 A: 0.205 (4.27), 0.326 (6.79), 0.518 (10.79), 0.823
(17.15), 1.309 (27.28) — 0.43–2.73%.

**24 V:** 235 W/9.8 A: 0.096 (0.94), 0.153 (1.50), 0.243 (2.38),
0.387 (3.79), 0.615 (6.03). 600 W/25 A: 0.246 (6.14), 0.391 (9.77),
0.621 (15.53), 0.988 (24.69), 1.571 (39.28).

**12 V:** 235 W/19.6 A: 0.193 (3.77), 0.306 (6.00), 0.487 (9.53),
0.774 (15.15), 1.231 (24.10) — 1.60–10.26% drop. 600 W/50 A:
0.492 (24.58), 0.782 (39.08), 1.243 (62.14), 1.975 (98.77),
3.142 (157.12) — 4.10–26.19%. A 12 V bus cannot feed a foot 1.5 m
away through any practical gauge.

### 2.3 Ampacity reference and limits

Opened table reproduces NEC 310.16 copper ampacity (≤3 conductors,
30 °C ambient): 14 AWG 15/20/25 A, 12 AWG 20/25/30 A, 10 AWG
30/35/40 A at 60/75/90 °C insulation, breaker maxima 15/20/30 A; no
16/18 AWG row. Source warns ampacity is a heating limit, not a drop
limit; use lowest of insulation/breaker/terminal ratings; derating
not included [4]. For this body NEC is an analogy, not certification:
in-body ambient, bundling, flexing and skin touch-temperature demand
derating below table (G6). Gauge without insulation class specifies
nothing: same 12 AWG copper is 20 A or 30 A by insulation rating [4].

### 2.4 Recommendation

Trunk/pack leads 10–12 AWG (1 kW/3 m: 12 AWG loses 6.79 W, 10 AWG
4.27 W; 52 g Cu difference buys 2.5 W at burst — 10 AWG where bend
radius allows). Limb branches 14 AWG default, 16 AWG with proven
small budget (even whole 235 W on 14 AWG loses 0.60 W; binding
constraints are flex life §3 and termination range §4). 18 AWG+ only
budgeted low-power zones (48 V/600 W worst case already 9.82 W).
Every gauge paired with insulation class + derating rationale [4].

## 3. Conductors across flexing joints

### 3.1 "Flexible" ≠ "flexing"; ratings and bend radius

igus distinguishes *flexible* (bent at install, then static) from
*continuous-flex* (rolling/bending/torsional in service; selection
needs temperature, velocity, acceleration, travel, radius, torsion,
cycles) [6]. Misapplied cable fails by conductor breakage, jacket
abrasion/cracking, insulation fatigue, corkscrewing, shield/EMI
degradation [6]. Joint crossings here are continuous-flex duty.

chainflex CF30 (4-cond., 16–2 AWG, bare Cu stranded for flexing, TPE
insulation, PVC jacket): guaranteed 5–10M cycles *within specified
conditions* [6]. Min bend radius: e-chain 7.5×d, flexible 6×d, fixed
4×d. Guarantee at +15/+60 °C: 5M cycles R≥7.5×d, 7.5M 8.5×d, 10M
9.5×d; outside that band 10/11/12×d [6]. Torsion: 90° per 1 m [6] —
separately limited, matters at shoulder/hip. Stranding e.g. 14 AWG
50×30 AWG, 12 AWG 56×28, 10 AWG 84×28; igus finds medium-to-fine
strands best — extra-fine can kink at high cycles; strand diameter,
pitch length/direction jointly set life [6]. Finer ≠ monotonically
better.

Translation: pick per-joint cycle target (needs usage profile, G7);
service loop tightest radius ≥ ~8–10× OD for multi-million cycles
[6]. 4-cond. 14 AWG CF30 is ~10.4 mm OD [6], so 8×d ≈ 83 mm radius —
bulky in a soft limb. Mitigations: 48 V low-current crossings in
thinner cable (§6), routing near joint neutral axis, and a defined
replaceable flex harness per joint with cycle-counted interval.
None removes E2.

### 3.2 Silicone fine-strand wire

Soft (UL3239) and extra-soft (UL3135) silicone both 200 °C from one
vendor; extra-soft uses many more/finer strands, less memory, more
bend cycles before strand breakage, but strands splay at strip/crimp
unless tooling is set up [7]. Silicone tears/abrades easier than
PVC/PTFE: needs sleeving, grommets, strain relief; larger OD than
PVC same gauge, so seals/terminals must be checked [7]. No flex-cycle
rating given [7] — heat/limpness choice, not continuous-flex
certification. Torso/short protected runs yes; joint life unclaimed
without E2.

### 3.3 Avoid: solid core, CCA

Solid core across joints: continuous-flex design assumes engineered
stranding [6]; solid concentrates strain in one copper piece
(design rule; no solid flex rating opened, G8). CCA (Cu-clad Al,
cladding 10–15% of section): Al ≈61% of Cu conductivity, same-gauge
CCA ≈55% more DC resistance; Al work-hardens/fractures under
repeated bending; exposed Al oxidises, raising contact R [8]. Fails
on resistance, fatigue and terminations at once. Procure "100% bare
copper, CCA/CCS not accepted" [8]; verify by loop R (E3; CCA ≈1.55×).

### 3.4 Liquid-metal/stretchable (brief)

Printed EGaIn-elastomer traces: 0.2 Ω/cm strain-free, thousands of
stretch cycles, >900% strain with 131.4% R change; EGaIn
σ = 3–4×10⁶ S/m [9] vs copper 1/ρ ≈ 5.8×10⁷ S/m [4] (~15–19×,
arithmetic). Trace R = 20 Ω/m: 1 A dissipates 20 W/m, 5 A 500 W/m
(arithmetic) vs 14 AWG copper 8.285 mΩ/m [4]. Sensing/skin
interconnect technology (paper demos skin temp/humidity sensing
[9]), excluded from power path (G9).


## 4. Connectors

### 4.1 XT60/XT90 (Amass)

Secondary summary of Amass values via Holybro [10]; primary datasheet
not opened (G10), so reported ratings: XT30 15 A cont./30 A peak;
XT60 30/60 A with 12 AWG; XT90 40–45/90 A with 10 AWG (45/90 via
Holybro, 40 A classic sheet). Continuous = 4 h, ΔT <60 °C; peak
1 min; name number is peak, not continuous [10]. Anti-spark
XT90-S/AS150U: resistor contact makes first, charging downstream
capacitors gradually [10]. Female on battery (recessed, always live)
[10]. Search-result contact-R figures disagreed (≈0.2–0.5 mΩ), none
primary, so no XT contact R claimed — bench item E1, Anderson's
~0.5 mΩ class [11] as plausibility anchor. XT is unsealed, no
presence interlock/staging in opened source [10]: satisfies current,
not §5.6.

### 4.2 Anderson Powerpole PP15–45

Catalogue [11]: housings wire 20–10 AWG, ≤55 A/pole, 600 V UL/pole,
stackable colour-coded genderless, sacrificial tip for high-current
interrupt. Ratings conditional: single-pole 10 AWG 55 A UL/40 A
CSA-TUV; 3×3 block 40/27 A; per-position all loaded, 105 °C cable,
calibrated tooling, 25 °C ambient, CSA <30 °C rise [11] — "45 A"
without wire/block/ambient/standard is meaningless. Mated contact R:
15 A 0.875 mΩ, 30 A 0.600, 45 A 0.525, 45 A PCB 0.500 [11]. UL
hot-plug 250 cycles at 72 V DC/45 A, 250 at 120 V/30 A [11].
Finger-proof housings UL1977 §10.2, IP20, won't mate standard (IP10);
keyed green pre-mate ground housing [11]. No-load cycles silver
10,000 / tin 1,500, silver recommended for hot-plug; housing
−20…+105 °C UL94 V-0 [11].

### 4.3 Sealed: Bulgin Buccaneer 6000; what IP means

Datasheet [12]: push/pull + 30° twist lock; IP66/IP68/IP69K when
mated; 2/3-pole 16 A/277 V (approvals pending there; cUL 13/12 A);
contact R <10 mΩ; leading earth (3-pole); scoop-proof, polarised;
crimp 14–18 AWG; cable 4–10 mm; sealing caps keep unmated IP; IP68 =
EN 60529 10 m/2 weeks; IP69K DIN 40050-9; −40…+120 °C; UL94 V-0;
de-rating curves (IEC 60512-3) govern capacity [12].

IP context [13]: IEC 60529; digit 6 = dust-tight; IP67 = 1 m/30 min
fixed; IP68 = beyond IP67, depth/duration manufacturer-declared —
not a fixed promise; IP69K = 80 °C/80–100 bar jets, doesn't imply
immersion; ratings non-cumulative, each needs its own test [13].
Bulgin's claim is meaningful because conditions are stated [12]; any
body claim must state conditions likewise. **No IP rating is claimed
for body/module here**: sealed connector ≠ sealed soft skin, and
ingress ≠ fire protection (battery-safety §5.6). G10 gains vocabulary
+ candidate part, not a rating.

### 4.4 Magnetic/pogo dock contacts

Mill-Max Maxnetic [14]: 2.54 mm pitch, 2–10 pos., self-aligning
polarised magnets, zero-force, breakaway; robotics/charging-dock
applications; R ≤20 mΩ/pin; 5.2 A/pin (free-air single-pin derate);
solder-cup ≤22 AWG; separation 1.6 lb max (2 pos.)–0.57 lb min
(10 pos.); −55…+80 °C [14]. 22 AWG limit alone disqualifies main-bus
use. Role: dock alignment/presence, possibly paralleled charge
contacts if sharing is measured (parallel pins share only as well
as R matches; E1).

### 4.5 Contact heating

P = I²R/contact; loop pair = 2×. Currents 4.9/12.5/20.8 A (§1.2):

| Contact R | 4.9 A pair | 12.5 A pair | 20.8 A pair |
|---|---|---|---|
| Anderson 45 A 0.525 mΩ [11] | 0.025 W | 0.164 W | 0.45 W |
| Anderson 30 A 0.600 mΩ [11] | 0.029 W | 0.187 W | 0.52 W |
| Bulgin <10 mΩ bound [12] | <0.48 W | <3.13 W | <8.65 W* |
| Mill-Max ≤20 mΩ [14] | ≤0.96 W | over rating | over rating |

*Exceeds Bulgin 16 A [12]; shown to exclude it as main connector.
E.g. 2×12.5²×0.000525 = 0.164 W. Bulgin at bound ≈19× Anderson
dissipation (10/0.525): bound may exceed typicals, but design must
survive bound or measure typicals (E1). Sealing is bought with
contact heating — the sealed part's real cost at 48 V.

### 4.6 Hot-swap: inrush, precharge, sequencing

Mating live pack to discharged capacitance C: Q = CV, energy ½CV².
**Assumed** C (G11): 1 mF@48 V → 48 mC/1.15 J; 10 mF → 480 mC/
11.5 J (54.6 V: 54.6 mC/1.49 J; 546 mC/14.9 J). Precharge at 1 A:
t≈Q/I = 48/480 ms; 0.5 A: 96/960 ms (arithmetic). Uncontrolled peak
~V/R_loop: erosion/weld case. Mitigations: anti-spark resistor-first
[10], eFuse slew/thermal regulation [20], sacrificial-tip contacts
with finite 250-cycle hot-plug rating [11].

Sequencing practice (CRPS [15]): long ground/frame first-mate/
last-break (static discharge first), medium power second, short
PS_KILL/control last-mate/first-break — outputs enable only when
power contacts fully seated, disable instantly on removal, preventing
arcing. Anderson pre-mate ground [11], Bulgin leading earth [12] are
catalogue forms. Pack/dock sequence meeting §5.6:

1. Keying/alignment; return/ground first.
2. Precharge makes; capacitance charges current-limited; output dead.
3. Main power contacts seat unloaded.
4. Presence/enable last; only then output (dock: charging) enables.
5. Removal reversed: presence breaks → load shed → power separates
   unloaded → ground last.

Partial insertion must fail safe at every position (test E4). No
opened part meets all §5.6: realistic build = XT90/PP45-class
contacts in custom keyed recessed touch-proof housing + precharge/
presence contacts; Bulgin-class where sealing fits current/heating
(charge port ≤7 A: <0.98 W/pair at bound, arithmetic; E1 verify).

## 5. Charging interface

### 5.1 USB PD: SPR 100 W, EPR 240 W

USB-IF [16]: PD 3.1 EPR ≤240 W full-featured Type-C; prior PD
≤100 W (20 V, 5 A cables); fixed 28 V/140 W, 36 V/180 W, 48 V/240 W;
adjustable mode 15 V…max fixed; Type-C 2.1 defines 240 W cables.
48×5 = 240 W, 20×5 = 100 W. EPR 48 V is bus-native but 5 A-capped;
source+cable+sink must all be EPR or chain caps at 100 W [16].

### 5.2 Charge times

Replace 1.88 kWh usable (80% of 2.35 nameplate) normally; 2.35 shown.
t = E/(Pη), η = 90% **assumed** end-to-end; η=100% is lower bound.
Taper/thermal/acceptance ignored → real times longer (G12).
Rate = P/2350 Wh.

| Output | η=100% 1.88/2.35 kWh | η=90% 1.88/2.35 kWh | Rate |
|---|---|---|---|
| 100 W SPR [16] | 18.8/23.5 h | 20.9/26.1 h | 0.043 C |
| 240 W EPR [16] | 7.8/9.8 h | 8.7/10.9 h | 0.102 C |
| 360 W Satiator-class [17] | 5.2/6.5 h | 5.8/7.3 h | 0.153 C |
| 500 W dock assumed | 3.8/4.7 h | 4.2/5.2 h | 0.213 C |
| 25 W Qi2 25W [18] | 75.2/94.0 h | 83.6/104.4 h | 0.011 C |
| 15 W Qi2 [18] | 125.3/156.7 h | 139.3/174.1 h | 0.006 C |

E.g. 1880/(240×0.9) = 8.70 h. Even 500 W is ~0.21 C; cell acceptance
unopened, unverified (G12), governed by battery-safety doc.

### 5.3 Dedicated DC charger

Grin Satiator [17]: standard 48 V/8 A, 24–52 V packs (≤63 V charge),
360 W, 7 A into 48 V (336 W arithmetic), 95% full-load efficiency +
CSA/UL/CE claimed; 3-pin XLR (V+, ground, temperature-sense/comms);
adapters Anderson/XT60/barrel/GX; warns 5.5×2.5 mm barrel jacks
generally ≤4–5 A despite 7 A adapter; programmable/partial profiles.
Lessons: copy temperature-sense pin (enable needs plausible pack
temperature); barrel disqualified >~5 A (caps ~240 W at 48 V);
500 W exceeds this class, no 500 W product opened (G13). Retail
54.6 V chargers from search only: **unverified**.

### 5.4 Qi2 wireless: fails at scale

WPC [18]: Qi2 25W (v2.2.1) 25 W, ~70% above original Qi2 15 W
(2023), smartphone/handheld standard. 25/235 = 10.6% of average
draw (210 W deficit while "charging"); 75.2 h lossless for 1.88 kWh
(§5.2). Rejected for main pack without further analysis.

### 5.5 Enforcing no-in-contact / no-unattended (§5.5)

- **Dock-only primary:** 360–500 W only at mechanical dock; enable
  only with presence made (§4.6), plausible temperature [17],
  matching charger ID profile-locked <60 V (§1.1); undock breaks
  presence first, killing current before separation [15].
- **No in-contact path:** connector recessed/dead until seated;
  EPR if fitted inhibited unless docked/not-in-contact — firmware
  plus preferably hardware presence. Reliable in-contact sensing
  open (G14); until solved EPR is bench/service only.
- **Attended-by-design:** time-boxed sessions, terminate on
  anomaly, no auto-restart without re-seating (requirement, G15).
- **Dock connector:** Bulgin-class [12] ≤7–10 A subject to E1
  (<0.98 W/pair @7 A, <2.0 @10 A at bound), or PP45 finger-proof
  [11] in sealing dock housing; pogo [14] presence/alignment only.

## 6. Distribution architecture

### 6.1 Topology

Star: torso module → own 48 V branch per limb/subsystem; branch
faults isolate (§6.3); crossings low-current (§3.1); cost home-run
copper (four 3 m 14 AWG loops = 224 g Cu, arithmetic) + protected
outputs. Daisy-chain: less copper, upstream carries summed current,
trunk fault darkens downstream, coordination hard — rejected for
main power, ok in-limb low-power with local limiting. Per-limb
point-of-load: 48 V branches → local 24/12/5/3.3 V (G1 pattern [3]
pushed to limbs); conversion heat at load. **Recommendation: star +
per-limb conversion.**

### 6.2 Conversion efficiency

Vicor DCM3717 [19]: non-isolated 40–60 V in, 12.2 V out, ≤1000 W/
82 A, peak 96.5%; 95.2–95.5% @82 A/25 °C case, 95.5–96% @41 A, 94%
min 40–60 V @41 A, 92.4% over-temp >50% load, 91.8% over-temp+trim;
no-load 5.4–7.5 W; 14.2 g; shutdowns/PMBus. Delivering 235 W loss =
235(1/η−1): 8.5 W @96.5%, 11.1 @95.5%, 15.0 @94%, 19.3 @92.4%,
26.1 @90% (arithmetic). Warnings: 5.4–7.5 W no-load = 2.3–3.2% of
average budget — right-size, sleep idle limbs; conversion loss
dwarfs wiring loss (0.60 W, §2.2) — minimise stages, run loads at
bus voltage natively where possible. Existence proof, not selection
(G16).

### 6.3 Fault isolation

TI TPS1663 [20]: 4.5–60 V (67 abs max), 60 V/31 mΩ FET, limit
0.6–6 A ±7%, slew control, thermal regulation charging capacitive
loads, OV/UV ±2%, current monitor ±6%, PGOOD/fault, latch/retry,
UL 2367/IEC 62368-1 per TI. Ceiling 48×6 = 288 W pre-derate: limb
yes, whole-body main (12.5 A @600 W) no. Loss I²×0.031: 0.12 W @2 A,
0.74 @4.9 A, 1.12 @6 A (arithmetic, pre-temp-rise). Main switch/
fuse + coordination unopened (G17).

### 6.4 Grounding/shielding

ADI [21]: finite ground impedance → potential differences erroring
precision and non-precision circuits; strategies: minimise ground
impedance (wide traces/plane), isolate sensitive grounds from noisy
currents joining at single star point near supplies, differential
transmission. Here: motor/heater returns never share impedance with
sensor returns; dedicated return per limb to star point (star
topology provides it); sensor front-ends reference quiet side; long
joint sensor runs differential where possible. Flexing shield
design (shield fatigue [6]) still open (G18).

## 7. Recommendation summary

1. 48 V-class star bus, all maximum voltages <60 V DC [1][2].
2. Trunk 10–12 AWG, limbs 14 AWG (16 proven-small), 18+ budgeted
   zones only; insulation class + derating with every gauge [4].
3. Joint crossings continuous-flex-rated or replaceable harness,
   loops ≥~8×OD tightest pose [6]; silicone only protected/
   generous [7]; no solid/CCA [8]; no liquid-metal power [9].
4. Main connector XT90 [10]/PP45 [11] contacts in custom keyed
   recessed touch-proof housing + precharge/presence (§4.6);
   Bulgin [12] where sealing fits; pogo [14] presence only.
   No body/module IP rating claimed.
5. Docked dedicated charger 360 W sourced [17], 500 W target (G13);
   EPR 240 W [16] interlocked opportunity/service only; Qi2
   rejected [18]; presence+temperature+ID interlocks (§5.5).
6. Per-branch eFuse [20], right-sized point-of-load conversion
   [19], star grounding [21].

## 8. Gaps

- G1 Applicable standard family; only secondary summaries [1][2].
- G2 Pack chemistry/series for <60 V full-charge; mass interaction.
- G3 Humanoid survey beyond one listing [3]; no OEM datasheets.
- G4 Insulated assembly mass above copper (§2.1); nothing weighed.
- G5 Real branch fractions/peaks; 600 W/1 kW assumed.
- G6 In-body derating; NEC [4] ceiling analogy only.
- G7 Joint cycle/torsion targets from usage profile for [6].
- G8 Solid-core fatigue primary source; rule from [6] premise.
- G9 Liquid-metal containment/contact/repair; excluded by [9] math.
- G10 Primary Amass datasheet; XT secondary [10], R pending E1.
- G11 Actual downstream capacitance; 1/10 mF assumed.
- G12 Charge acceptance/taper/thermal; §5.2 lower bounds, η assumed.
- G13 Sourced 500 W charger; 360 W [17] anchor.
- G14 In-contact sensing reliability/failure modes.
- G15 Auto-restart/session practice; no source opened.
- G16 Right-sized converter light-load/sleep data; only [19].
- G17 Main switch/fuse ratings, coordination with [20]/BMS.
- G18 Flexing sensor shield design ([6][21] principles only).
- G19 Contamination/wear/partial-insertion data; E1/E4.
- G20 Cost/availability/second-sourcing; no pricing opened.

## 9. Bench experiments

- E1 Connector ΔT + contact R: XT60/XT90, PP30/PP45 tin vs silver
  [11], Bulgin [12], pogo [14]; four-wire R after 0/100/500/1000
  mates; ΔT at 4.9/7/12.5/20.8 A as rated, still air + skin-simulant
  enclosure to equilibrium (§5.6 verification; G10/G19).
- E2 Flex rig: chainflex [6] vs extra-soft silicone [7], 14/16 AWG,
  6×/8×/10×OD ± torsion; R drift/strand breaks to ≥1M cycles/failure;
  insulation inspection (G7).
- E3 Loop R/drop: 3 m loops four-wire, 20 °C + operating temp,
  4.9/12.5 A vs §2.2; CCA screen ~1.55× [8].
- E4 Inrush/sequencing: scope mate/unmate into measured C (G11)
  ±precharge/eFuse slew [20]; presence order slow/fast/partial,
  load-shed before separation, dead at all partial positions,
  contacts after 250 hot-plugs [11].
- E5 Charge interlocks: wrong profile, bad temperature, undock
  under charge, mid-charge power loss; no enable/auto-restart
  (G14/G15).
- E6 Converter audit: η/draw at 1/5/25/50/100% limb load + sleep
  vs [19] no-load caution (G16).

## Sources

[1] DigiKey/Littelfuse, IEC 62368-1 protection design — ES1 60 V DC.
https://www.digikey.jp/en/articles/how-to-design-protection-circuits-compliant-for-standard-iec-62368-1
[2] Bel Fuse, Power Supply Safety Standards guide — SELV 60 V DC.
https://www.belfuse.com/resource-library/tech-paper/power-supply-safety-standards-agencies-and-marks
[3] RobotShop, Unitree G1 EDU Ultimate U3 listing (listing-reported).
https://www.robotshop.com/products/unitree-g1-edu-ultimate-u3-humanoid-robot-us
[4] 33science wire gauge calculator — ρ, AWG, NEC 310.16.
https://33science.com/wire-gauge-calculator/
[5] MISUMI USA metal densities — copper 8.96 g/cm³.
https://us.misumi-ec.com/blog/densities-of-metal-alloys-and-elements/
[6] igus chainflex CF30 datasheet via AutomationDirect.
https://cdn.automationdirect.com/static/specs/oldspec/igusmscblcf30_2026_11_13.pdf
[7] NFSB Tech, soft vs extra-soft silicone wire.
https://nfsbtech.com/soft-vs-extra-soft-silicone-wire/
[8] LinksUp Cable, bare copper vs CCA.
https://www.linksupcable.com/bare-copper-vs-cca-ethernet-cable/
[9] Chin et al., Adv. Mater. Technol. 2024, liquid-metal composites.
https://advanced.onlinelibrary.wiley.com/doi/10.1002/admt.202301324
[10] RC Innovations, XT ratings via Holybro (secondary summary).
https://rc-innovations.es/en/blog/our-blog-1/wire-gauge-and-connector-by-current-xt60-awg-13
[11] Anderson Powerpole PP15–PP180 catalogue.
https://www.wagneronline.com.au/attachments/Datasheets/Anderson-PP.pdf
[12] Bulgin Buccaneer 6000 Series datasheet.
https://www.ickey.cn/static-pf/datasheet/8a/9f/185e/8a/ddc004032301a04c09ce720dbdad1324.pdf
[13] DTECH, IP67/IP68/IP69K explained (IEC 60529).
https://dtechcables.com/ip-ratings-explained-ip67-ip68-and-ip69k-for-industrial-ethernet-applications/
[14] Mill-Max Maxnetic magnetic spring-loaded connectors.
https://www.mill-max.com/products/new/introducing-100-pitch-maxnetic-connectors
[15] ConnectorSelection, CRPS hot-swap staggered pinning.
https://connectorselection.com/articles/crps-ocp-common-redundant-power-supply-connector-standard/
[16] USB-IF, USB Power Delivery — EPR 240 W, SPR 100 W.
https://www.usb.org/usb-charger-pd
[17] Grin Technologies, Cycle Satiator — 360 W, 3-pin XLR temp sense.
https://ebikes.ca/product-info/grin-products/cycle-satiator.html
[18] Wireless Power Consortium, Qi2 25W release 2025-07-23.
https://www.wirelesspowerconsortium.com/media/wvsmia32/qi2-25w-news-release-v72.pdf
[19] Vicor DCM3717S60D13K0TN1 datasheet Rev. 1.4.
https://www.vicorpower.cn/documents/datasheets/ds-DCM3717S60D13K0TN1-VICOR.pdf
[20] TI TPS1663 eFuse product page.
https://www.ti.com/product/TPS1663
[21] Analog Devices RAQ 8, ground noise strategies.
https://www.analog.com/en/resources/analog-dialogue/raqs/raq-issue-8.html
