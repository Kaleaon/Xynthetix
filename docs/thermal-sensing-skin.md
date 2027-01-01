# Thermal Sensing for Skin: Two Depths, Pulsed Excitation, No Infrared Shortcut

**Status:** research note, 2027-01-01. Workstream: Sensing & control
(see `docs/research-queue.md`). The sensing & control backlog was
fully checked off, so this takes the next gap in that workstream:
thermal sensing is named in the queue scope and assumed by
`docs/skin-heater-technology-comparison.md` (a temperature sensor
bonded to every heater element, a 39 °C software limit, an
independent cutoff), but no note has ever specified the sensors
themselves — what part, at what depth, excited how, with what
error budget. Externally sourced numbers carry citations;
everything else is labelled **estimate** and the arithmetic is shown.

**Verdict in one paragraph.** Use two contact sensors per heater
zone at two different depths, both cheap NTC thermistors read with
pulsed excitation: one bonded to the heater element (the control
sensor the heater note already assumes) and one within ~1 mm of
the touch surface (the contact/perception sensor). A single sensor
cannot do both jobs, because 3 mm of silicone is an ~84 s thermal
lag and a 0.8–2.3 K gradient at working heat fluxes (arithmetic
below), so an element sensor is blind to a cold hand and a surface
sensor is blind to a runaway element for over a minute. Platinum
RTDs and precision digital ICs are more accurate on paper
(±0.16–0.22 °C and ±0.1 °C respectively at skin temperature) but
lose at body scale: the RTD's 3.9 Ω/K signal makes lead resistance
a first-order error, and the digital ICs offer only 2–4 I²C
addresses per bus and are rigid packages in a flexing skin. Their
right role is a sparse set of reference nodes used to recalibrate
the NTC field in place. Non-contact infrared is rejected for skin
control: at realistic emissivity error it misreads a 36 °C surface
by 0.7–2.1 K before any other error term, and it needs line of
sight the inside of a skin does not have.

---

## 1. What the measurement has to do

Three distinct jobs, with different accuracy and speed needs:

1. **Heater control and safety.** Hold the touch surface at
   35–37 °C, enforce the heater note's 39 °C modelled-surface
   software limit, and detect a stuck-on or detached-sensor fault
   before the surface can approach the 41 °C hardware-cutoff
   ceiling (`docs/skin-heater-technology-comparison.md` §2, §6).
   Accuracy needed: the 39 → 41 °C gap is 2 K, so total sensing
   error must be a small fraction of that — **estimate:** ≤0.5 K
   worst case, or the software limit is decoration.
2. **Contact perception.** Report that something warm or cold is
   touching the skin, roughly how warm, and where. Human warm/cold
   detection thresholds sit near ~34 °C and ~31 °C against a
   ~32 °C basal skin temperature, i.e. people notice ~1 K class
   changes [6]. A synthetic skin that wants comparable behaviour
   needs ~0.2–0.5 K resolution at the surface and a response in
   seconds, not minutes (**estimate**, by analogy to [6]).
3. **Internal state.** Battery, actuator and compute temperatures
   for derating. Slow, coarse (±1–2 K is plenty, **estimate**),
   but must not silently fail — a dead sensor reading a plausible
   constant is worse than no sensor.

Jobs 1 and 2 pull the sensor to opposite sides of the skin layer.
That tension, not component accuracy, is the design problem.

## 2. The skin layer is the dominant error term

Unfilled silicone rubber has thermal conductivity around
0.2 W/(m·K) (heater note §1.1); a published parameter set for
silicone rubber gives k = 0.27 W/(m·K), specific heat
1700 J/(kg·K), density 1100 kg/m³ [7]. Using the more
conservative k = 0.2 with that density and specific heat
(**estimate** — the three numbers are not from one compound):

- Thermal diffusivity α = k/(ρ·c_p) = 0.2/(1100 × 1700)
  ≈ 1.1 × 10⁻⁷ m²/s.
- Characteristic diffusion time L²/α (**estimate**, order of
  magnitude; boundary conditions move the prefactor, not the
  scaling):

  | Depth below surface | L²/α |
  |---|---|
  | 0.5 mm | ~2 s |
  | 1 mm | ~9 s |
  | 2 mm | ~37 s |
  | 3 mm | ~84 s |
  | 5 mm | ~234 s |

- Steady gradient ΔT = q·L/k across 3 mm at the heater note's
  fluxes: 0.8 K at 53 W/m² (covered-normal), 1.8 K at
  117 W/m² (bare-normal), 2.3 K at 150 W/m² (full installed).
  Across 1 mm the same fluxes give 0.27 / 0.59 / 0.75 K.

Consequences. A sensor bonded to the heater element under 3 mm of
silicone reads 0.8–2.3 K hotter than the surface it is
controlling, by an amount that depends on whether the body is
covered — exactly the variable the controller cannot see. The
heater note already handles this by modelling the gradient; the
model's residual error is set by how well the flux is known, and
a surface sensor is what makes the flux observable (element and
surface temperatures together give q = k·ΔT/L directly,
**estimate**). Conversely, a surface sensor alone detects an
element fault ~84 s late at 3 mm depth, during which a stuck-on
zone at 150 W/m² deposits 150 × 84 ≈ 12.6 kJ/m² into a skin layer
whose heat capacity per area is ρ·c_p·L ≈ 5.6 kJ/(m²·K)
(**estimate**) — the fault is fully developed before the surface
sensor has finished reporting it. Two depths it is.

Spatial sampling is the third limit. The heater note's worked
design has 24 zones over 1.9 m², so one zone is ~0.079 m² and a
single centre sensor sits ~14 cm from the zone edge
(**estimate**, square-zone arithmetic). A palm-sized cold contact
or a local hot spot between sensors is invisible to a one-sensor
zone no matter how accurate the part is. This is why the heater
note pairs temperature sensing with per-zone current supervision,
and why perception-grade thermal sensing (job 2) wants a denser
field on hands/face than the 2-per-zone control minimum.

## 3. Candidate technologies at skin temperature

All figures at or near 36 °C, the operating point that matters.

### 3.1 NTC thermistor (recommended field sensor)

Resistance falls exponentially with temperature; conversion uses
the B-constant equation or the more precise Steinhart–Hart
equation [3][4]. Worked example (**estimate** arithmetic on a
representative part: 10 kΩ at 25 °C, B = 3380 K — B values are
defined between two stated temperatures and must be compared on
the same definition [3]):

- R(36 °C) = 10,000 · exp(3380 · (1/309.15 − 1/298.15))
  ≈ 6,680 Ω; sensitivity α = −B/T² ≈ −3.5 %/K, i.e.
  dR/dT ≈ −236 Ω/K.
- Tolerance propagation: ±1 % resistance tolerance is
  ∓0.28 K at 36 °C; ±1 % B tolerance is ±0.11 K (both
  **estimate**, from the equation above). A ±5 % resistance part
  is a ±1.4 K part — tolerance grade, not technology, decides
  whether an NTC is a control sensor. Buy ±1 % or calibrate.
- Lead resistance is a non-issue: 2 Ω of harness in series with
  6,680 Ω at −236 Ω/K is 0.008 K (**estimate**). Two-wire
  everywhere, long thin leads, no Kelvin routing in a flexing
  limb. This is the NTC's decisive body-scale advantage.
- Self-heating is the trap. In a 3.3 V divider with a 10 kΩ
  series resistor the thermistor dissipates ~260 µW continuously
  (**estimate**: I = 3.3/(10,000+6,680) ≈ 0.20 mA,
  P = I²R). Murata defines the dissipation constant δ as the
  power that raises the element 1 °C, and warns it varies
  strongly with mounting and enclosure [3]; Melexis guidance is
  to keep dissipation below 100 µW, better below 20 µW, or pulse
  the measurement [4]. A 47 kΩ series resistor drops dissipation
  to ~25 µW and still gives −12.7 mV/K at the divider node
  (**estimate**) — about 16 ADC codes/K on a 12-bit, 3.3 V ADC
  (LSB 0.81 mV), so resolution is not the constraint. Pulsing
  excitation for ~10 ms once per second (**estimate** duty
  cycle) cuts average dissipation a further ~100× and makes
  self-heating negligible even in an insulated skin where δ is
  small. **Design rule: pulsed or high-series-resistance
  excitation, never a stiff continuous divider.**
- Moisture ingress lowers NTC resistance and reads as false
  warmth [4] — in a skin that may sweat by design
  (`docs/evaporative-skin-hot-room.md`), encapsulation is part
  of the sensor spec, not packaging detail.
- Cost: NTCs are, in Melexis's words, incredibly cheap [4];
  at 48+ per body that matters more than the last 0.1 K.

### 3.2 Platinum RTD, Pt1000 (accurate, wiring-hostile)

Thin-film Pt1000 elements are catalogue parts: 1000 Ω at 0 °C,
TCR 3850 ppm/K, IEC 60751 F0.15 (class A) tolerance, in chips a
few mm long with welded wires, offered in 2- to 4-wire
constructions [5]. Class A tolerance is ±(0.15 + 0.002·|t|) °C,
i.e. ±0.22 °C at 36 °C; F0.1/class AA is ±(0.10 + 0.0017·|t|),
±0.16 °C at 36 °C (tolerance formulas per IEC 60751 as
summarised in vendor application material; **unverified**
against the standard itself, which is paywalled).

The problem is signal size. At 36 °C a Pt1000 is ~1,140 Ω with
dR/dT ≈ 3.9 Ω/K (**estimate** from the 3850 ppm/K TCR [5]).
Exciting at 0.1 mA dissipates only ~11 µW but yields
385 µV/K (**estimate**) — amplifier territory, per sensor or
multiplexed with settling care. And 2 Ω of lead resistance,
negligible for the NTC, is 0.5 K here (**estimate**: 2/3.9).
Three- or four-wire routing fixes that and triples or quadruples
the flexing harness per point. RTDs earn their place where one
accurate point justifies the wiring — a calibration reference, a
battery pack core — not as a 48-point field in moving limbs.

### 3.3 Precision digital ICs (reference nodes, not field)

Texas Instruments' TMP117 specifies ±0.1 °C maximum from
−20 °C to 50 °C with no calibration, 0.0078 °C resolution,
3.5 µA at a 1 Hz conversion cycle, NIST traceability, and up to
four devices per I²C bus [1]. Sensirion's STS35 specifies
±0.1 °C over 20–60 °C, two selectable I²C addresses, and
1.7 µA typical average at one measurement per second [2].
Either part is a better thermometer than anything else in this
note, and both are rigid silicon packages that must live on a
small rigid or flex island inside a skin designed to bend, with
address scarcity (2–4 per bus [1][2]) forcing bus segmentation
or multiplexers at 24-zone scale.

Even these parts self-heat: TI documents ~40 m°C of self-heating
drift for a TMP117 in continuous conversion dissipating 410 µW
in still air, and recommends one-shot mode or a 1 s cycle with
standby to remove it [1]. Inside insulation the same power buys
more drift (**estimate**, direction only). The lesson generalises:
at ±0.1 °C ambitions, *every* sensor is a heater; duty cycle is
part of accuracy.

Right role: a handful of digital-IC reference nodes (torso,
each limb root, head — **estimate** placement) on rigid islands,
used (a) as the absolute-temperature anchor the NTC field is
recalibrated against during isothermal idle periods, and (b) as
the ambient/internal-state sensors of job 3. That converts NTC
drift and tolerance from a per-part calibration burden into a
software correction with a traceable anchor [1][2].

### 3.4 Non-contact infrared (rejected for skin control)

Far-infrared thermopile sensors infer temperature from radiated
power, E = εσT⁴, so accuracy depends heavily on target
emissivity; most plastics and painted surfaces sit at
ε ≈ 0.85–0.95 while bare metals are far lower and mostly reflect
ambient infrared [4]. Worked error (**estimate**): a 36 °C
surface in a 21 °C room, sensor assuming ε = 1.0, reads
35.7 °C if true ε = 0.98, 35.3 °C at ε = 0.95, 34.6 °C at
ε = 0.90, 33.9 °C at ε = 0.85 — a 0.3–2.1 K under-read from
emissivity alone, before field-of-view averaging, window
contamination, or the sensor's own thermal disturbances [4].
Silicone skin, fur, sweat films and clothing each move ε, and
inside the skin there is no line of sight at all. IR keeps one
job: outward-looking, in the head, estimating the temperature of
things about to be touched — where ±1–2 K is information, not a
control input (**estimate**).

Thermocouples are not carried forward: their advantage is range
(hundreds of degrees) that skin never uses, and cold-junction
compensation adds a second sensor to measure the first one's
reference — complexity with no payoff at 36 °C (**estimate**,
qualitative).

## 4. Recommended architecture (estimate)

Per heater zone (24 zones, heater note §4):

- **Element sensor:** ±1 % NTC bonded to the heater element —
  the control input, per heater note §6 layer 1.
- **Surface sensor:** ±1 % NTC ≤1 mm under the touch surface,
  zone centre — perception input, gradient/flux observable with
  the element sensor, and an independent check that the surface
  is where the model says it is.
- **Excitation:** pulsed divider, 47 kΩ class series resistance,
  ~10 ms energised per 1 s sample (**estimate**); ratiometric
  ADC reference so supply variation cancels [4].
- **Readout:** analogue multiplexing per body segment into a
  local ADC (digitise near the skin, per
  `docs/sensor-layer-spec.md`); 48 NTCs at 1 Hz is trivial bus
  load (**estimate**).
- **Reference nodes:** ~6 digital-IC sensors (TMP117/STS35
  class [1][2]) on rigid islands for absolute anchoring and
  internal state.
- **Hands/face:** denser surface-NTC field than 1-per-zone for
  perception spatial resolution (**estimate**; count follows
  the tactile taxel layout, not this note).

Error budget at 36 °C, surface sensor, after one-point
calibration against a reference node (**estimate**, RSS of
independent terms): residual tolerance ~0.1 K, B-tolerance
0.11 K, self-heating (pulsed) <0.02 K, lead resistance 0.01 K,
ADC quantisation ~0.03 K, depth/gradient model residual
0.2–0.4 K. Total ≈ 0.25–0.45 K — inside the ≤0.5 K control
requirement of §1, and dominated by placement physics, not the
part. Spending more on the sensor without fixing depth buys
nothing; that is the note's main quantitative claim.

## 5. Fault detection the physics allows

- **Open/short:** divider node rails — trivially detectable,
  must fail the zone cold (heater note §6).
- **Detached element sensor:** reads surface/ambient instead of
  element temperature; element–surface ΔT collapses or inverts
  relative to commanded power. The two-depth pair makes this
  observable; a single sensor cannot distinguish "detached"
  from "cold room" (**estimate**).
- **Implausible rate:** at full installed 150 W/m² into a 3 mm
  skin layer, bulk heating is ~0.027 K/s ≈ 1.6 K/min
  (**estimate**, §2 heat capacity). A reported jump of >0.5 K
  in one 1 s sample at the element sensor is therefore an
  electrical fault, not physics (**estimate** threshold).
  Surface sensors may legitimately step faster on contact —
  rate limits must be per-depth.
- **Disagreement:** element/surface pair inconsistent with
  commanded power and the §2 gradient model beyond a threshold
  (**estimate:** >1 K sustained) → zone off, flag for service.
  This is a third, software layer under the heater note's
  current supervision and hardware cutoff, not a replacement
  for either.
- **Stuck-at-plausible:** cross-check against neighbouring
  zones and reference nodes during idle; a sensor that never
  moves while its neighbours track room temperature is dead
  (**estimate** test).

## 6. Calibration plan (estimate)

1. Bench: two-point bath or block calibration (e.g. 25 °C and
   40 °C) per NTC before skin assembly; store per-sensor offset
   (and B correction if the two points justify it).
2. Assembly: verify element/surface pair ΔT against the §2
   gradient at known flux on the finished zone — this calibrates
   effective depth, the dominant error term.
3. In service: during isothermal idle (heaters off, body
   equilibrated), re-anchor NTC offsets to the digital-IC
   reference nodes [1][2]; log drift per sensor as a health
   metric. A sensor whose offset walks between anchors is
   ageing or taking on moisture [4] — schedule replacement
   before it becomes a control error.

## 7. Gaps and bench experiments

- **G1.** No published dissipation constant δ for an NTC
  encapsulated in silicone skin; Murata warns δ is
  mounting-dependent [3], so the pulsed-excitation margin is
  arithmetic, not data.
- **G2.** No flex-cycle drift data for chip NTCs or their solder
  joints on flex islands inside a bending skin.
- **G3.** Effective thermal depth of a surface sensor after
  casting (sensor sits where the mould put it, ±0.5 mm class
  placement error is ±0.3 K class gradient error at working
  flux, **estimate**) — unmeasured.
- **G4.** Emissivity of the actual skin/fur/sweat surface
  stack, needed before any outward IR estimate is trusted
  beyond ±2 K.

Experiments, cheapest first:

- **E1.** One heater zone, element + surface NTC pair under
  3 mm silicone: log ΔT vs flux 30–150 W/m², bare and covered;
  verify §2 gradient and diffusion lag. (Shares the rig with
  heater-note experiment E1.)
- **E2.** Self-heating: same NTC, continuous vs pulsed
  excitation, in air and encapsulated; measure δ in situ.
  Settles G1.
- **E3.** Contact step: 20 °C and 40 °C blocks pressed to the
  surface; surface-sensor response time vs depth (0.5/1/2 mm
  castings). Settles the perception-speed claim and G3.
- **E4.** Detach fault injection: lift the element sensor,
  confirm pair-disagreement detection bounds surface
  temperature with the software limit alone, hardware cutoff
  disabled on the bench rig only.
- **E5.** Flex rig: 10⁴ bends at body-relevant radius on the
  sensor island + harness; offset drift before/after. G2.

## Sources

1. Texas Instruments, TMP117 datasheet SNOSD82D (accuracy,
   resolution, current, addresses, self-heating):
   https://www.ti.com/document-viewer/lit/html/SNOSD82D/GUID-7141B872-13AE-4FA3-AF10-2884DCE846AD
2. Sensirion, STS35-DIS product page (accuracy, addresses,
   current): https://sensirion.com/products/catalog/STS35-DIS
3. Murata, Basic Knowledge of Thermistors (B-constant,
   dissipation constant, self-heating):
   https://www.murata.com/products/thermistor/library/basic/properties
4. Melexis, NTC vs FIR Temperature Sensing (self-heating
   guidance, emissivity, moisture, cost):
   https://www.melexis.com/en/news/tech-talks/temperature-measurement-in-high-voltage-equipment
5. IST AG, Pt1000 class F0.15 product sheet (nominal
   resistance, TCR, tolerance class, wire constructions):
   https://www.ist-ag.com/en/print/pdf/commerce_product/249
6. McKemy, The Molecular and Cellular Basis of Cold
   Sensation, ACS Chem. Neurosci. 2013 (human warm/cold
   detection thresholds):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC3588603/
7. Silicone rubber thermodynamic parameters table
   (k, c_p, density):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC10304211/table/polymers-15-02715-t003/

Internal: `docs/skin-heater-technology-comparison.md`,
`docs/evaporative-skin-hot-room.md`,
`docs/sensor-layer-spec.md`, `docs/research-queue.md`.
