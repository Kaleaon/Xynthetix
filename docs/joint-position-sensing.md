# Joint Position Sensing — Encoders for a Synthetic Body

**Date:** 2026-12-18
**Status:** Research doc v1.0 — companion to
`sensing-proprioception-survey.md` (whose §3.1 sets the design rule
"encoders at skeletal joints wherever an axis exists" but names no
parts), `joint-design-survey.md`, `tendon-force-sensing.md`, and
`sensor-readout-electronics.md`.
**Scope:** How to measure joint angle at every skeletal axis of a
synthetic body: magnetic, inductive, capacitive, and optical encoders
plus Hall/resolver/potentiometer baselines, compared from manufacturer
datasheets and product pages. Prices are public list/budgetary prices
read 2026-12-18 where a vendor publishes one; where no price could be
verified, that is said plainly instead of estimated. Derived figures
(phase lag, whole-body cost/power) are computed here and labelled.

## Key findings (up front)

1. **Bits are not accuracy.** A 14-bit encoder's LSB is 0.022°, but the
   parts surveyed carry integral non-linearity (INL) of ±0.7–1.2°
   uncalibrated — 32 LSBs or more [1][2][3]. Effective (noise-limited)
   resolution is a third, smaller number again: one part specifies
   9.8 bits at its fast filter setting and 13.8 bits only at a 16 ms
   filter with a 23 Hz cutoff [2]. Any selection made on headline bits
   is made on the least important of the three numbers.
2. **Default skeletal joint: a 14-bit magnetic absolute IC on-axis at
   the link.** The MA732 class (3×3 mm QFN, SPI, 8–10 µs latency,
   ~$2.40 listed) and AS5047P class (TSSOP-14, SPI + incremental ABI,
   ~$2.99 listed) are the reference points [1][2][4][5]. The magnet
   sits on the link side of the transmission, the IC reads over a
   short SPI stub to a local joint MCU, and posture is known at
   wake-up with no homing motion (§6).
3. **Magnet placement dominates every electronic error term.**
   Eccentricity error scales as 2e/r radians in side-shaft geometry —
   0.1 mm of eccentricity at 15 mm radius is 0.76° — and a ±5°
   magnetisation tilt, a common commercial magnet tolerance, costs
   ~2.5° in orthogonal geometry [6]. Sub-millimetre mechanical
   discipline plus per-joint harmonic calibration at assembly buys
   more accuracy than any part upgrade.
4. **Latency is an interface choice, not a part choice.** The same
   AS5047P silicon answers in 90–110 µs over SPI and 1.5–1.9 µs over
   its DAEC-compensated ABI/UVW outputs [1]. At a 100 Hz posture loop
   even 100 µs costs only 3.6° of phase; at a 1 kHz torque loop it
   costs 36° and is disqualifying, while the µs-class parts cost
   under 4° (§5, computed). Pick the interface for the loop it feeds.
5. **Inductive sensing is the stray-field answer.** The Renesas
   IPS2550 reads a metallic target over PCB coils — no magnet, stray
   field immunity claimed by the manufacturer, <5 µs propagation
   delay, $2.50 budgetary at 1k — at the cost of a designed coil
   (typically 25–30 mm) and an analog sin/cos front end the joint MCU
   must digitise and atan2 [7][8]. Use it where motor/HV fields or a
   through-shaft bind; it does not fit finger joints (§7).
6. **Capacitive modules buy convenience at 10–20× the silicon price.**
   Same Sky AMT22/23 modules specify 0.2° accuracy and a locking shaft
   hub, but are ~28.6 mm wide, 15.7 g, draw 16 mA, need 200 ms
   stationary at startup, and sit in module-class pricing (secondary
   guides say ~$35–55; no current distributor price verified) [9][10].
   Right for a bench joint or a bought-in actuator; wrong as the
   per-axis default across ~40 axes.
7. **Optical incremental is a motor sensor, never a posture sensor.**
   The miniature reflective parts need a ≥22 mm codewheel, assume
   60–85% specular reflectance, and give no absolute position [11].
   In a soft body full of elastomer debris and braid fibre, that
   contrast assumption is the failure mode. No sealed absolute optical
   encoder at joint scale (≤20 mm) was verified in this survey;
   absence is not proven (gap G5).
8. **Dual encoders only where deflection must be observed.**
   Series-elastic joints need an encoder at each end of the elastic
   element by construction — torque lives in a small difference of two
   large angles, which is why one compliant-joint design used 19-bit
   magnetic encoders after the gearbox and torsion bar [12][13].
   Quasi-direct-drive practice is the opposite: one motor-side
   encoder, torque from current [14]. A walking open-source humanoid
   runs 12-bit magnetic encoders with 250 Hz joint traffic on CAN —
   repeatability and latency discipline beat absolute INL in practice
   [15].
9. **Always-on posture sensing is a watt-class idle load.** Forty axes
   of magnetic ICs draw ~1.5–2.0 W continuously (computed, §8) —
   small against the actuation budget, large against sleep. Absolute
   parts re-acquire in milliseconds, so duty-cycling posture sensing
   in sleep is available; the AMT module's 200 ms stationary startup
   argues against duty-cycling it [9].

## 1. What a joint angle sensor must do here

The body plan's open question — minimum proprioceptive set per joint —
is answered elsewhere for tension (`tendon-force-sensing.md`); this
note covers the angle channel. Four requirements separate a body
from a robot arm:

- **Power-on absolute.** A body may wake slumped, held, or mid-fall.
  Posture must be known without a homing sweep through unknown space
  (§6). This single requirement eliminates incremental-only sensing
  at the link.
- **Sealed, fibre-tolerant, read through structure.** The sensor lives
  inside a soft, warm, occasionally sweating envelope. Magnetic,
  inductive, and capacitive sensing read through non-metallic
  structure; optical needs a clean rigid cavity (§4).
- **Many axes, small each.** Tens of axes, several of them inside
  15–20 mm finger joints. Per-axis cost, power, and package size
  multiply; a $40 module and a $2.40 IC are different architectures,
  not different parts (§7, §8).
- **Two loop rates.** Posture/whole-body control at ~100 Hz class and
  joint torque/impedance control up to 1 kHz class impose different
  latency budgets on the same sensor (§5).

Accuracy demand is the surprising one: legged-robot practice (§9)
shows degree-class absolute INL is workable when
repeatability is good and calibration is per-joint. The expensive
accuracy (resolver-class, §4.3) is a reference ceiling, not a target.

## 2. Magnetic absolute encoders (the default)

All four parts below read a diametrically magnetised (two-pole,
in-plane) cylinder centred on the sensing axis; axially magnetised
discs do not work. Air gaps are 0.5–2.5 mm class and the field at the
die is tens of mT [1][2][3].

### 2.1 ams OSRAM AS5047P

14-bit core (0.022°/LSB), SPI absolute plus ABI incremental
(≤4096 steps/rev), UVW, and PWM outputs, with dynamic angle error
compensation (DAEC) and claimed suppression of homogeneous external
stray field. INL is ±0.8° at optimum placement and 25 °C, ±1.0° over
temperature, and ±1.2° with 0.5 mm of x/y magnet displacement at 2 mm
z-distance against the reference magnet [1]. RMS noise is 0.068°.
Propagation delay splits by interface: 90–110 µs for the core/SPI
reading, 1.5–1.9 µs after DAEC at the ABI/UVW interfaces [1]. Supply
current 15 mA max, −40…125 °C, TSSOP-14, power-on time 10 ms [1].
Listed at $2.988 on LCSC (quantity break not shown, read 2026-12-18)
[4]; quantity-1/100 distributor pricing is unverified (gap G2).

The interface split is the design lesson: read absolute posture over
SPI at posture-loop rate, and take commutation/velocity from the
DAEC ABI output at torque-loop rate, from one piece of silicon.

### 2.2 MPS MA732 (MagAlpha)

14-bit headline, but the datasheet is unusually honest about the
filter trade: effective resolution 9.0/9.8/10.5 bits (min/typ/max,
±3σ) at a 64 µs filter time constant, rising to 13.0/13.8/14.5 bits
at 16 ms — where the cutoff has fallen to 23 Hz [2]. INL is 0.7° at
25 °C and 1.1° over −40…125 °C; temperature-induced variation is
0.5° from 25→85 °C [2]. Latency is 8–10 µs constant-speed propagation
delay. Interfaces: SPI, SSI data out, ABZ, 14-bit PWM. Supply
10.2/11.7/13.8 mA (min/typ/max) at 3.0–3.6 V, QFN-16 3×3 mm [2].
Power-up takes 0.6 ms at the fast filter and 260 ms at the slow one
[2]. No stray-field-immunity claim appears in the datasheet — MPS
sells separate stray-field-immune parts, so treat the plain line as
not immune [16]. Listed at $2.40 (quantity unspecified, read
2026-12-18) [5]; DigiKey quantity pricing unverified (gap G2).

### 2.3 MagnTek MT6701

14-bit core, I2C/SSI absolute plus ABZ, UVW, and analog/PWM outputs,
5 µs typ propagation delay [3]. INL ±1.0° typ / ±1.5° max, with the
most honest footnote of the set: typ is room temperature with no
misalignment, max is over temperature at maximum air gap with
worst-case misalignment [3]. Supply 10 mA typ / 14 mA max, SOP-8 or
QFN-16, recommended magnet Ø6×2.5 mm at 0.5–2.0 mm air gap, power-up
≤1.0 ms [3]. No primary distributor price verified (gap G2) — module
prices seen in listings are not IC prices and are not quoted here.

### 2.4 The cautionary parts

The older ams AS5048A/B (SPI/I2C) is the slow, simple ancestor:
14-bit, ~100 µs propagation delay, 15 mA max, no DAEC/ABI [17]. Its
INL figure was not extracted reliably in this survey and is not
quoted (gap G1). It remains in countless hobby designs; its delay is
the §5 cautionary tale. The MPS MAQ430 is the automotive 12-bit
sibling of the MA732 (8 µs latency, 11.7 mA typ, 3×3 mm) [16][18];
its datasheet front page and electrical table disagree on the
temperature range (−40…150 °C vs −40…125 °C), flagged rather than
resolved (gap G6).

## 3. Inductive angle sensors (the stray-field answer)

### 3.1 Renesas IPS2550

Eddy-current sensing: a PCB transmitter coil and two receiver coils
read a plain metallic target; output is absolute sin/cos, single-ended
or differential, programmed over I2C [7]. Accuracy is specified as
≤0.1% of full scale with ideal coils — 0.36° of 360°, and explicitly
coil-design-dependent rather than an IC guarantee [8]. Propagation
delay 3.2/4/4.9 µs (min/typ/max) [8]; the product page states <5 µs
and stray-field immunity with no shielding required [7]. Supply
3.3 V or 5 V, −40…160 °C, AEC-Q100 Grade 0, TSSOP-16 5.0×4.4 mm [7].
Total supply current is ~12–14 mA with typical 25–30 mm coils; smaller
coils need more transmitter drive current [8]. Budgetary price $2.50
at 1k on the product page (read 2026-12-18) [7].

The costs are architectural: a designed PCB coil per joint geometry
(Renesas provides a coil optimizer [7]), a metallic target, and two
ADC channels plus atan2 in the joint MCU. The gains are equally
architectural: no magnet to place, no stray-field error term next to
motors or HV muscle wiring, and through-shaft/hollow geometries the
coil designer can shape.

### 3.2 Microchip LX3302A and generic LDCs

The LX3302A integrates the inductive front end with a 32-bit MCU and
two 13-bit ADCs, outputting SENT/PSI5/PWM/analog at 12-bit resolution
with EEPROM calibration [19]. Microchip's downloadable rotary layouts
— Ø30 mm for 360° absolute, Ø18 mm for 180° — are concrete evidence
of the coil-size floor [20]. Accuracy is system/calibration-dependent;
trade-press claims of <±0.1% FS at room temperature are not a
datasheet guarantee and are labelled as such [21]. Price and latency
unverified (gap G2); SENT/PWM framing will dominate latency, so do
not assume µs-class.

Generic inductance-to-digital converters are not encoders: TI's own
forum guidance puts its LDC1614 reference design at ~1° angular
measurement, with <1° hard due to coil construction and temperature,
and I2C readout capping sample rate [22]. The 28-bit headline on such
parts is the §1 bits fallacy in its purest form.

## 4. Capacitive, optical, and the baselines

### 4.1 Same Sky (CUI) AMT22/AMT23 capacitive modules

12- or 14-bit single-turn absolute (AMT23 over 3-wire SSI, AMT22 over
SPI; AMT22 also offers multi-turn versions with a 14-bit signed turns
counter), 0.2° accuracy, update rate 25 µs at 12-bit and 100 µs at
14-bit, 16 mA unloaded, 200 ms startup with the encoder stationary,
−40…105 °C, 15.7 g, ~28.6 mm wide, shaft bores 2–8 mm via sleeves
[9][10]. Capacitive sensing is not susceptible to contaminants and is
magnetically immune [23] — the genuine advantages over optical and
magnetic respectively. What it costs: module-class money (secondary
guide ~$35–55, unverified; the family's incremental AMT11A launched
at $28.46 at 50 pcs [24]), module-class size, and a startup behaviour
that forbids duty-cycling. Whether the AMT22 turns count survives
power loss is not stated in the datasheet extract and is unverified
(gap G3) — assume re-homing or power continuity until the manual says
otherwise.

### 4.2 Optical incremental

The Broadcom AEDR-8300 is the miniature reflective reference:
5.12×3.96 mm package, but an 11 mm recommended optical radius means a
≥22 mm codewheel, 36–180 LPI quadrature, LED 15 mA typ, codewheel gap
1.0–2.5 mm, misalignment tolerance ±0.38 mm, and no absolute position
or index [11]. Reflective areas must hold 60–85% specular reflectance
[11] — a specification that elastomer debris, braid fibre, skin oils,
and condensation all attack directly. Edge-placement errors are
specified in electrical degrees (typ ~10–16°e) [11]: counting is exact
only while no edges are missed. Verdict: acceptable as a sealed
motor-side commutation/velocity sensor inside a rigid cavity; never
the posture source in a soft body.

### 4.3 Resolver and potentiometer baselines

A resolver with an AD2S1210 converter reaches ±2.5 arcmin (≈0.042°)
accuracy at 10–16-bit selectable resolution [25] — roughly 20× better
than uncalibrated magnetic INL, at resolver size, excitation power,
and per-joint converter cost (price unverified). It is the accuracy
ceiling reference for a test rig or a single critical axis, not a
40-axis candidate. At the other end, long-life conductive-plastic
potentiometers specify ±2% independent linearity (≈±4.8° over a 240°
electrical angle) and 1M-cycle rotational life [26]: absolute at
power-on and trivially read, but wiper wear and degree-class linearity
make them coarse posture/end-stop sensors, not control encoders.
Discrete Hall sin/cos is not a separate category here — the magnetic
ICs of §2 are that, integrated; the IPS2550's analog sin/cos (§3.1)
shows what the un-integrated version costs the joint MCU.

## 5. Error physics and latency

**Resolution ≠ accuracy ≠ repeatability.** 14-bit LSB 0.022°; INL
0.7–1.2°; noise-limited effective resolution 9.8–13.8 bits depending
on filter [1][2][3]. Control loops mostly consume repeatability and
latency; whole-body kinematics consumes calibrated accuracy. Specify
all three separately or the datasheet headline will specify them for
you.

**Eccentricity and tilt.** MPS application note AN142 gives the
side-shaft first-harmonic error amplitude as (2e/r)·(180/π) degrees
for eccentricity e at sensing radius r: e = 0.1 mm at r = 15 mm gives
0.76° (computed from [6]). The formula is side-ring-exact and only
rough elsewhere; the on-axis evidence is the AS5047P's ±1.2° at
0.5 mm displacement [1]. Magnetisation tilt is the second term:
commercial magnets commonly carry ±5° tilt tolerance, and AN142's
orthogonal-geometry approximation atan(½·tan θ) gives ~2.5° at
θ = 5° (computed from [6]). Both terms are first-harmonic in angle,
which is why per-joint harmonic calibration — learn error versus
angle over one revolution at assembly, store coefficients per joint —
is the standard cure and should be an assembly step, not a field
afterthought.

**Temperature.** Budget ~0.5–1° of thermal wander uncalibrated:
MA732 shifts 0.5° from 25→85 °C [2]; AS5047P INL grows ±0.8→±1.0°
over range [1]; MT6701's max INL is specified over temperature [3].
Magnet strength tempco (−0.12 %/°C NdFeB, −0.035 %/°C SmCo [3]) is
mostly compensated ratiometrically inside these ICs; the residual is
what the INL-over-temperature numbers show. A joint thermistor plus
compensation table is cheap insurance where the joint already carries
temperature sensing for the skin.

**Latency → phase lag** (computed, φ = 360·f·τ):

| τ | source | @100 Hz | @1 kHz |
|---|---|---|---|
| 1.9 µs | AS5047P DAEC ABI [1] | 0.07° | 0.68° |
| 4 µs | IPS2550 typ [8] | 0.14° | 1.44° |
| 5 µs | MT6701 typ [3] | 0.18° | 1.8° |
| 10 µs | MA732 [2] | 0.36° | 3.6° |
| 25 µs | AMT 12-bit update [9] | 0.9° | 9° |
| 100 µs | AS5048A / AMT 14-bit [9][17] | 3.6° | 36° |

At a 100 Hz posture loop everything in the table is fine. At a 1 kHz
torque loop only the µs-class rows are. Note the AMT figures are
update periods, not delays — worst-case sample age adds up to one
period more. Filter settings belong in this table too: the MA732's
quiet 16 ms filter is a 23 Hz cutoff [2], which is a latency decision
wearing a resolution costume.

**Stray field.** Homogeneous-field suppression (the AS5047P claim
[1]) is not immunity to a nearby motor's gradient field. Inductive
and capacitive sensing are immune by principle [7][23]; magnetic
sensing near motors and HV muscle wiring needs distance, shielding,
or differential stray-immune parts. No degrees-per-mT stray-field
numbers were extracted in this survey — that is a bench measurement
(gap G4, experiment E3), not a datasheet lookup.

## 6. Power-on absolute, homing, and multiturn

Single-turn absolute parts know posture after their power-on time:
MT6701 ≤1 ms [3], AS5047P 10 ms [1], MA732 0.6–260 ms depending on
filter [2], AMT 200 ms and stationary [9]. For a body that may wake
slumped, held, or mid-fall, this is the safety property: no homing
sweep through unknown space, no posing near zero by hand.

Incremental-plus-index is the opposite: posture is unknown until an
index crossing, and behind gearing the index is ambiguous modulo the
ratio — a 9:1 joint gives nine index pulses per joint revolution
(secondary summary of ODRI practice, labelled as such [27]). Homing
motion in a soft body near people is a hazard and a wear item.
Incremental sensing is acceptable only motor-side, behind an absolute
link-side sensor.

Multiturn is needed only where travel at the sensed shaft exceeds one
turn (cable-wrap joints, geared motor-side sensing). The AMT22's
14-bit signed turns counter exists [10]; its retention across power
loss is unverified (gap G3). Design rule: **every skeletal axis
absolute single-turn at the link; multiturn only where mechanics
demand it; incremental only as a motor-side supplement, never the
posture source.**

## 7. Small joints: the finger test

A 15–20 mm finger joint is the packaging filter. Fits: MA732/MAQ430
(3×3 mm QFN plus a Ø3–6 mm magnet [2][16]), MT6701 (SOP-8/QFN-16 plus
Ø6×2.5 mm magnet at 0.5–2.0 mm gap [3]), AS5047P/AS5048A (TSSOP-14
plus Ø6–8 mm magnet [1][17]). The magnet and its retaining structure,
not the IC, set the joint diameter. On-axis placement needs shaft-end
access; side-shaft placement frees the shaft centre for tendon
routing at the cost of the §5 eccentricity/tilt terms — for a finger,
where the tendon wants the centre, that trade may be forced, and
harmonic calibration stops being optional.

Does not fit: AMT22/23 module (~28.6 mm, 15.7 g [9]), AEDR-8300
codewheel (≥Ø22 mm [11]), IPS2550 typical coils (25–30 mm [8]),
LX3302A library coils (Ø18 mm for 180° only, Ø30 mm for 360° [20]).

Where no axis exists at all, flex/stretch sensing is the fallback and
its published numbers set expectations: resistive flex glove work
reports 0.55–5.37% calibration uncertainty depending on finger for
aggregate flexion [28], and classic bend-sensor characterisation
shows large time-varying decay in some commercial parts (one part's
step response fell 31.8% in 30 s; another held 0.8% FS error at 30 s)
[29]. Degree-to-tens-of-degrees aggregate estimates: redundancy and
contact-adjacent sensing, not per-joint control feedback. This
matches the proprioception survey's rule — soft sensing supplements
encoders, it does not replace them.

## 8. Whole-body worked example (~40 sensed axes)

Stated assumption: ~40 sensed skeletal axes. Sensor silicon only;
magnets, PCBs, connectors, and harness are excluded and will exceed
silicon cost in every architecture. Prices read 2026-12-18; power
computed from datasheet currents.

| Architecture | Per axis | 40 axes | Power/axis | 40-axis power |
|---|---|---|---|---|
| Magnetic IC, MA732 @ $2.40 listed [5] | $2.40 | $96 | 3.3 V × 11.7 mA typ = 39 mW [2] | 1.54 W typ (1.82 W max) |
| Magnetic IC, AS5047P @ $2.99 listed [4] | $2.99 | $120 | ≤3.3 V × 15 mA = 50 mW [1] | ≤1.98 W |
| Inductive, IPS2550 @ $2.50 @1k budgetary [7] | $2.50 | $100 @1k pricing | 3.3 V × 12–14 mA = 40–46 mW [8] | 1.58–1.85 W |
| Capacitive module, AMT23 ~$35–55 (secondary, unverified) | $35–55 | $1,400–2,200 | 5 V × 16 mA = 80 mW [9] | 3.2 W |

Dual-encoder joints double the relevant row for those axes. The
always-on 1.5–2 W is a real idle line item: duty-cycle posture
sensing in sleep (absolute parts re-acquire in ms, §6), except the
AMT row, whose 200 ms stationary startup forbids it [9].

**Harness.** SPI per joint to a local joint MCU is the recommended
topology: four wires plus power on a short stub, and the body bus
carries joint state, not raw encoder traffic — Berkeley Humanoid Lite
runs four 1 Mbps CAN buses (one per limb) with actuator/IMU traffic at
250 Hz [15]. Body-length SPI daisy chains fail on chip-select fan-out,
signal integrity, and one-fault-kills-the-chain. SSI has the same
fan-out problem, and the AMT23 variant is single-ended [9] — keep runs
short. ABZ home-runs three signal wires per axis with no absolute
posture: motor-side supplement into the joint MCU's timer only. I2C
parts (MT6701, AS5048B) collide on fixed addresses on a shared bus —
fine point-to-point to a joint MCU, poor as a body bus. In every
architecture the encoder is never the CAN node; the joint MCU is, and
its cost/power belong in the joint-electronics budget — but the
sensor choice changes its load (sin/cos inductive needs ADC channels
and atan2; digital magnetic needs an SPI peripheral).

## 9. What robot practice actually uses

- **Series-elastic joints: dual encoders by construction.** One at
  each end of the elastic element; deflection is the difference,
  torque is k·deflection, and the link-side encoder also gives
  absolute link position. The SEA literature states it plainly:
  usually two encoders are needed at each joint [12]. Because torque
  lives in a small difference of two large angles, resolution demand
  rises: one compliant-joint design paired a 12-bit motor-side
  optical encoder with 19-bit magnetic encoders after the harmonic
  drive and after the torsion bar [13]. Industrial SEA actuators use
  three (motor, both sides of spring) [30].
- **Quasi-direct-drive: single motor-side encoder.** MIT Mini Cheetah
  modules are motor + single-stage planetary + controller + position
  sensor, identical at every joint, with torque inferred from current
  [14]. Low gear ratio is what makes motor-side-only sensing honest:
  link angle ≈ motor angle ÷ ratio, with little hidden compliance.
- **The existence proof for "good enough":** Berkeley Humanoid Lite
  (open source) puts a 12-bit-class AS5600 magnetic encoder in every
  actuator, runs joint traffic at 250 Hz over per-limb CAN, and walks
  under a 25 Hz policy [15]. Degree-class INL did not stop it;
  repeatability, latency discipline, and per-joint calibration carried
  the design. That is the accuracy bar a synthetic body must clear,
  and §2's parts clear it with margin to spare after calibration.

The pattern across all three: **encoder count follows transmission
compliance, not joint importance.** Rigid/QDD axes get one absolute
sensor; elastic or high-ratio axes get two; tendon-driven axes get the
link-side absolute sensor plus the tension channel from
`tendon-force-sensing.md`, because tendon stretch and capstan friction
make motor-side angle a claim about the joint, not a measurement of
it.

## 10. Recommendation

1. **Default axis:** 14-bit magnetic absolute IC (MA732 class for
   size, AS5047P class where DAEC ABI velocity/commutation is wanted)
   on-axis at the link, SPI to the joint MCU, harmonic calibration at
   assembly, coefficients stored per joint.
2. **Stray-field / through-shaft axes:** IPS2550-class inductive with
   a designed coil, accepting the ADC/atan2 load. Decide per joint by
   measured field at the sensor location (E3), not by anxiety.
3. **Bought-in modules (AMT22/23):** bench rigs and purchased
   actuators only; never the 40-axis default.
4. **Optical incremental:** sealed motor-side supplement only.
5. **Dual encoders:** series-elastic and high-ratio axes; single
   absolute elsewhere; flex/stretch as redundancy where no axis
   exists.
6. **Sleep:** duty-cycle posture sensing; wake on tactile/IMU event,
   re-acquire absolute posture in ms before moving.

## 11. Gaps

- **G1.** AS5048A INL not reliably extracted; not quoted.
- **G2.** Prices unverified: MT6701, LX3302A, MAQ430, current AMT22/23
  distributor price, quantity-1/100 breaks for AS5047P/MA732.
- **G3.** AMT22 multiturn retention across power loss unstated in the
  datasheet extract.
- **G4.** No stray-field error in degrees per mT for magnetic parts
  near motors/HV drive — bench item (E3).
- **G5.** Sealed absolute optical encoder at ≤20 mm: none verified;
  absence not proven.
- **G6.** MAQ430 temperature range contradiction between datasheet
  front page and electrical table.
- **G7.** No published harmonic-calibration residual for these ICs in
  a robot joint (as opposed to bench fixtures) — how much of the
  0.7–1.2° INL survives calibration under load, temperature, and
  magnet ageing is unmeasured in the sources read.
- **G8.** Long-term magnet retention/ageing in a warm elastomer body
  (adhesive creep moving the magnet = eccentricity drift) has no
  published data found.

## 12. Bench experiments

- **E1. Calibration residual.** One MA732-class joint on a rotary
  stage: INL before/after harmonic calibration, repeated at 20 °C and
  40 °C (warm-body range), and after deliberate 0.1/0.25/0.5 mm magnet
  offsets. Decides whether G7 is a footnote or a design driver.
- **E2. Latency under load.** SPI read age vs ABI edge age on an
  AS5047P at joint-MCU loop rates; verify the 90–110 µs vs 1.5–1.9 µs
  split on the bench, not the datasheet.
- **E3. Stray-field map.** Magnetic IC at realistic distances from a
  running joint motor and from HV muscle drive wiring; error in
  degrees vs field in mT. Sets the magnetic/inductive boundary per
  joint (G4).
- **E4. Finger package.** Ø15–20 mm joint mock-up: side-shaft magnetic
  placement with tendon through centre; measure eccentricity/tilt
  terms against §5 predictions.
- **E5. Sleep duty-cycle.** Wake latency and first-valid-posture time
  for duty-cycled magnetic axes, including bus re-acquisition.
- **E6. Magnet retention.** Magnet bonded into elastomer/printed
  carriers, thermal-cycled 20–45 °C, eccentricity drift measured over
  weeks (G8).

## Sources

1. ams OSRAM AS5047P datasheet — https://datasheets.ibselectronics.com/AS5047P-ATSM-ams-datasheet-42223660.pdf
2. MPS MA732 datasheet — https://docs.rs-online.com/8828/A700000013716090.pdf
3. MagnTek MT6701 datasheet Rev 1.0 — https://wiki.lilygo.cc/datasheet/MT6701_Rev.1.0.pdf
4. LCSC AS5047P listing ($2.988, read 2026-12-18) — https://www.lcsc.com/product-detail/C962063.html
5. Aetrix MA732 listing ($2.40, read 2026-12-18) — https://www.aetrixelec.com/products/detail/ma732gqz-11426987
6. MPS AN142, linearity in side-shaft configuration — https://www.monolithicpower.com/en/an142-linearity-in-side-shaft-configuration-what-should-one-care-about
7. Renesas IPS2550 product page (budgetary $2.50 @1ku, read 2026-12-18) — https://www.renesas.com/en/products/ips2550
8. Renesas IPS2550 datasheet — https://gr.mouser.com/datasheet/3/1166/1/REN_IPS2550_Datasheet_DST_20240424.pdf
9. Same Sky AMT23 datasheet — https://www.verical.com/datasheet/cui-devices-capacitive-encoder-amt233a-v-7002862.pdf
10. Same Sky AMT22 datasheet — https://www.ickey.cn/static-pf/datasheet/32/f7/9e92/32/44e4c31b29006953c66f4bc21fc2c87e.pdf
11. Broadcom AEDR-8300 datasheet — https://www.mouser.ch/datasheet/2/678/avgos01260_1-2290877.pdf
12. Series-elastic actuator comparison (PMC) — https://pmc.ncbi.nlm.nih.gov/articles/PMC7521626/
13. Tsagarakis et al., compliant joint design, IROS 2013 — http://vigir.missouri.edu/~gdesouza/Research/Conference_CDs/IEEE_IROS_2013/media/files/2419.pdf
14. MIT Mini Cheetah actuator thesis record — https://dspace.mit.edu/entities/publication/366b9908-542d-4ba3-a6f6-fbf36ad07862
15. Berkeley Humanoid Lite thesis (EECS-2025-207) — https://digicoll.lib.berkeley.edu/record/321567/files/EECS-2025-207.pdf
16. MPS MAQ430 product page — https://www.monolithicpower.com/en/maq430.html
17. ams AS5048A datasheet — https://static.datasheets.com/doc/5135196-ams-as5048a-htsp-500-ds.pdf
18. MPS MAQ430 datasheet — https://lv.mouser.com/datasheet/2/277/MAQ430GQE_AEC1_Z-2945307.pdf
19. Microchip LX3302A datasheet — https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/73/20006306B.pdf
20. Microchip sensor library article (coil layouts) — https://www.microchip.com/en-us/about/media-center/blog/2021/simplify-your-next-position-sensor-design-with-microchip
21. Inductive position sensor accuracy claims (trade press) — https://www.electronicdesign.com/technologies/analog/article/21808705/11-myths-about-inductive-position-sensors
22. TI LDC1614 forum guidance — https://e2e.ti.com/support/sensors-group/sensors/f/sensors-forum/847062/ldc1614-thin-6-8-10-12-and-16-diameter-rotary-angle-sensors
23. DigiKey / Same Sky capacitive encoder article — https://www.digikey.lu/en/articles/position-feedback-without-trade-offs-using-same-sky-capacitive-encoders
24. AMT11A launch price (trade press) — https://www.controleng.com/products/amt11a-series-incremental-encoder/
25. Analog Devices AD2S1210 datasheet — https://xonstorage.z8.web.core.windows.net/pdf/analogdevices_ad2s1210sstzeprl7_apr22_xonlink.pdf
26. Bourns long-life potentiometer datasheet — https://www.bourns.com/data/global/pdfs/91-95LL.pdf
27. ODRI joint calibration summary (secondary) — https://humanoid.guide/humanoid-joint-calibration-zero-offset/
28. Multisensory data glove, flex-sensor calibration uncertainty — https://core-varnish-new.prod.aop.cambridge.org/core/services/aop-cambridge-core/content/view/1CC9FFE6DE38E5D938DC6260CC32A5B4/S2631717624000252a.pdf/synergistic_grasp_analysis_a_crosssectional_exploration_using_a_multisensory_data_glove.pdf
29. Wearable finger posture sensing characterisation (PMC) — https://pmc.ncbi.nlm.nih.gov/articles/PMC555583/
30. Industrial SEA actuators (MDPI) — https://www.mdpi.com/2076-0825/9/1/6
