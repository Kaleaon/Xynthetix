# Sensor Readout Electronics — How Taxel Signals Get Digitised, Multiplexed, and Bussed

**Date:** 2026-12-04
**Status:** Research doc v1.0 — companion to `sensor-layer-spec.md`,
`sensing-proprioception-survey.md`, and
`conductive-yarn-tactile-sensing.md`
**Scope:** The readout electronics for the sensor layer: resistive and
capacitive front ends, analog multiplexing, ADC selection, scan-rate and
power arithmetic, and costed bills of materials — all priced from public
listings read 2026-12-04. This doc answers *how the signal gets from the
taxel to the bus*. It does not re-cover taxel physics (see the survey),
yarn selection (see the conductive-yarn doc), or the bus architecture
itself (see the sensor-layer spec: digitise near the skin, 3.3 V rail,
event-driven reporting, ~8,000 channels).

## Key findings (up front)

1. **A voltage divider is the right resistive front end for our taxels —
   constant-current excitation is not, at a single range.** An FSR spans
   ~200 Ω (hard press) to ~100 kΩ (light touch) to open circuit — a 500:1
   range. A divider with a 10 kΩ reference reads all of it (65 mV to
   3.0 V on a 3.3 V rail); a constant-current source saturates above
   33 kΩ at 100 µA and falls below 3 LSB at 200 Ω at 10 µA (§2.1–2.2).
   Constant current (and its cousin the transimpedance amplifier) only
   wins where the resistance range is narrow — strain gauges and load
   cells, i.e. the HX711's world, not the FSR's.
2. **The cheap analog mux is the most expensive mistake in the chain.**
   A CD74HC4067 costs $0.92 but its 70 Ω typical / 240 Ω maximum
   on-resistance at 3.3–4.5 V corrupts a hard-press FSR reading by
   +35% (typical) to +120% (maximum), and its µA-class off-leakage
   across 15 unselected channels can inject ~136 mV of error into a
   light-touch reading. A 3 Ω / pA-leakage mux (ADG708, $2.77–7.54;
   TMUX1108, $2.10) cuts both errors to ~1.5% and ~14 µV. The mux is
   3% of the patch BOM and 100% of the accuracy budget — buy the good
   one (§4.2).
3. **There is a 13× cost gap between the two honest architectures, and
   both are defensible.** A 16×16 (256-taxel) hand patch costs ~$8.25
   in readout silicon as mux + MCP3008 (~$17.18 with its MCU,
   ~$0.067/taxel, ~293 Hz frame at 3.3 V) versus ~$99 in CDC chips
   as 20× AD7147 (~$112.95 with MCU and fan-out, ~$0.44/taxel,
   111 Hz, no mux error at all). The CDC route costs ~$3,168 in chips
   for an 8,000-taxel body (~$3,614 per patch all-in); the mux route
   costs ~$264 in chips (~$550 all-in) (§6). The CDC buys accuracy,
   shielding, and zero analog routing; the mux route buys a body you
   can afford. Recommendation: mux + ADC for area skin, CDC for
   hotspots and calibration references (§10).
4. **No surveyed capacitive part does mutual capacitance.** AD7147,
   AD7746, FDC2214, FDC1004, and MPR121 are all single-electrode
   (self-capacitance) devices. Touchscreen-style mutual-capacitance
   row/column arrays need a different front end, which is unsurveyed
   (gap G4).
5. **Frame rate is set by the ADC, not the taxel count — until the bus
   runs out.** One MCP3008 scans a 256-taxel patch at ~293 Hz (3.3 V
   floor); four ADS1115s manage 13.4 Hz; one AD7147 module does 111 Hz
   for its 13 taxels in parallel. At full-body scale every architecture
   produces 14–16 Mbit/s of raw data — which is why the spec's
   event-driven rule is load-bearing, not optional (§5, §7).
6. **Power is a non-issue for the readout chain and a real issue for
   the wrong CDC.** A mux + ADC patch draws ~3 mW of readout power
   (excluding MCU); 32 patches ≈ 100 mW. An AD7147 body draws 2.0 W
   at full rate (59 mW in low-power mode). An FDC2214 body would draw
   ~14 W — that part is a proximity sensor, not a skin part (§8).
7. **The connector problem is still open, but it is now priced.**
   0.5 mm-pitch FFC/FPC connectors cost $0.77–$1.84 per position-set
   at DigiKey; the cheapest ZIF example found is rated for only 30
   mating cycles. A serviceable skin needs a connector strategy, not
   just a connector (§9).
8. **Two availability flags:** AD7746 shows a 52-week manufacturer
   lead time with a 1,000-piece minimum (gap G1), and TI lists one
   FDC2214 reel variant as obsolete (gap G2). Neither part should be
   designed in without a fresh availability check.

---

## 1. The taxel's electrical problem

Everything in this doc is sized against the taxel resistances the
companion docs already established:

| Taxel / element | Resistance range | Source |
|---|---|---|
| Interlink 402 FSR (discrete film) | open circuit (no load) → 100 kΩ (light) → 200 Ω (max pressure); 0–100 N | Adafruit FSR tutorial [1] |
| Tekscan FlexiForce A201 (discrete film) | open circuit → ~300 kΩ pressed (vendor description); ranges 4.4 / 111 / 445 N; drift <5% per log-decade; ≥3M actuations | Tekscan [3], SparkFun [4] |
| Silver-coated nylon yarn (Shieldex HCB) | 300 Ω/m; a 20 cm lead is 60 Ω | Conductive-yarn doc [36] |
| Stainless thread (Adafruit 641) | 32.8 Ω/m; a 20 cm lead is 6.6 Ω | Conductive-yarn doc [36] |
| PEDOT:PSS-coated yarn (lab) | ~10 kΩ/m (composite) to ~250 kΩ/m (dip-coated sisal) | Conductive-yarn doc [36] |
| Capacitive taxel, 1 cm² / 1 mm silicone | ~2.7 pF unloaded, ~5.4 pF at 50% compression | Conductive-yarn doc §8.4 [36] |

Three consequences follow before any part is chosen:

- **The resistive range is 500:1 or more** (200 Ω to 100 kΩ, plus open
  circuit). Any front end must handle that span without range switching
  if it wants to be cheap — this is what kills constant-current (§2.2).
- **Lead resistance is not negligible against the sensing resistance.**
  A 20 cm silver-yarn lead (60 Ω) is 30% of a hard-pressed FSR's
  200 Ω. Lead resistance belongs in the error budget, not in the
  rounding (§2.1, §4.2).
- **The capacitive signal is picofarads.** A 2.7 pF taxel needs a
  femtofarad-resolution converter sitting millimetres away — which is
  exactly the sensor-layer spec's "digitise near the skin" rule, and
  why §3 is a CDC survey rather than an ADC survey.

All prices below are single-unit retail from public listings read
2026-12-04 unless marked otherwise (TI store prices are 1,000-unit
unless noted). Prices move; the *ratios* between architectures are the
durable result.

---

## 2. Resistive taxel readout: four front ends, worked

### 2.1 Voltage divider — the default

Circuit: taxel `R_t` in series with a fixed reference `R_ref` across
the 3.3 V rail; the ADC reads the junction.
`Vout = Vcc · R_t / (R_ref + R_t)`.

With `R_ref = 10 kΩ`, `Vcc = 3.3 V`, on the Interlink 402 range [1]:

| Taxel state | R_t | Vout | 12-bit ADC (0.81 mV/LSB) |
|---|---|---|---|
| Hard press | 200 Ω | 64.7 mV | 80 LSB |
| Mid press | 10 kΩ | 1.650 V | 2,043 LSB |
| Light touch | 100 kΩ | 3.000 V | 3,724 LSB |
| No touch | open | 3.300 V | full scale |

The divider covers the whole 500:1 range in one fixed circuit, which
is its decisive virtue. Its vices are known and manageable: the
response is nonlinear (resolution is compressed at the hard-press end:
200 Ω → 270 Ω is only a 22 mV step, ~27 LSB), and the reference
resistor's tolerance and temperature coefficient enter directly — use
0.1% thin-film references, not 5% carbon. Current draw is worst at
hard press: `3.3 V / 10.2 kΩ = 323 µA`, i.e. 1.07 mW while that taxel
is selected — but in a scanned array only one taxel per mux is
energised at a time, so patch-average divider power is sub-mW (§8).

**Divider + mux error (worked).** In the usual topology the mux sits
in series with the taxel leg, so its on-resistance `R_on` adds to
`R_t` and the readout infers `R_t + R_on`:

| Mux | R_on | Inferred R at true 10 kΩ | Inferred R at true 200 Ω |
|---|---|---|---|
| CD74HC4067, typ @4.5 V [14] | 70 Ω | 10,070 Ω (+0.7%) | 270 Ω (**+35%**) |
| CD74HC4067, max @4.5 V [14] | 240 Ω | 10,240 Ω (+2.4%) | 440 Ω (**+120%**) |
| ADG708, typ [17] | 3 Ω | 10,003 Ω (+0.03%) | 203 Ω (+1.5%) |
| TMUX1108, typ [18] | 2.5 Ω | 10,003 Ω (+0.03%) | 203 Ω (+1.25%) |

Two aggravations: `R_on` is *not* constant — the 4067's varies with
signal voltage and temperature (its 70 Ω is a mid-scale typical; at
the 3.3 V rail a secondary source reports >250 Ω [15]), so the error
cannot be calibrated out as a fixed offset; and the same 60 Ω of
silver-yarn lead (§1) stacks on top. The ADG708's flatness is
0.75 Ω [17], so its error *is* nearly a fixed offset and can be
calibrated out. **Rule: never put a 4067-class mux in series with a
low-resistance taxel leg. If the mux must be in the current path, it
must be a ≤5 Ω part.**

There is one escape hatch, and it is architectural: put the mux on
the *sense* side, after a per-taxel divider, where it sees only the
ADC's input current (≈0). Then `R_on` drops ~0 V and is harmless —
but that costs one reference resistor per taxel instead of one per
mux, and the divider current then flows continuously rather than only
when selected. For a 256-taxel patch at worst-case 323 µA per divider
that would be 83 mA / 274 mW if all dividers were live — so the
per-taxel-divider variant needs its dividers power-gated, which is
its own mux. The series-mux topology with a low-`R_on` part is the
better trade.

### 2.2 Constant-current excitation — linear, but range-bound

Circuit: a current source forces `I_exc` through the taxel;
`V = I_exc · R_t`. The output is linear in resistance (the divider's
nonlinearity disappears), and lead resistance drops out of the
measurement if the voltage is sensed Kelvin-style at the taxel. But
the compliance headroom kills it for FSRs:

- At `I_exc = 100 µA`: 200 Ω → 20 mV (fine); 10 kΩ → 1.0 V (fine);
  100 kΩ → **10 V — saturates against the 3.3 V rail**. Maximum
  readable resistance at 100 µA is `3.3 V / 100 µA = 33 kΩ`.
- At `I_exc = 10 µA`: 100 kΩ → 1.0 V (fine); 200 Ω → **2 mV =
  2.5 LSB on a 12-bit 3.3 V ADC — unreadable**.

No single current covers the FSR's 500:1 range. Constant current
needs switched current ranges (×10 steps, with the switching logic
and settling that implies) or it belongs to sensors whose resistance
spans less than ~10:1 — RTDs, strain gauges, and the PEDOT yarn
strain sensors *within* their working window. It is the right answer
for the proprioception strain channels (where the yarn doc's
PEDOT/silver sensors move over a narrow band around a known baseline)
and the wrong answer for touch taxels. A practical constant-current
source for this job is a Howland source or a dedicated current-source
IC driven from the 3.3 V rail; no part is costed here because the
topology is not recommended for the touch path (gap: if a later
design wants CC for strain channels, cost an LM334-class source or an
op-amp Howland stage then).

### 2.3 Wheatstone bridge + instrumentation amplifier — for small signals

A bridge measures *small fractional* resistance changes: with all four
arms near `R`, a fractional change `ΔR/R` gives `Vout ≈ Vexc ·
ΔR/(4R)`. For a strain gauge at `ΔR/R = 0.1%` on a 3.3 V excitation
that is 0.8 mV — which is why bridges pair with an instrumentation
amplifier or a dedicated bridge ADC. The HX711 (§5) is exactly this
combination on one chip: 24-bit Σ-Δ ADC with a PGA of 32/64/128 and
±20 mV full-scale at gain 128 [23].

For our touch taxels the bridge is the wrong tool: an FSR's resistance
changes by 500:1, not 0.1%, so a bridge spends its range in the first
few percent of press and then saturates. Bridges belong in this
programme in exactly two places: tendon-force load cells (if any are
ever discrete rather than FBG — see the sensing survey §3.4) and
calibrated strain-gauge joint sensors. Do not bridge an FSR.

### 2.4 Transimpedance amplifier (TIA) — current sensing, same range problem

Circuit: taxel between excitation and an op-amp virtual ground;
`Vout = −Vexc · R_f / R_t`. The TIA measures current, so like
constant-current it is linear in *conductance*, and it has one genuine
advantage over the divider: the mux can be placed *after* the TIA, on
the op-amp's low-impedance output, where `R_on` is irrelevant. But
the range problem is identical to §2.2, inverted: with `R_f = 10 kΩ`,
`Vexc = 3.3 V`, a 200 Ω taxel demands −165 V of output (saturates);
with `R_f = 100 Ω`, a 100 kΩ taxel gives 3.3 mV (4 LSB). The TIA
needs switched feedback resistors to span an FSR — same cost as
switched current ranges, plus one op-amp per column. Verdict: TIA is
the right front end for *photodiode-class* signals and for a
fixed-range strain channel; for touch taxels the divider wins on
parts count, power, and range.

### 2.5 Resistive front-end verdict

| Front end | FSR 500:1 range? | Linearity | Parts/taxel | Verdict for touch |
|---|---|---|---|---|
| Voltage divider | Yes, one fixed circuit | Nonlinear (fine — calibrate in software) | 1 resistor + shared ADC | **Use this** |
| Constant-current | No (needs range switching) | Linear in R | Current source + ADC | Strain channels only |
| Wheatstone bridge | No (saturates) | Linear for small ΔR/R | 3 resistors + in-amp/ADC | Load cells / strain gauges only |
| Transimpedance amp | No (needs switched R_f) | Linear in 1/R | 1 op-amp + R_f per column | Hotspot / fixed-range only |

---

## 3. Capacitive readout: capacitance-to-digital converters

The sensor-layer spec already names the AD7147 [37]; this section
prices it and its alternatives against the same job — a ~2.7 pF taxel
needing femtofarad resolution, digitised millimetres from the skin.

### 3.1 CDC comparison (all figures from the linked datasheets/listings)

| Part | Channels | Resolution | Range | Update rate | Interface | Supply / active current | Price (single unit) |
|---|---|---|---|---|---|---|---|
| **AD7147** (ADI) [5][6] | 13 | 16-bit Σ-Δ, fF resolution | ±8 pF on the -500 variant (a -1500 variant extends the range) | 9 ms all 13 inputs (111 Hz) | SPI (AD7147A) / I²C (AD7147A-1), 4 addresses | 2.6–3.6 V, 1 mA full / 29 µA low-power | **$4.95** (DigiKey cut tape); $2.90 @500 |
| **AD7746** (ADI) [7][8][9] | 2 | 24-bit, 4 aF resolution, 21 ENOB | ±4 pF change, up to 17 pF common-mode (CAPDAC) | 10–90 Hz | I²C | 2.7–5.25 V, 4.25 mW typ | $4.95 @1,000 (ADI list); single-unit price unverified — see G1 |
| **AD7747** (ADI) [7] | 2 | 24-bit, 4 aF | ±8 pF change | 10–90 Hz | I²C | as AD7746 | $4.60 @1,000 (ADI list) |
| **FDC2214** (TI) [10][11][13] | 4 | 28-bit (LC resonant) | 250 nF max input (with inductor) | 4.08 kSPS one channel (~1.02 kSPS/ch with 4 active) | I²C, 2 addresses | 2.7–3.6 V, 2.1 mA active | **$4.84** (TI store, RGHR); $4.75 @1,000 (2015 launch) |
| **FDC1004** (TI) [12][13] | 4 | 0.5 fF resolution, 16-bit noise performance | ±15 pF, up to 100 pF offset | 100/200/400 S/s programmable | I²C, 2 addresses | 3.3 V, 750 µA active / 29 µA standby | **$3.67** (TI store, DGST); $2.50 @1,000 (2014 launch) |
| **MPR121** (NXP, via Adafruit) [25] | 12 | filtered digital output per electrode, baseline tracking on-chip | touch/proximity electrodes | register-configurable sampling | I²C, 4 addresses (0x5A–0x5D) | 3.3 V-only chip (breakout adds regulator + level shifting) | **$7.95** breakout (Adafruit); bare-chip price unverified — see G8 |

Notes on the table:

- **AD7147 is the spec's part and still the right default.** 13
  channels per chip is the highest density surveyed, the 9 ms
  all-channel update is the fastest frame rate, it has an active
  shield output (ACSHIELD, 250 kHz) for driving guard electrodes, and
  on-chip automatic calibration and environmental compensation [5]. It
  is the part iCub's skin uses per the sensing survey [38], so it is
  the only CDC here with a whole-body humanoid deployment behind it.
  The two variants matter: AD7147A is SPI, AD7147A-1 is I²C — order
  the -1 for a bus architecture (gap G12: confirm which variant the
  $4.95 DigiKey listing covers).
- **AD7746/AD7747 are precision instruments, not array parts.** 4 aF
  resolution and 21 effective bits are wasted on a 2.7 pF taxel that
  moves by picofarads, and 2 channels per chip at 10–90 Hz makes the
  per-taxel cost absurd (§6: $2.48/taxel). Worse, the part carries a
  52-week manufacturer lead time and a 1,000-piece minimum order as of
  2026-12-04 [9]. Keep it for a calibration/reference instrument, not
  for the skin. Its one lesson for the design: the datasheet's CAPDAC
  (programmable on-chip capacitance that nulls up to 17 pF of fixed
  common-mode capacitance) is the mechanism every CDC needs, because
  flex and yarn parasitics will exceed the taxel capacitance itself —
  budget a per-taxel offset-null in software or in the part.
- **FDC2214 measures frequency, not charge.** Its LC-tank resonant
  architecture (sensor capacitance + inductor, excitation 10 kHz–
  10 MHz) makes it nearly immune to amplitude noise and EMI [10][11],
  and its 28-bit output and 0.3 fF rms noise at 100 SPS are the best
  raw numbers here. But it needs one inductor per channel, draws
  2.1 mA (the hungriest CDC surveyed), and its 4 channels make it
  $1.21/taxel (§6). It is a proximity/level sensor that happens to
  measure capacitance — use it where EMI immunity matters most (near
  DEA drive lines), not as the area skin.
- **FDC1004 is the low-power compromise.** 750 µA active, 100 pF
  offset handling (so the CDC can sit centimetres from the taxel
  instead of millimetres — "remote sensing in harsh environments" per
  TI [12]), and shield drivers on-chip. Its 100/200/400 S/s output
  rate is per-chip, so 4 channels share it (25–100 S/s per channel at
  full rate). At $0.92/taxel it is cheaper than the AD7147 per taxel
  only if you ignore that it has 4 channels to the AD7147's 13 — it
  is not; §6 does the honest division.
- **MPR121 is a touch controller, not a pressure sensor.** It is the
  cheapest way to get 12 capacitive channels onto I²C with zero analog
  design (filtering and baseline tracking on-chip [25]), and at $7.95
  for a finished breakout it is the fastest prototyping route. But it
  reports touch/no-touch with a filtered capacitance value — it is
  designed for buttons, not calibrated pressure — so it answers
  "is something touching here" and not "how hard". Use it for
  presence/proximity zones, not for the pressure map.

### 3.2 Self-capacitance vs mutual capacitance

Every part in §3.1 measures **self-capacitance**: one electrode
against ground (AD7147: "single-electrode capacitance sensors" [5];
FDC2214/FDC1004: grounded LC tank / grounded sensor [11][12]). The
taxel is one plate; the body/environment is the other. That is the
right physics for a skin — a touch changes the electrode's
capacitance to its surroundings, and the active shield (AD7147) or
shield driver (FDC1004) guards the electrode against stray fields.

**Mutual capacitance** — drive one row, sense the charge coupled into
a column, the touchscreen pattern — is a different front end: it needs
a transmitter and a receiver per crossing, and none of the surveyed
parts provides it. A mutual-capacitance taxel array would reject
common-mode interference better and would give cleaner multi-touch
separation, but it needs a dedicated controller (touchscreen-controller
class parts, unsurveyed) and a driven-row architecture the spec does
not currently describe. Gap G4: survey mutual-capacitance controllers
before committing the capacitive array topology — or explicitly adopt
self-capacitance and note the choice.

### 3.3 Capacitive verdict

AD7147 for the pressure map (density + proven deployment + shield);
FDC1004 where the CDC must sit away from the taxel or power is tight;
FDC2214 for EMI-hostile pockets only; MPR121 for touch-presence
prototyping; AD7746/AD7747 for the bench, not the body.

---

## 4. Multiplexing

### 4.1 Analog mux comparison (figures from datasheets/listings)

| Part | Channels | R_on typ | R_on flatness | Off-leakage | Charge injection | Switching | Price (single unit) |
|---|---|---|---|---|---|---|---|
| CD74HC4067 (TI) [14][15][16] | 16:1 | 70 Ω @4.5 V; 60 Ω @6 V; **>250 Ω @3.3 V** (secondary source) | poor (R_on varies with signal voltage) | µA class (≤±1 µA max per datasheet) | — | 6 ns typ | **$0.92** (TI store, Q1 VQFN); $5.85 Adafruit breakout |
| ADG708 / ADG709 (ADI) [17] | 8:1 / dual 4:1 | 3 Ω | 0.75 Ω | 100 pA (datasheet headline) | 3 pC | 14 ns | $2.77–$7.54 (distributor range — see G8) |
| TMUX1108 / TMUX1109 (TI) [18][19] | 8:1 / dual 4:1 | 2.5 Ω (4 Ω max @25 °C, 5 V) | 0.85 Ω typ | 3 pA | 1 pC | break-before-make | **$2.10** (TI store, PWR) |

The table is the whole argument: the 4067 is 30× cheaper per chip and
30× worse on the parameter that matters. For a resistive divider the
mux *is* the measurement error (§2.1); for a capacitive CDC the mux
barely matters, because CDCs have their own internal switch matrix and
are not normally multiplexed externally — you add CDC chips instead.
(That is itself a cost argument: the CDC architecture's channel count
scales by buying chips, the ADC architecture's by buying muxes.)

### 4.2 Worked mux errors (resistive path)

§2.1 worked the `R_on` error (+35% to +120% on a hard-pressed FSR
through a 4067, +1.5% through an ADG708). The other two error terms:

**Off-leakage.** Fifteen unselected channels each leak into the common
node. Worst case for the 4067 (≤1 µA each): 15 µA into a divider node
whose impedance at light touch is `10 kΩ ‖ 100 kΩ ≈ 9.1 kΩ` →
`15 µA × 9.1 kΩ = 136 mV` of error, i.e. 4.1% of the rail, ~169 LSB
on a 12-bit ADC. Typical (0.1 µA each): 1.5 µA → 13.6 mV, ~17 LSB.
With a TMUX1108 (3 pA): 15 × 3 pA = 45 pA → 0.4 µV — negligible.
This is the error that bites exactly where the signal is smallest
(light touch, high taxel resistance, high node impedance), which is
also where the divider's own resolution is worst. For PEDOT yarn
taxels (up to ~25 kΩ per 10 cm lead, §1) the node impedance is higher
still and the leakage term grows proportionally — a second reason the
4067 is disqualified for high-resistance yarn taxels.

**Settling time.** After the mux switches, the ADC's sample-and-hold
capacitor must charge through the source impedance. Assuming
`C_total ≈ 50 pF` (mux + trace + ADC input — assumption, gap G5) and
7 time constants for 0.1% settling:

| Source impedance | τ = R·C | 7τ | Max sample rate |
|---|---|---|---|
| 5 kΩ (divider mid-scale) | 0.25 µs | 1.75 µs | ~570 kSPS |
| 9.1 kΩ (light touch) | 0.46 µs | 3.2 µs | ~310 kSPS |
| 25 kΩ (PEDOT lead) | 1.25 µs | 8.75 µs | ~114 kSPS |

Settling does not bind the MCP3008 (200 kSPS max) or the ADS1115
(860 SPS), but it does bind the RP2040's internal ADC (500 kSPS) and
any faster ADC — the mux must be given its settling time in firmware,
or the reading is the *previous* channel's voltage. Charge injection
(1–3 pC for the good muxes) adds a small fixed offset per switch,
negligible against a 50 pF load at these voltages.

### 4.3 Row/column matrix scanning and ghosting

A 16×16 patch needs 256 taxels but only 32 wires if wired as a
row–column matrix (16 rows + 16 columns) instead of 512 — that wiring
saving is the reason the matrix exists, and it is the reason the
sensing survey already flags STAG's passive row–column probing [38].
The tax is **crosstalk through parasitic parallel paths**: when you
drive row *i* and read column *j*, current also flows through the
other taxels in row *i* and column *j* (the "sneak path"), so an
unpressed taxel can read as pressed — a ghost object. The literature
quantifies it: errors "as high as 30% for a 4×4 array" in the
Hidalgo-López review [32], and unloaded regions appearing "with
non-negligible pressure, as a kind of ghost object" in Medrano-Sánchez
et al. [30]. The fixes, in order of increasing hardware cost:

1. **Zero-potential method (ZPM).** Drive one row, hold all other rows
   and all non-read columns at ground (or at the read column's
   potential via a voltage follower), and read the selected column
   through a transimpedance amplifier held at virtual ground. With
   every unselected node at the same potential as the read node, no
   current flows through the sneak paths. This is the standard method
   in the literature [31][32][33] and the one to implement first: it
   needs one op-amp per column (or one shared TIA + column mux) and
   careful grounding, no per-taxel parts.
2. **Voltage-feedback method (VFM).** Feed the read voltage back to
   the non-scanned electrodes so they sit at the same potential as the
   scanned one — the same equal-potential idea, implemented with
   followers instead of grounds [32][33].
3. **Diode per taxel.** A diode in series with each taxel blocks the
   reverse sneak paths outright [30][32]. Electrically clean, but it
   costs 256 diodes per patch, a diode forward drop in every
   measurement (temperature-dependent, ~−2 mV/°C), and a fabrication
   step per taxel — impractical in yarn form, where a diode per
   crossing cannot be braided in. Note as a fallback for rigid
   film-taxel patches only.
4. **Software recovery.** Medrano-Sánchez et al. recover the true cell
   resistances from the measured equivalent resistances by circuit
   analysis: for 16×16 arrays their fixed-point solver reaches a mean
   relative error of 0.0258 in under 0.1 s on a regular PC [30]. That
   is a calibration-time or slow-background computation, not a
   per-frame one — but it proves the ghosting is invertible, which
   de-risks the matrix topology: even an imperfect hardware scheme can
   be corrected in software if the model is right.

**Recommendation:** ZPM with a per-column TIA (or a shared TIA behind
a column mux — the TIA's virtual ground is what kills the sneak
paths, and the mux after the TIA is harmless per §2.4), plus the
software recovery as a background calibration. Do not rely on diodes
in a yarn skin.

---

## 5. ADC options and scan-rate arithmetic

### 5.1 ADC comparison

| Part | Resolution | Channels | Max sample rate | Interface | Supply / active current | Price (single unit) |
|---|---|---|---|---|---|---|
| ADS1115 (TI) [20] | 16-bit Σ-Δ, PGA | 4 single-ended / 2 differential | 860 SPS | I²C, 4 addresses (0x48–0x4B) | 2.0–5.5 V | **$2.73** (TI store, 1k pricing); $7.06 single (DigiKey via Newark); $14.95 Adafruit breakout |
| ADS1015 (TI) | 12-bit Σ-Δ, PGA | 4 | 3,300 SPS | I²C | as ADS1115 | ~$20 breakout class (not separately verified — see G8) |
| MCP3008 (Microchip) [21][22] | 10-bit SAR | 8 | **200 kSPS @5 V; 75 kSPS @2.7 V** | SPI | 2.7–5.5 V, 500 µA max active, 5 nA standby | **$1.95** (Adafruit, chip) |
| HX711 (Avia) [23][24] | 24-bit Σ-Δ, PGA 32/64/128 | 2 differential (bridge) | 10 or 80 SPS | 2-wire serial (pin-driven, no registers) | 2.6–5.5 V | **$4.95** (SparkFun breakout) |
| RP2040 internal ADC [27][28] | 12-bit SAR, **8.7 ENOB** | 4 external + temp sensor | 500 kSPS | on-chip | 3.3 V rail | **$0** (inside the $4.00 Raspberry Pi Pico) |

Notes:

- **ADS1115 is the precision I²C option and the slow one.** 860 SPS
  is a hard ceiling: it is a Σ-Δ converter with an internal
  oscillator, and 16 bits at 860 SPS is what you get. Its PGA (up to
  ×16) is genuinely useful for the divider's compressed hard-press end
  (64.7 mV full-scale at gain ×16 is 1.04 V — a better use of the
  range), and its I²C interface with 4 addresses makes multi-chip
  patches trivial. But see the frame rates below: it is a
  *calibration-grade* ADC for this job, not a frame-rate ADC.
- **MCP3008 is the frame-rate option and the coarse one.** 10 bits is
  1,024 levels across the divider's 65 mV–3.0 V span — about 2.9 mV
  per LSB at 3.3 V reference, which resolves the FSR's log-scale
  response adequately for touch (the taxel itself drifts more than
  1 LSB; see the conductive-yarn doc's 19–64% drift [36]). Its 200
  kSPS needs 5 V; at our 3.3 V rail the datasheet guarantees 75 kSPS
  (the 2.7 V figure) [21] — budget the 3.3 V number, not the headline.
- **HX711 is a bridge ADC, not a taxel ADC.** 10/80 SPS is two orders
  of magnitude too slow for a scanned array (256 taxels × 80 SPS =
  0.3 Hz frame), and its ±20 mV full-scale at gain 128 assumes a
  bridge. It belongs on the tendon-force / load-cell channels (§2.3),
  where its 50 nV rms input noise (gain 128, 10 SPS) gives ~18.6
  noise-free bits over a 20 mV span [23]. Do not put it in the skin
  BOM.
- **The RP2040's internal ADC is free and nearly good enough.** 12-bit
  SAR at 500 kSPS with DMA, inside a $4.00 Pico [28] — but 8.7
  effective bits [27] means it delivers ~9-bit accuracy, and it has
  only 4 external inputs, so it still needs the muxes. It is the
  right MCU for the patch controller (see §6, architecture A), with
  the MCP3008 alongside it only if 10-bit external conversion at
  higher channel count is wanted. Note the Pico's ADC reference is
  the 3.3 V rail unless an external reference is provided — rail
  noise becomes ADC noise, so budget a clean analog supply or accept
  it.

### 5.2 Scan rates for a 16×16 (256-taxel) patch

Frame rate = (ADC sample rate) / 256, assuming one conversion per
taxel and settling time respected (§4.2):

| Readout | ADC rate available | Frame rate (256 taxels) | Limiting factor |
|---|---|---|---|
| 1× ADS1115 | 860 SPS | **3.4 Hz** | Σ-Δ rate |
| 4× ADS1115 in parallel (64 taxels each) | 860 SPS each | **13.4 Hz** | Σ-Δ rate |
| 1× MCP3008 @5 V | 200 kSPS | **781 Hz** (theoretical) | ADC rate |
| 1× MCP3008 @3.3 V (our rail) | 75 kSPS guaranteed | **293 Hz** | ADC rate at 3.3 V |
| RP2040 internal ADC | 500 kSPS | **1,953 Hz** theoretical; ~1,220 Hz settling-limited | Mux settling (§4.2) |
| 20× AD7147 (13 taxels each) | 111 Hz per module, parallel | **111 Hz** per taxel | CDC update rate (9 ms) |
| 64× FDC2214 (4 ch each) | ~1.02 kSPS per channel | **~1,020 Hz** per taxel | CDC rate; bus load (§7) |
| 22× MPR121 (12 ch each) | register-configurable | not computed — touch controller, not a frame-rate part | — |

Human touch needs ~50–100 Hz for slip and texture (the sensing
survey's iCub figure is 50 Hz full-patch frames [38]). The ADS1115
routes fail that bar for a 256-taxel patch; the MCP3008, RP2040, and
AD7147 routes pass it. For a *sparse* patch (say 4×4 = 16 taxels) the
ADS1115 is fine at 53 Hz — it is a patch-size decision, not a part
verdict.

### 5.3 Full-body scaling (~8,000 channels)

- **Mux + ADC route:** 8,000 / 256 = 32 patches. At a 200 Hz frame,
  raw data is 32 × 256 × 200 × 10 bits ≈ **16.4 Mbit/s** — before
  protocol overhead. At 50 Hz it is 4.1 Mbit/s. Either way it exceeds
  a single CAN bus (1 Mbit/s) and needs either many buses, CAN-FD /
  Ethernet, or — as the spec already requires — event-driven
  reporting (§7).
- **CDC route:** 8,000 / 13 = 616 AD7147 chips. At 111 Hz × 13 ch ×
  16 bits each, aggregate raw data is 616 × 23 kbit/s ≈ **14.2
  Mbit/s**. Same conclusion, same remedy.
- The binding constraint at body scale is therefore **not** the
  front end — it is the backbone and the encoding. Any front end
  that cannot do per-patch event detection (send on change, with a
  local threshold) pushes raw frames onto a bus that cannot carry
  them. Both architectures need a patch MCU doing thresholding; the
  AD7147 at least has on-chip threshold/interrupt logic, which helps.

---

## 6. Costed bills of materials

All prices are single-unit listings read 2026-12-04; "1k" prices are
noted where they change the conclusion. Taxels themselves (yarn,
film, electrodes) are *not* in these BOMs — they belong to the
conductive-yarn doc; these are readout-electronics-only costs.
"Per-taxel" divides the patch total by 256.

### 6.1 Patch BOM A — resistive, mux + MCP3008 (recommended for area skin)

16×16 matrix, zero-potential read: 1× MCP3008 (2 of its 8 inputs used,
one per column-mux), 2× CD74HC4067-class column muxes — **but per
§4.2 these must be TMUX1108/ADG708-class parts, not 4067s** — plus
1× mux as row demux, 1× Raspberry Pi Pico as patch controller.

| Line | Part | Qty | Unit | Line total |
|---|---|---|---|---|
| ADC | MCP3008 [22] | 1 | $1.95 | $1.95 |
| Column muxes | TMUX1108 [18] | 2 | $2.10 | $4.20 |
| Row demux | TMUX1108 [18] | 1 | $2.10 | $2.10 |
| Patch MCU | Raspberry Pi Pico [28] | 1 | $4.00 | $4.00 |
| Reference resistors | 16 × 10 kΩ 0.1% 0603 (est.) | 16 | ~$0.01 | ~$0.16 |
| FFC connector + cable | Amphenol F305 22-pos 0.5 mm [34] + cable (est.) | 1 | $0.77 + ~$1 | ~$1.77 |
| Passives + patch PCB (est.) | — | 1 | ~$3 | ~$3.00 |
| **Patch total** | | | | **~$17.18** |
| **Per taxel (with MCU)** | | | | **~$0.067** |
| **Per taxel (readout silicon only: ADC + muxes)** | | | | **$0.032** |

Frame rate ~293 Hz at 3.3 V (§5.2). If the column muxes were
4067s the silicon would be $4.71 instead of $8.25 — a saving of
$3.54 per patch that buys +35% to +120% error on every hard press.
Do not take it.

### 6.2 Patch BOM B — resistive, 4× ADS1115 (precision, slow)

| Line | Part | Qty | Unit | Line total |
|---|---|---|---|---|
| ADCs | ADS1115 [20] | 4 | $7.06 (single) / $2.73 (1k) | $28.24 / $10.92 |
| Row demux | TMUX1108 [18] | 1 | $2.10 | $2.10 |
| Patch MCU | Raspberry Pi Pico [28] | 1 | $4.00 | $4.00 |
| **Patch total (single-unit ADCs)** | | | | **~$34.34** |
| **Per taxel** | | | | **~$0.134** ($0.063 at 1k ADC pricing) |

Frame rate 13.4 Hz (§5.2) — below the 50 Hz bar for a 256-taxel
patch. The ADS1115's 16 bits and PGA are wasted here: the taxel's
own drift (19–64% over ten cycles [36]) dwarfs the ADC's
quantisation. Use B only for small patches (≤64 taxels, where it
reaches ~53 Hz) or for calibration channels.

### 6.3 Patch BOM C — capacitive, 20× AD7147 (recommended for hotspots)

| Line | Part | Qty | Unit | Line total |
|---|---|---|---|---|
| CDCs | AD7147 [6] | 20 | $4.95 | $99.00 |
| I²C fan-out | TCA9548A breakout [26] | 1 | $6.95 | $6.95 |
| Patch MCU | Raspberry Pi Pico [28] | 1 | $4.00 | $4.00 |
| Passives + patch PCB (est.) | — | 1 | ~$3 | ~$3.00 |
| **Patch total** | | | | **~$112.95** |
| **Per taxel** | | | | **~$0.44** |

Frame rate 111 Hz per taxel, no mux error, active shielding, on-chip
calibration. The TCA9548A is needed because 20 AD7147s × 4 addresses
still need 5 I²C segments (§7).

### 6.4 Patch BOM D — capacitive touch-presence, 22× MPR121 (prototyping only)

| Line | Part | Qty | Unit | Line total |
|---|---|---|---|---|
| Touch controllers | MPR121 breakout [25] | 22 | $7.95 | $174.90 |
| I²C fan-out | TCA9548A breakout [26] | 1 | $6.95 | $6.95 |
| Patch MCU | Raspberry Pi Pico [28] | 1 | $4.00 | $4.00 |
| **Patch total** | | | | **~$185.85** |
| **Per taxel** | | | | **~$0.73** |

Breakout pricing only; the bare MPR121 chip is far cheaper but its
single-unit price was not verified (gap G8). Touch/no-touch only —
not a pressure map.

### 6.5 Architecture comparison (256-taxel patch)

| Architecture | Patch total | Per taxel | Frame rate | Accuracy notes |
|---|---|---|---|---|
| A: mux + MCP3008 | ~$17.18 | ~$0.067 | ~293 Hz @3.3 V | Divider + 3 Ω mux: ~1.5% mux error at hard press; 10-bit |
| B: 4× ADS1115 | ~$34.34 | ~$0.134 | 13.4 Hz | 16-bit + PGA; too slow at this patch size |
| C: 20× AD7147 | ~$112.95 | ~$0.44 | 111 Hz | No mux error; shielded; calibrated on-chip |
| D: 22× MPR121 | ~$185.85 | ~$0.73 | — | Touch presence only, not pressure |
| (for reference) 64× FDC2214 | ~$309 + MCU | ~$1.21 | ~1,020 Hz | Best EMI immunity; worst cost and power |
| (for reference) 64× FDC1004 | ~$235 + MCU | ~$0.92 | 25–100 S/s/ch | Low power; slow per channel |
| (for reference) 128× AD7746 | ~$634 + MCU | ~$2.48 | 10–90 Hz | Precision wasted on taxels; 52-week lead time |

### 6.6 Scaling: limb section and full body

| Scale | Taxels | Arch. A (mux+MCP3008) | Arch. C (AD7147) |
|---|---|---|---|
| One 16×16 hand patch | 256 | ~$17 | ~$113 |
| One limb section (4 patches) | 1,024 | ~$69 | ~$452 |
| Full body (~8,000, 32 patches) | ~8,000 | **~$550** (32 × $17.18) | **~$3,614** (32 patches × $112.95; 640 chips) |
| Full body, readout silicon only | ~8,000 | ~$264 (32 × $8.25) | ~$3,168 (640 × $4.95) |

The 13× silicon cost gap between A and C is the decision. It is not
close enough to argue about: area skin is architecture A, and
architecture C is bought only where its accuracy is load-bearing
(fingertips, calibration references, shear quads). A mixed body —
say 28 area patches on A and 4 hotspot patches on C — costs
~$930 in readout, which is the number to carry into the budget.

---

## 7. Bus and system: fan-out, addresses, and why event-driven is mandatory

- **I²C addresses are the fan-out limit, not the bus speed.**
  AD7147A-1: 4 addresses per bus (ADD0/ADD1 pins [5]); FDC2214: 2
  (ADDR pin); FDC1004: 2 (ADDR pin); ADS1115: 4 (0x48–0x4B [20]);
  MPR121: 4 (0x5A–0x5D [25]). A 20-chip AD7147 patch needs 5 I²C
  segments; a 64-chip FDC2214 patch needs 32. The fix is an I²C
  mux: the TCA9548A gives 8 downstream channels and itself has 8
  addresses (0x70–0x77), so one TCA9548A per patch handles 8
  segments and 8 TCAs handle 64 [26] — $6.95 per patch at breakout
  pricing. Alternatively give each patch its own MCU with multiple
  I²C peripherals (the RP2040 has 2; a larger MCU has more), which is
  one more reason the patch controller exists.
- **Bus load at full rate is 14–16 Mbit/s raw (§5.3).** No single
  I²C bus (400 kbit/s Fast-mode) or CAN bus (1 Mbit/s) carries it.
  The spec's event-driven rule [37] — send on change, with a local
  threshold and per-patch feature extraction (contact centroid, force
  sum, slip flag) — is what makes the arithmetic close. The patch MCU
  must do this; a dumb mux + ADC patch that streams raw frames will
  saturate its uplink at 50 Hz. The AD7147 helps here with on-chip
  threshold and interrupt output [5].
- **Long flex runs are a separate problem from fan-out.** I²C was
  designed for centimetres on a PCB, not for a metre of flex inside a
  moving body: bus capacitance, pull-up sizing, and crosstalk between
  SDA/SCL and neighbouring taxel lines all degrade with length. This
  doc does not cost a repeater/buffer solution — the exact capacitance
  budget for our flex is unverified (gap G6). The architectural
  answer is the one the spec already gives: keep I²C/SPI *inside*
  the patch (millimetres), and put a robust backbone (CAN-FD,
  RS-485, or Ethernet-class) *between* patches. Do not run raw I²C
  down a limb.
- **Thermistors ride free.** Temperature sensing reuses the same
  divider + ADC chain as the resistive taxels (a thermistor is a
  temperature-dependent resistor); no separate readout hardware is
  needed, only spare mux channels and a reference-resistor value
  suited to the thermistor's range.

---

## 8. Power budget of the readout chain

Excluding the patch MCU (tens of mW, board-dependent — unverified,
gap G10) and excluding the taxel excitation where noted:

| Architecture | Per patch (256 taxels) | Full body (~8,000) |
|---|---|---|
| A: mux + MCP3008 | MCP3008 500 µA max @5 V ≈ 2.5 mW; muxes ~nA quiescent; divider ~sub-mW average (one taxel live at a time) → **~3 mW** | 32 patches → **~100 mW** |
| C: 20× AD7147 | 20 × 1 mA × 3.3 V = **66 mW** full rate; 20 × 29 µA × 3.3 V = **1.9 mW** low-power mode [5] | 616 chips → **2.03 W** full rate; **59 mW** low-power |
| 64× FDC2214 | 64 × 2.1 mA × 3.3 V = **444 mW** per patch [11] | ~14 W — disqualifying for a battery body |
| 64× FDC1004 | 64 × 750 µA × 3.3 V = **158 mW** per patch [12] | ~5.1 W |
| Divider excitation (worst case) | One live divider at hard press: 3.3 V / 10.2 kΩ = 323 µA → 1.07 mW; average over scan ≪ 1 mW | Negligible next to the MCUs |

For scale: the warm-body budget in `power-thermal-budget.md` is
~235 W average for the whole reference body, so even the 2 W
full-rate CDC body is under 1% of system power — power does not
decide between A and C. It *does* decide against the FDC2214 as an
area part: 14 W of CDC power is 6% of the body budget spent on
sensing alone. The more important power fact is the duty-cycle one:
a scanned mux architecture energises one taxel at a time, so its
excitation power is ~256× lower than a per-taxel-divider design
would be — another reason the series-mux topology (§2.1) is the
right one despite its `R_on` cost.

---

## 9. Practicalities for a soft body

### 9.1 Flexible interconnect

The readout lives on small rigid patch PCBs ("digitiser pockets" in
the sensor-layer spec [37]); the taxels live in yarn and silicone.
Between them there must be a flexible, serviceable connection, and
the honest answer is that the yarn-to-PCB transition is still the
open problem the spec flags — this doc prices the *commercial* half
of it:

| Connector (DigiKey, single unit) | Positions / pitch | Price | Notes |
|---|---|---|---|
| Molex 52271-0479 [34] | 4 pos / 1.00 mm, ZIF, bottom contact | $1.05 | **30 mating cycles rated** — too few for a serviceable skin |
| Amphenol F305-1A7H1-21022 [35] | 22 pos / 0.50 mm, flip-lock, gold | $0.77 | 0.5 A per contact, 50 V |
| Hirose TF12S-15S-0.5SH [36b] | 15 pos / 0.50 mm, backlock, gold | $1.56 | LCP housing, halogen-free |
| Amphenol F31S-1A7L1-11050 [36c] | 50 pos / 0.50 mm, vertical, gold | $1.84 | For high-density patch uplinks |

A 16×16 patch needs 32 signal lines plus power/ground — one 50-pos
0.5 mm FFC connector ($1.84) carries a whole patch's matrix wiring,
or two 22-pos connectors ($1.54) with power separated. FFC/FPC cable
itself is ~$1–4 per cable depending on length and position count
(order-of-magnitude, not individually verified — gap G8). What no
catalogue connector solves is the *yarn* side: silver yarn cannot be
crimped into an FFC connector. The transition needs a small
interposer — yarn soldered or conductively bonded to a flex-PCB tail
that then plugs into the ZIF connector — and that interposer, its
strain relief, and its washability are bench work, not catalogue
work. Treat the connector as a solved $2 problem and the
yarn-to-connector transition as the open one.

### 9.2 ESD and EMI next to DEA high voltage

The sensor-layer spec's hard rule stands: sensing lives on the 3.3 V
rail, physically and electrically separated from the kV-class DEA
drive [37]. What this doc adds:

- **The CDC inputs are the exposed surface.** A capacitive taxel's
  electrode is a large-area conductor facing the outside world; it
  will see ESD events (a hand touching the body *is* an ESD event)
  and it sits centimetres from DEA drive lines. The mitigations that
  are already in the surveyed parts: the AD7147's active shield
  (ACSHIELD) guards the electrode [5]; the FDC1004's shield drivers
  do the same [12]; the FDC2214's resonant architecture is inherently
  amplitude-noise-immune [11]. Use the shield, and route the shield
  electrode as a guard ring around every taxel feed.
- **No ESD diode array is costed here** — part selection for TVS
  arrays on exposed taxel lines is open (gap G7), and no measurement
  exists of DEA-drive EMI coupling into a CDC input. That measurement
  (drive a DEA at full voltage next to a live AD7147 patch, log the
  CDC noise floor with drive on vs off) is a cheap, decisive bench
  experiment and should be run before the first body-scale CDC order.
- **Resistive taxels are inherently quieter.** A divider read through
  a 10 kΩ reference is a low-impedance node; ESD and EMI couple far
  less into it than into a femtofarad capacitive input. This is a
  secondary argument for architecture A in EMI-hostile zones, and for
  keeping capacitive taxels behind the shield.
- **Grounding is the system decision.** All patch PCBs need a single
  star-ground discipline back to the patch MCU, with the sensor
  ground kept separate from the DEA return until one defined point.
  The spec should state this explicitly (it currently states the
  separation rule but not the grounding topology — a one-line spec
  addition for a later revision).

---

## 10. Recommendations

| Decision | Recommendation |
|---|---|
| Touch-taxel front end (area skin) | Voltage divider, `R_ref = 10 kΩ`, 0.1% thin-film, into a scanned mux + ADC (§2.1, §2.5) |
| Mux, resistive path | TMUX1108 ($2.10) or ADG708-class: ≤5 Ω, pA leakage. **Never a 4067 in the current path** (§4.1–4.2) |
| ADC, area skin | MCP3008 ($1.95) at 3.3 V, ~293 Hz/patch; RP2040 internal ADC as the zero-cost alternative where 9-bit effective is enough (§5.1) |
| ADC, calibration / small patches | ADS1115 ($2.73 @1k) where 16-bit + PGA pays — small patches and reference channels only (§5.2, §6.2) |
| Capacitive taxels (pressure map) | AD7147 ($4.95), 13 ch, I²C -1 variant, shield driven (§3.1, §3.3) |
| Capacitive, remote / low-power | FDC1004 ($3.67) where the CDC sits away from the taxel or power is tight (§3.1) |
| Capacitive, EMI-hostile pockets | FDC2214 ($4.84) near DEA drive lines only — never as the area part (§3.1, §8) |
| Touch presence / prototyping | MPR121 breakout ($7.95) for presence zones and first prototypes (§3.1, §6.4) |
| Matrix readout | Zero-potential method with per-column TIA (or shared TIA behind a column mux); software ghost-recovery as background calibration (§4.3) |
| Body architecture | Mixed: architecture A for area skin (~28 patches), architecture C for hotspots (~4 patches) — ~$930 readout for ~8,000 taxels (§6.6) |
| Bridge ADC | HX711 ($4.95 breakout) reserved for tendon-force / load-cell channels, never in the skin (§2.3, §5.1) |
| Bus | I²C/SPI inside the patch only; TCA9548A ($6.95) for fan-out; robust backbone (CAN-FD / Ethernet-class) between patches; event-driven reporting throughout (§7) |
| Connectors | 0.5 mm FFC/FPC for patch uplinks ($0.77–$1.84); yarn-to-connector interposer is bench work, not catalogue work (§9.1) |

**First buys (prototype, one 16×16 patch + one hotspot module):**
1× MCP3008 ($1.95), 3× TMUX1108 ($6.30), 1× Raspberry Pi Pico
($4.00), 1× AD7147 (sample, $4.95), 1× TCA9548A breakout ($6.95),
1× MPR121 breakout ($7.95), 1× HX711 breakout ($4.95) — ~$37 of
readout silicon to build and compare all three architectures on the
same patch. Plus FSR 402s ($7.00 each [1]) as the known-good reference
taxels to calibrate against before any yarn taxel is trusted.

---

## 11. Gaps — what this research could not verify

- **G1 — AD7746 availability.** ADI lists $4.95 @1,000 [8], but a
  distributor parameter page checked 2026-12-04 shows a 52-week
  manufacturer lead time and a 1,000-piece minimum order [9], and no
  current single-unit DigiKey price was found. Do not design in the
  AD7746/AD7747 until availability is re-checked with ADI or an
  authorised distributor.
- **G2 — FDC2214 variant status.** TI's store lists the RGHR variant
  at $4.835 and the RGHT variant at $6.043 with an "OBSOLETE" flag on
  the RGHT listing [10]. Confirm the orderable variant before any BOM
  is frozen.
- **G3 — CD74HC4067 off-state leakage, exact figure.** The worked
  leakage error (§4.2) uses ≤±1 µA per channel (datasheet maximum);
  the exact `I_OZ` line of the TI datasheet table should be confirmed
  before the number is quoted elsewhere. The conclusion (4067
  disqualified for the current path) does not depend on it.
- **G4 — Mutual-capacitance array front ends unsurveyed.** No
  touchscreen-controller-class mutual-capacitance part was evaluated.
  If the capacitive topology ever moves from self- to
  mutual-capacitance, that survey is a separate work item.
- **G5 — Settling-time assumption unverified.** The §4.2 settling
  table assumes 50 pF total load capacitance (mux + trace + ADC
  input). The real number for a yarn taxel + flex + mux network is
  unmeasured; it sets the maximum scan rate for the RP2040-ADC route.
  Bench measurement: drive a mux channel with a known step, log the
  ADC reading vs delay.
- **G6 — I²C bus capacitance budget for flex runs unverified.** No
  pull-up sizing or repeater/buffer selection was done for
  patch-to-patch I²C, because the flex capacitance per metre is
  unmeasured. The doc's answer (keep I²C inside the patch) sidesteps
  it, but any design that does run I²C between patches needs this
  number first.
- **G7 — ESD protection parts and DEA-EMI coupling unmeasured.** No
  TVS diode array was selected for exposed taxel lines, and no
  measurement exists of DEA-drive EMI coupling into a live CDC input.
  Proposed bench experiment: AD7147 patch next to a driven DEA,
  noise floor logged drive-on vs drive-off (§9.2).
- **G8 — Prices not individually verified.** ADG708 single-unit price
  is a distributor range ($2.77–$7.54) [17], not a DigiKey listing;
  MPR121 bare-chip price was not found (breakout $7.95 only) [25];
  ADS1015 breakout pricing was not separately checked; FFC cable
  pricing is order-of-magnitude only; FlexiForce A201-25's $24.95 is
  from a reseller mirror of the SparkFun listing [4], not from
  sparkfun.com directly. All should be re-checked at order time.
- **G9 — PEDOT-yarn + mux interaction untested.** The leakage and
  settling analysis (§4.2) shows high-resistance yarn taxels are the
  most sensitive to mux leakage; no bench test of a PEDOT taxel
  through a TMUX1108 exists yet.
- **G10 — No measured patch power.** The §8 figures are datasheet
  sums, not measurements; the Pico's draw under a scanning load and
  the real divider duty cycle are unmeasured.
- **G11 — Per-taxel divider variant not costed.** §2.1 notes the
  alternative (mux on the sense side, one divider per taxel) but does
  not cost its power-gating; it is strictly worse on power unless the
  dividers are switched, and the switching is its own mux.
- **G12 — AD7147 variant vs listing.** The $4.95 DigiKey listing
  covers multiple AD7147 variants (SPI and I²C); confirm the
  AD7147A-1 (I²C) variant is the one at that price before ordering
  for a bus architecture.

---

## Sources

All sources were opened and read during this research (2026-12-04).
Prices are single-unit retail listings as read that day unless marked
otherwise; prices move and should be re-checked at order time. Repo
documents are cited as [36]–[38].

1. Adafruit — Force Sensitive Resistor (FSR) tutorial (Interlink 402
   stats: resistance open → 100 kΩ light → 200 Ω max; force 0–100 N;
   $7.00). https://learn.adafruit.com/force-sensitive-resistor-fsr
2. Adafruit — Square Force-Sensitive Resistor (FSR), Alpha
   MF02A-N-221-A01, product 1075: $5.95; sensitivity range 1–49 N.
   https://www.adafruit.com/product/1075
3. Tekscan — FlexiForce A201 sensor: 0.203 mm thick, 9.53 mm sensing
   area, ranges 4.4 / 111 / 445 N, drift <5% per logarithmic time
   decade. https://www.tekscan.com/products-solutions/force-sensors/a201
4. SparkFun — FlexiForce Pressure Sensor, 25 lbs (SEN-08712):
   $24.95; resistance "from infinite to ~300 k" under press (price
   read from a reseller mirror of the SparkFun listing — see G8).
   https://littlebirdelectronics.com.au/rails/active_storage/blobs/redirect/BAh7BkkiC19yYWlscwY6BkVUewdJIglkYXRhBjsAVGkDsxkBSSIIcHVyBjsAVEkiDGJsb2JfaWQGOwBG--f7ed57c2ddf7ea64f36a089fc3c17e0a928922f1/flexiforce-pressure-sensor-25lbs-sparkfun-com-2026-05-13.pdf?disposition=attachment
5. Analog Devices — AD7147A datasheet (Rev. B): fF resolution, 13
   capacitance sensor inputs, 9 ms update rate all 13 inputs, 16-bit
   250 kHz Σ-Δ CDC, automatic calibration, ACSHIELD, 1 mA full
   power / 29 µA low power, SPI (AD7147A) / I²C (AD7147A-1), ADD0/ADD1
   address pins.
   http://www.datasheet.hk/view_online.php?id=2111284&file=0557\ad7147a_8522123.pdf
6. DigiKey — ADCs/DACs, Special Purpose (CapTouch CDC category):
   AD7147 family, 13 channels, 16-bit, 250k, I²C/Serial, 2.6–3.6 V;
   $4.95 single (cut tape), $2.90 @500.
   https://www.digikey.com/en/products/filter/data-acquisition/adcs-dacs-special-purpose/768?s=N4IgTCBcDaIMYEMAOC4EsAuaBuBTEAugL5A
7. Analog Devices — AD7745/AD7746 datasheet (Rev. 0): 24-bit Σ-Δ CDC,
   resolution to 4 aF, up to 21 ENOB, ±4 pF range, up to 17 pF
   common-mode (CAPDAC), update rate 10–90 Hz, 2 channels (AD7746),
   I²C, 16-lead TSSOP.
   https://pf.unikeyic.com/datasheet/2a/61/5407/2a/b619f343540dff633492ec1014b60224.pdf
8. Analog Devices — "Boost Precision and Accuracy with Single Chip
   Capacitance- and Impedance-to-Digital Converters" (Analog
   Dialogue): AD7745/AD7747 $4.60 @1k, AD7746 $4.95 @1k.
   https://www.analog.com/en/resources/analog-dialogue/articles/boost-precision-and-accuracy-to-digital-converters.html
9. ChipRadar — AD7746ARUZ-REEL7: 24-bit, 2-channel CDC; manufacturer
   lead time 52 weeks, MOQ 1,000, SPQ 1,000; status Active; checked
   2026-12-04. https://ti-adi.com/en/part/ad7746aruz-reel7
10. Texas Instruments — FDC2214 product page / Buy TI Parts:
    FDC2214RGHR $4.835, FDC2214RGHT $6.043 (RGHT flagged OBSOLETE);
    4-channel, 28-bit, I²C. https://www.ti.com/product/FDC2214/part-details/FDC2214RGHR
11. Texas Instruments — FDC2x1x-Q1 datasheet (SNOSCZ9A, Rev. A):
    EMI-resistant architecture, max output rates 4.08 kSPS (FDC2212/14,
    one channel), max input capacitance 250 nF, excitation 10 kHz–
    10 MHz, up to 28 bits, RMS noise 0.3 fF at 100 SPS, 2.7–3.6 V,
    active 2.1 mA, sleep 35 µA, shutdown 200 nA, I²C.
    https://www.ti.com/lit/ds/symlink/fdc2214-q1.pdf?ts=1780282716756
12. Texas Instruments — FDC1004 product page: ±15 pF range, 0.5 fF
    resolution, up to 100 pF offset, 100/200/400 S/s, 400 pF shield
    load, 3.3 V, active 750 µA, standby 29 µA, I²C, 4 channels, shield
    drivers; FDC1004DGST $3.667.
    https://www.ti.com/product/FDC1004/part-details/FDC1004DGST
13. Texas Instruments — "Four new sensing circuits help solve
    industrial design challenges" (2014): FDC1004 $2.50 @1,000;
    FDC2214 $4.75 @1,000 (launch pricing).
    https://www.ti.com/en-us/about-ti/newsroom/news-releases/2014/2014-09-08-four-new-sensing-circuits-help-solve-industrial-design-challenges
14. Texas Instruments — CD74HC4067 / CD74HCT4067 datasheet (SCHS209C):
    16-channel analog mux/demux; R_on 70 Ω typ @4.5 V, 60 Ω typ
    @6 V, max 160–240 Ω; break-before-make; 6 ns typ switching.
    https://media.digikey.com/PDF/Data%20Sheets/Texas%20Instruments%20PDFs/cd74hc(t)4067.pdf
15. ElectricalFlux — "Arduino Multiplexer Migration: Upgrading 4051
    to 4067 and I2C Arrays": 4067 R_on ~120 Ω @5 V, >250 Ω @3.3 V;
    CD74HC4067 raw IC ~$1.45 (DIP, 2026).
    https://electricalflux.com/mcu-general/arduino-multiplexer-migration-4051-to-4067-i2c
16. Texas Instruments — CD74HC4067-Q1 Buy TI Parts:
    CD74HC4067QRGYRQ1 $0.923.
    https://www.ti.com/product/CD74HC4067-Q1/part-details/CD74HC4067QRGYRQ1
17. Analog Devices — ADG708/ADG709 datasheet (Rev. E): 1.8–5.5 V
    single supply, 3 Ω on-resistance, 0.75 Ω flatness, 100 pA leakage
    currents, 14 ns switching, single 8-to-1 (ADG708) / differential
    4-to-1 (ADG709), 16-lead TSSOP. (Price range $2.77–$7.54 from a
    distributor listing — see G8.)
    https://datasheet.trustcompo.com/analog-devices-inc.-maxim-integrated-adg709cru.pdf
18. Texas Instruments — TMUX1108 product page: 8:1, R_on 2.5 Ω typ,
    C_on 65 pF, on-state leakage 3 pA (max 0.004 µA), 1.8 V-compatible
    control inputs, break-before-make, fail-safe logic, 1.08–5.5 V;
    TMUX1108PWR $2.096. https://www.ti.com/product/TMUX1108
19. Texas Instruments — TMUX1108 datasheet (SCDS388B, Rev. B, Feb
    2024): R_on 2.5 Ω typ / 4 Ω max @25 °C, 5 V; ΔR_on 0.13 Ω typ;
    R_on flatness 0.85 Ω typ; leakage 3 pA; charge injection 1 pC.
    https://www.ti.com/lit/ds/symlink/tmux1108.pdf
20. Texas Instruments — ADS1115 product page / Buy TI Parts:
    16-bit, 860 SPS, 4-channel, delta-sigma ADC with PGA, oscillator,
    VREF, comparator, I²C; ADS1115IRUGR $2.734. Adafruit ADS1115
    breakout (product 1085): $14.95, "16-bit precision at 860
    samples/second over I2C". https://www.ti.com/product/ADS1115/part-details/ADS1115IRUGR
    and https://www.adafruit.com/product/1085
21. Microchip — MCP3004/MCP3008 datasheet (DS20001295E): 10-bit SAR,
    8 channels (MCP3008), SPI, 2.7–5.5 V, 200 kSPS max @5 V, 75 kSPS
    max @2.7 V, 500 µA max active, 5 nA standby, ±1 LSB DNL/INL.
    https://fpga.mit.edu/6205/_static/F25/default_files/mcp3008_datasheet.pdf
22. Adafruit — MCP3008, 8-Channel 10-Bit ADC with SPI Interface
    (product 1890): $1.95. https://www.adafruit.com/product/1890
23. Avia Semiconductor — HX711 datasheet: 24-bit Σ-Δ ADC for weigh
    scales, two differential input channels, on-chip PGA gain 32/64/
    128, ±20 mV full-scale (gain 128, 5 V AVDD), selectable 10/80 SPS,
    50 nV rms input noise (gain 128, 10 Hz), 2.6–5.5 V, SOP-16.
    https://gr.mouser.com/pdfdocs/HX711datasheet.pdf
24. SparkFun — Load Cell Amplifier, HX711 (product 13879): $4.95;
    10 SPS or 80 SPS output data rate.
    https://www.sparkfun.com/products/13879
25. Adafruit — 12-Key Capacitive Touch Sensor Breakout, MPR121
    (product 1982): $7.95; 12 channels, I²C only, 4 addresses
    (0x5A–0x5D) for 48 pads per bus, on-chip filtering and baseline
    handling, 3 V-only chip with regulator + level shifting on board.
    https://www.adafruit.com/product/1982
26. Adafruit — TCA9548A I2C Multiplexer (product 2717): $6.95; 1-to-8
    I²C mux, address 0x70–0x77 (8 per bus, 64 same-address devices).
    https://www.adafruit.com/product/2717
27. Raspberry Pi — RP2040 datasheet / Pico SDK hardware docs: 12-bit
    SAR ADC, 500 kS/s (48 MHz clock), 4 external inputs + internal
    temperature sensor, RP2040 8.7 ENOB.
    https://www.raspberrypi.com/documentation/pico-sdk/hardware.html
    and https://academy.cba.mit.edu/classes/embedded_programming/RP2040/RP2040.pdf
28. Raspberry Pi — Raspberry Pi Pico product page: Pico series
    "available from $4"; Pico W $6. Dual-core Arm Cortex-M0+,
    264 kB SRAM. https://www.raspberrypi.com/products/raspberry-pi-pico/
29. Adafruit — 16-Channel Analog Multiplexer, CD74HC4067 breakout
    (product 3446): $5.85. https://www.adafruit.com/product/3446
30. Medrano-Sánchez, C. et al. (2019). Circuit Analysis of
    Matrix-Like Resistor Networks for Eliminating Crosstalk in
    Pressure Sensitive Mats. *IEEE Sensors Journal* 19:8027–8036.
    Ghost objects from uncorrected equivalent resistance; diode
    fix vs software circuit-analysis fix; 16×16 fixed-point solver,
    mean relative error 0.0258 in <0.1 s.
    https://explore.openaire.eu/search/publication?articleId=doi_________::f1ff7f75c8f57befe1e7abd2277ab9a1
31. Zhang, Y. et al. (2017). Zero potential method measurement error
    analysis for networked resistive sensor arrays. *IET Science,
    Measurement & Technology*. S-NCSE-ZP method, KCL model, crosstalk
    suppression analysis.
    https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-smt.2016.0363
32. Hidalgo-López, J. A. et al. (2018). Improving Accuracy in the
    Readout of Resistive Sensor Arrays. *Journal of Sensors*.
    Crosstalk errors "as high as 30% for a 4×4 array"; ZPM and VFM
    procedures; mux/buffer resistance as the main cause.
    https://onlinelibrary.wiley.com/doi/10.1155/2018/9735741
33. Wu, J. et al. (2014). A Novel Crosstalk Suppression Method of the
    2-D Networked Resistive Sensor Array. *Sensors* 14(7):12816–12827.
    Improved Isolated Drive Feedback Circuit with Compensation
    (IIDFCC); voltage-feedback method; mux-resistance compensation.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC4168420/
34. DigiKey — Molex 0522710479: CONN FPC BOTTOM 4POS 1MM R/A, ZIF,
    0.5 A, 50 V, 30 mating cycles; $1.05 single, $0.64 @1,000.
    https://www.digikey.com:443/en/products/detail/molex/0522710479/1960688
35. DigiKey — Amphenol ICC F305-1A7H1-21022-E100: CONN FFC BOTTOM
    22POS 0.5MM R/A, flip-lock, gold; $0.77 single, $0.47 @1,000.
    https://www.digikey.com/en/products/detail/amphenol-icc-fci/F305-1A7H1-21022-E100/11564558
36. Xynthetix repo — `docs/conductive-yarn-tactile-sensing.md`
    (2026-11-27): yarn resistances (Ag/PA 300–1,500 Ω/m; stainless
    33–92 Ω/m; PEDOT ~10–250 kΩ/m), gauge factors, drift 19–64%,
    capacitive taxel ~2.7 pF worked example. (Repo-internal source.)
36b. DigiKey — Hirose TF12S-15S-0.5SH(800): CONN FPC BOTTOM 15POS
    0.5MM R/A, backlock, gold, LCP; $1.56 single, $0.96 @1,000.
    https://www.digikey.com/en/products/detail/TF12S-15S-0.5SH(800)/5494-TF12S-15S-0.5SH(800)TR-ND/24373566
36c. DigiKey — Amphenol ICC F31S-1A7L1-11050: CONN FFC VERT 50POS
    0.5MM SMD; $1.84 single, $1.13 @900.
    https://www.digikey.com/en/products/detail/amphenol-cs-fci/F31S-1A7L1-11050/11564647
37. Xynthetix repo — `docs/sensor-layer-spec.md` (2026-10-09): digitise
    near the skin, AD7147 CDC, 3.3 V rail, event-driven reporting,
    ~8,000 channels, connector strategy open. (Repo-internal source.)
38. Xynthetix repo — `docs/sensing-proprioception-survey.md`
    (2026-11-23): iCub AD7147 skin at 50 Hz, STAG passive matrix at
    ~7.3 Hz, FSR drift, ReSkin, DEA/HASEL self-sensing.
    (Repo-internal source.)
39. Texas Instruments — "Analog Multiplexers: Precision, Low-Leakage"
    application note SCDA042: recommended precision mux families
    (TMUX1108/09: 8:1, 5 V/±2.5 V, 3 pA leakage, 2.5 Ω R_on).
    https://www.ti.com/document-viewer/lit/html/SCDA042/GUID-95A4D723-FF84-47A0-A469-55C45BE77E9C
