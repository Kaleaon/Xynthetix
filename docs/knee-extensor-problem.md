# The knee-extensor problem: what can actually drive a 100 kg knee?

**Date:** 2026-11-30 (Monday — artificial muscles)
**Status:** research note, sourced. Builds on the load case sketched in
[artificial-muscle-landscape.md](artificial-muscle-landscape.md) (§ "The hard
problem first") and the force ceilings in
[dea-deep-dive.md](dea-deep-dive.md); it does not repeat them. Where this note
disagrees with either — the DEA record force and the patellar-tendon moment
arm — the new figure is stated and the older doc is flagged for correction.

**Question:** at 100 kg body scale, which actuator classes can deliver the
torque one knee needs, in a package that fits a thigh, repeatedly, for years?
Not "which class beats muscle on one axis in a lab demo", and not "which class
could in principle scale" — which class meets the number with published or
datasheet figures, and what does it cost in units, mass, and supporting
hardware?

## 1. The demand, nailed down

The landscape doc's load case rested on maximal voluntary torque
(2.9–3.5 Nm/kg, i.e. 290–350 Nm at 100 kg) and a modelled stair-ascent
quadriceps force of 3.87× body weight. Those are the ceiling. The functional
band — what a body must do every day, not what a strong adult can do once —
is lower, and it is now sourced directly:

- **Stair ascent, measured.** Costigan, Deluzio & Wyss 2002 (n=35 healthy
  adults): peak knee flexion moment **1.16 ± 0.24 Nm/kg** during stair
  climbing
  ([PubMed 12127184](https://pubmed.ncbi.nlm.nih.gov/12127184/)).
  At 100 kg that is **116 Nm** mean peak, ~92–140 Nm within one standard
  deviation. A 2026 total-knee-arthroplasty cutoff review puts the normal
  stair-ascent range at **0.5–1.5 Nm/kg** and stair descent bimodal at
  **1.1 / 1.4 Nm/kg**
  ([J. Orthopaedics 75, 2026](https://jortho.org/content/220/2026/75/1/pdf/S0972978X26000851.pdf))
  — up to **150 Nm** ascent, **140 Nm** descent at 100 kg.
- **Sit-to-stand, measured.** Yoshioka et al. 2007: peak knee joint moment
  **0.51–1.97 Nm/kg** across optimal-movement solutions, and the sum of peak
  hip + peak knee moment is always ≈ **1.53 Nm/kg**
  ([PubMed 17608922](https://pubmed.ncbi.nlm.nih.gov/17608922/)).
  The worst case (low chair) reaches 97% of maximal isometric strength:
  up to **~197 Nm** at one knee at 100 kg.
- **Squat, measured with body mass stated.** An October 2026 open-source
  knee-exoskeleton paper (7 able-bodied participants, 76.5 ± 8.7 kg)
  measured peak biological knee extension moment **81.9 ± 10.1 Nm**
  during squatting — ≈ **1.07 Nm/kg**, i.e. **~107 Nm** at 100 kg. Its own
  device was capped at 18 Nm by the stock motor driver, and it cites a
  prior portable knee exoskeleton reaching **55 Nm** in stair ascent
  ([arXiv 2610.41981](https://arxiv.org/abs/2610.41981)).

So the functional band is roughly **110–200 Nm** per knee, with the
maximal-voluntary ceiling at **290–350 Nm**. A body that can only do the
bottom of that band can walk and climb stairs; a body that cannot reach
~200 Nm cannot rise from a low chair without help.

### The moment arm is no longer an estimate

The landscape doc converted torque to tendon force with "roughly 4–5 cm
*(estimate)*". An in-vivo biplane X-ray study (10 healthy young adults,
6 daily activities) measured the patellar-tendon moment arm at **~46 mm,
nearly constant from 0° to 70° flexion**, varying up to 13% between people
([JoVE](https://visualize.jove.com/34062347-moment-arm-of-the-knee-extensor-mechanism-measured-in-vivo-across-a-range-of-daily-activities)).
An MRI study found 42.6 mm at 0° falling to 36.2 mm at 60°
([Arch. Bone Jt. Surg. 2020, 8(5):641–645](https://www.academia.edu/127661023/Changes_of_the_Patellar_Tendon_Moment_rm_Length_in_Different_Knee_Angles_A_Biomechanical_in_Vivo_Study)),
and a review of measurement methods puts peak values at 4–6 cm near 45°
flexion
([Tsaopoulos et al. 2006, Clin. Biomech. 21:657–667](https://smithengineering.queensu.ca/mme/faculty/deluzio/jam/files/6.26.2009_Stacey.pdf)).
**46 mm** is used for every conversion below, with the 40 mm column shown
where it changes the answer.

### Reference design point

| Joint torque | Tendon force @ 46 mm | Tendon force @ 40 mm | What it is |
|---|---|---|---|
| 116 Nm | 2,522 N | 2,900 N | Costigan mean, stair ascent |
| 150 Nm | 3,261 N | 3,750 N | Functional stair maximum |
| **200 Nm** | **4,348 N** | 5,000 N | **Reference peak — the design point** |
| 300 Nm | 6,522 N | 7,500 N | Near-maximal |
| 350 Nm | 7,609 N | 8,750 N | Maximal-voluntary top |

Two more derived numbers govern every class below *[computed]*:

- **Tendon excursion:** 0–120° of flexion at a 46 mm arm is
  0.046 m × 2.094 rad ≈ **96 mm** of tendon travel. A direct tendon-drive
  actuator must deliver ~10 cm of stroke, or a lever must trade force
  for stroke (and multiply the force demand by the lever ratio).
- **Work per extension:** 200 Nm over ~1 rad of the power phase is
  ≈ **200 J** per knee extension, order of magnitude. Used only for the
  TCP/SMA specific-work checks.

## 2. The stroke filter: what fits a thigh

A human thigh is ~400–450 mm long. Required rest length for a direct
tendon drive is 96 mm divided by the class's usable strain *[computed]*:

| Class | Usable strain | Rest length for 96 mm | Fits a thigh directly? |
|---|---|---|---|
| McKibben PAM | 25% | 384 mm | yes |
| TCP / coiled nylon | 21% | 457 mm | borderline |
| DEA (best commercial stack) | 11% | 873 mm | no — lever or fold |
| HASEL (Peano) | 10% | 960 mm | no — lever or fold |
| SMA (Flexinol) | 4% | 2,400 mm | no — lever or fold |
| Hydraulic cylinder / geared motor | stroke or rotation | any | yes |

Only the pneumatic muscle, the coiled-polymer muscle, the hydraulic
cylinder, and the geared motor fit a thigh-length direct drive. DEA,
HASEL, and SMA cannot drive a knee tendon directly at all: they need a
lever, which multiplies the force they must produce, or a folded/bundled
geometry, which multiplies the packaging problem. The counts in §3 are
already the *favourable* case — direct drive at 46 mm. Levering makes
every failing class fail worse.

## 3. Per-class verdicts, worked

### Electric motor + gearbox — passes, and it is the only class with shipped precedent

- CubeMars AK10-9 V3.0: **18 Nm rated / 53 Nm peak**, 940 g, 9:1, 48 V,
  235 rpm rated
  ([OpenElab](https://openelab.io/products/cubemars-ak10-9-v3-0-actuator)).
  AK80-9 V3.0: **9 / 22 Nm**, 490 g, 9:1
  ([CubeMars](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html)).
  Unitree GO-M8010-6: **23.7 Nm** max, ~530 g, 6.33:1, 24 V
  ([Unitree](http://www.unitree.com/go1/motor/)).
- **4× AK10-9 at peak = 212 Nm for 3.76 kg** *[computed]*; 12× at rated
  continuous = 11.3 kg. Stair peaks are transient, so 4 units is the
  honest peak figure — with thermal duty on rated torque as the caveat.
  A 120 Nm-class unit (CubeMars AK80-64, 850 g, per the aggregator
  [Physical AI Lab torque-density guide](https://physicalailab.io/en/robot-actuator-torque-density-guide/)
  — **secondary source, not verified against a CubeMars page; do not
  design on it yet**) would do it in 2 units / 1.7 kg.
- The precedent is not hypothetical. A June 2025 variable-reduction-ratio
  knee paper tabulates shipped electrically-driven humanoids: Unitree H1
  **360 Nm** per knee at 47 kg body mass, JAXON 3-P **700 Nm** at 35 kg,
  BHR8-J1 **318 Nm** at 45 kg, Unitree G1 120 Nm at 35 kg
  ([arXiv 2506.12314](https://arxiv.org/abs/2506.12314)).
  Their jump platform reached 250 Nm joint peak from a 9.37 Nm motor —
  a ~27:1 effective reduction. The open question for Xynthetix is scaling
  that precedent from 35–47 kg bodies to 100 kg, not whether the torque
  exists. Cost: mass at the joint, gear noise and backlash, and thermal
  limits on sustained torque. **This is the baseline every other class
  must beat.**

### Hydraulic cylinder — passes on force; the power pack is the whole problem

- Parker HMI series (ISO 6020-2): bores 25–200 mm, nominal pressures to
  **210 bar**
  ([Parker](https://www.parker.com/us/en/divisions/hydraulic-actuator-division/solutions/cylinder-and-actuator-product-offering.html)).
- Force from F = P·A *[computed]*: a **25 mm bore** (491 mm²) gives
  **10,308 N at 210 bar → 474 Nm** at the 46 mm arm — 2.4× the reference.
  At 100 bar the same cylinder still gives 226 Nm. A 32 mm bore at
  210 bar gives 777 Nm. The joint side is trivially solved, and
  Boston Dynamics' hydraulic Atlas plus JAXON's 700 Nm knee prove it
  in a walking machine.
- What was *not* sourceable: the body mass of a 25 mm-bore / ~100 mm
  stroke cylinder, and — the real cost — the mass and power of a
  wearable hydraulic power pack (pump, valves, reservoir, hoses), plus
  its noise and leak risk inside a soft body. **Verdict: passes the
  joint, unproven as a wearable system.** Until a power-pack figure
  exists, hydraulics is a joint design, not a body design.

### McKibben pneumatic muscle — the only soft class that passes, with a compressor attached

- Festo DMSP datasheets (fetched 2026-11-30; DMSP-40 verified from the
  Festo datasheet itself, part 8114530):
  **DMSP-40: 6,000 N theoretical force at 6 bar, 25% max contraction,
  80 mm diameter at full contraction, 340 g/m, 250 kg max freely
  suspended load**
  ([DMSP-40 datasheet](https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/541405.pdf)).
  DMSP-20: 1,500 N at 6 bar
  ([datasheet](https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Datasheet/EN_GB/8114534.pdf)).
  DMSP-10: 630 N theoretical
  ([Dimonte et al. 2026, Bioinspir. Biomim. 21:046004](https://re.public.polimi.it/bitstream/11311/1318847/1/Dimonte_2026_Bioinspir._Biomim._21_046004.pdf)).
- **One DMSP-40 = 6,000 N → 276 Nm** *[computed]*, muscle mass ~136 g
  per 400 mm plus end fittings (fitting mass unsourced). Or **three
  DMSP-20s (207 Nm)** or **seven DMSP-10s (203 Nm)**.
- Two honest caveats. First, theoretical force is at zero contraction
  and falls steeply with stroke — a measured DMSP-10 delivered 235 N
  against 630 N theoretical at 6 bar
  ([IJME fluid-muscle test](https://ijme.us/issues/spring%202002/articles/fluid%20muscle.dco.htm)),
  so a design must budget the mid-stroke force, not the headline.
  Second, the muscle needs a 6 bar compressor and valves, whose
  mass/power is unsourced — the compressor, not the muscle, decides
  whether this works in a body.
- What no other soft class has: industrial cycle-life data.
  **1M cycles at 6,000 N, 10M cycles at 4,000 N** for the DMSP-40
  ([MDPI BPA characterisation](https://www.mdpi.com/2076-0825/15/5/230),
  citing the Festo datasheet). **Verdict: passes on force, with the
  only proven lifetime in the soft field.**

### HASEL / Peano-HASEL — fails, two orders of magnitude short

- Kellaris et al. 2018 (Science Robotics 3(14):eaar3276): Peano-HASEL,
  up to 10% controllable contraction, 900%/s strain rate, 50 Hz,
  lifts >200× own weight
  ([PubMed 33141696](https://pubmed.ncbi.nlm.nih.gov/33141696/)).
  Donut HASEL demonstrated stress 0.3 MPa (Acome et al. 2018, Science).
- The best absolute force found in the current literature: a March 2026
  sensorless Peano-HASEL musculoskeletal hand whose triple-stacked
  Peano-HASEL makes **25.3 N at initial position, falling to 2.0 N at
  6 mm contraction**; the hand's own setup gives 26.1 N initially,
  0.8 N at 8.5 mm excursion
  ([arXiv 2603.24357](https://arxiv.org/abs/2603.24357)).
- **172 triple-stacks for 4,348 N** *[computed]* — and the count at
  mid-stroke is far worse, because the force collapses with stroke.
  By stress: 0.3 MPa needs **145 cm² of electrode area** for the
  reference force — a 12×12 cm sheet before frames, fluid, and kV
  electronics. At 10% strain the rest length is 960 mm, which does not
  fit a thigh without levering, which multiplies the force demand.
  **Verdict: brilliant for hands and faces; not a knee prime mover
  without a fundamental force-density step-change.** No published
  HASEL device is within two orders of magnitude of the knee force in
  a single unit.
- **Addendum (2026-12-14).** The attribution above is wrong in one
  detail, corrected in [hasel-deep-dive.md](hasel-deep-dive.md) §1.2:
  25.3 N → 2.0 N over 6 mm is the hand's **two-stack** (22 g); the
  three-stack (34 g) is 26.1 N → 0.8 N over 8.5 mm, both at 5.5 kV
  ([arXiv 2603.24357](https://arxiv.org/abs/2603.24357), full text
  re-read). The verdict is unchanged; the deep dive recomputes the
  knee count from the current commercial catalogue (280 units /
  40 kg at blocking-force optimism) instead of lab stacks.

### DEA — fails, ~50× short in a single device even after the 2024–2025 updates

- **Correction to the deep dive.** The deep dive's largest single-device
  figure was Hau et al.'s 66 N. A stacked-membrane DEA concept
  (Sens. Actuators A, 2019) generated **87 N compression force**
  against a 30.7 N/mm spring over 2.8 mm, and lifted 10 kg up to 3 mm
  — a ~200× boost over a single membrane
  ([ScienceDirect abstract](https://www.sciencedirect.com/science/article/abs/pii/S2352431618301019)).
  Year/volume not verified in this pass — cite by URL/title only.
  **87 N is now the largest single-device DEA compression force in
  this repo; Hau's 66 N stands as the largest *tensile* figure.**
  The deep dive should be corrected to match (see §6).
- Best commercial stack: Actuators 2024, 13(10):381 — up to **25 N,
  115 kPa stress, ~11% strain**
  ([OUCI record](https://ouci.dntb.gov.ua/en/works/4EBWJkAl/));
  a 2025 evaluation measured **32.82 N** isometric peak at 1,200 V
  ([PubMed 40644058](https://pubmed.ncbi.nlm.nih.gov/40644058/)).
- **50 units at the 87 N record; 66 at Hau's 66 N; 133 commercial
  stacks** *[computed]* for one knee. At 11% strain a direct drive
  needs an 873 mm stack or a force-multiplying lever. Force scales
  with area, so a single large-area device is possible in principle —
  but no published device above 87 N exists, and 4,348 N needs ~50×
  the best demonstrated force. **Verdict: DEAs stay a distributed
  low-force technology — skins, valves, fine manipulation — not
  large-joint prime movers.**

### TCP / coiled nylon — the interesting near-miss: passes on paper, fails on thermodynamics

- Haines et al. 2014 (Science 343:868): coiled muscles contract up to
  49%, lift >100× their own weight, 5.3 kW/kg mechanical power, max
  specific work **2.48 kJ/kg** (64× natural muscle), contraction
  against **19 MPa** (nylon) vs ~1.6 MPa for NiTi coils
  ([paper PDF](http://fennetic.net/irc/ray_baughman_coiled_monofilament_fishing_line_actuator_muscle.pdf)).
- Worked *[computed]*: at 22 MPa, **198 mm² of fibre cross-section**
  (≈16 mm diameter solid bundle) gives the reference force; specific
  work 2.48 kJ/kg means **81 g of fibre** for 200 J per step; at 21%
  strain the bundle is **457 mm long** — it fits a thigh, and the mass
  is trivial.
- The killers are thermodynamic, not mechanical: ~1% efficiency and a
  cooling-limited **~1–2 Hz** bandwidth in air. Heating a knee's worth
  of nylon through tens of °C every step, every step, with Joule or
  fluid heating, is the unsolved systems problem. The newest TCP paper
  found (November 2026) is an antagonistic TCP *finger*
  ([arXiv 2611.37099](https://arxiv.org/abs/2611.37099)) — finger-scale
  only.

  *Addendum 2026-12-07:* the "newest TCP paper" line above is now
  superseded — see [tcp-deep-dive.md](tcp-deep-dive.md) §9 item 6.
  The newest TCP papers are Xu et al. SLiP (Feb 2026, 95.1%
  contraction), Zhang et al. self-sensing TCP hand (Sep 2026), and
  Aloko et al. gel-yarn composite (Nov 2026, 39% strain at 50 °C).
  None of them changes the verdict below: the thermodynamic veto is
  now quantified in the deep dive (18.5 kJ of heat per 200 J
  extension; ~12.5 s forced-air cooling per full stroke). **Verdict: worth a small-scale thermal experiment, not a knee
  design.** If the heating/cooling loop ever closes, TCP is the
  cheapest route to a soft knee; until then it is a paper muscle.

### SMA — fails: enormous force density, unusable duty cycle

- Dynalloy Flexinol datasheet: 500 µm wire pulls **35 N**, 4 A for a
  1 s contraction, cooling **16.8 s** in still air; 375 µm wire: 22.1 N,
  10.5 s cooling, **4 cycles/min** for the low-temperature alloy
  ([Flexinol tech data](https://musclewires-com.3dcartstores.com/Actuator-Wire-Tech-Data-Sheet_c_111.html)).
- **125 wires of 500 µm for 4,348 N; ~380 g of wire** *[computed, wire
  mass assumes standard NiTi density 6.45 g/cm³ — not sourced in this
  pass]*. But each wire needs 2.4 m of length for 96 mm at 4% strain,
  the bundle draws **500 A total** and **~20.6 kW peak Joule heat**
  *[computed]*, and the cool-down is 14–17 s per wire — an effective
  cycle rate **below 0.1 Hz**. A knee that extends once every ~15 s.
  **Verdict: a latch, not a muscle.** Useful for slow, one-shot or
  holding functions; disqualified as a cyclic prime mover.

## 4. Summary — one knee, 200 Nm reference

| Class | Units for 200 Nm | Actuator mass | Verdict |
|---|---|---|---|
| Electric (AK10-9 peak) | 4 | 3.76 kg | **passes** — the baseline; thermal duty is the caveat |
| Electric (AK80-64 peak) | 2 | 1.7 kg | passes — **secondary source, unverified** |
| Hydraulic cylinder 25 mm @ 210 bar | 1 | ? (gap) | passes on force; power-pack mass unknown |
| McKibben DMSP-40 | 1 | ~0.14 kg + fittings | **passes on force**; needs compressor |
| McKibben DMSP-20 | 3 | ? (gap) | passes on force; needs compressor |
| HASEL (Peano triple-stack) | 172 | — | **fails** |
| DEA (87 N record) | 50 | — | **fails** |
| DEA (commercial SDEA) | 133 | — | **fails** |
| TCP (22 MPa) | 1 bundle, 198 mm² | 81 g fibre (theory) | passes on paper; fails on cooling/power |
| SMA (500 µm Flexinol) | 125 wires | ~0.38 kg wire | **fails** on bandwidth/power |

Two classes pass on force. One of them (electric) has shipped humanoid
knees at 120–700 Nm. The other (McKibben) has industrial cycle life at
6,000 N. Everything else is either a paper pass with a thermodynamic
veto (TCP), a joint without a system (hydraulic), or two orders of
magnitude short (HASEL, DEA, SMA).

## 5. What this changes for Xynthetix

1. **Electric is the Phase 1 knee, full stop.** The programme is
   DEA-forward for muscles in general, but the knee is not a DEA
   problem today and no honest reading of the numbers says otherwise.
   Budget 4× AK10-9-class units per knee (or 2× 120 Nm-class, once the
   AK80-64 figure is verified against CubeMars), and treat the thermal
   duty on rated torque — not the peak number — as the design limit.
2. **McKibben is the soft bet worth a real experiment.** One DMSP-40
   meets the knee on force with a proven 1M-cycle life. The experiment
   that matters is not the muscle — it is the 6 bar supply: compressor
   mass, power, noise, and the mid-stroke force curve. That is the
   cheapest decisive test in this whole note.
3. **DEA and HASEL keep their roles, and the knee is not one of them.**
   DEA: skins, valves, fine manipulation, distributed low-force work.
   HASEL: hands, faces, compliant interaction. Designing either into a
   knee now would be designing around a 50–170× force gap.
4. **TCP gets one small experiment, not a design slot.** A
   heating/cooling loop test at finger scale (the 2026 finger paper is
   the right starting point) answers whether the thermodynamics can
   ever close. If it cannot, TCP leaves the knee conversation.
5. **SMA is a latch.** Reserve it for slow holding and one-shot
   functions; never budget it as a cyclic prime mover.
6. **The hydraulic question is a sourcing question.** Find a
   wearable-scale power-pack mass/power figure (or a small
   electro-hydrostatic actuator datasheet) before hydraulics earns a
   design slot. Until then it stays a joint, not a system.
7. **Corrections owed:** the deep dive's "66 N is the largest
   single-device DEA force" is now wrong for compression — the record
   is 87 N (tensile record stays 66 N). The landscape doc's "roughly
   4–5 cm *(estimate)*" moment arm is now a measured 46 mm. Both
   should be patched on the next verification pass.

## 6. Gaps — could not be sourced in this pass

1. Hydraulic cylinder body mass (25 mm bore / ~100 mm stroke) and
   wearable hydraulic power-pack mass/power.
2. DMSP-20/40 end-fitting mass and DMSP-20 mass per metre (only
   DMSP-40's 340 g/m was in the datasheet); compressor mass/power for
   a 6 bar wearable supply.
3. Peano-HASEL absolute blocking force for a stated pouch size
   (Kellaris 2018 reports 200× own weight, not newtons).
4. Knee joint power (W or W/kg) during stair ascent / sit-to-stand
   at 100 kg — moments were sourced, power was not.
5. AK80-64 (120 Nm / 850 g) is aggregator-only — verify on CubeMars
   before designing on it.
6. DEA 87 N paper year/volume unverified (ScienceDirect abstract
   only); SMA wire mass assumes NiTi density 6.45 g/cm³, unsourced.

## Sources

All URLs below were fetched on 2026-11-30 (papers, datasheets, or
vendor pages). Figures marked *[computed]* are arithmetic from cited
figures, not measurements.

1. Costigan, Deluzio & Wyss 2002, stair knee kinetics — https://pubmed.ncbi.nlm.nih.gov/12127184/
2. 2026 TKA cutoff review, stair ascent/descent moments — https://jortho.org/content/220/2026/75/1/pdf/S0972978X26000851.pdf
3. Yoshioka et al. 2007, sit-to-stand joint moments — https://pubmed.ncbi.nlm.nih.gov/17608922/
4. arXiv 2610.41981 (Oct 2026), open-source knee exoskeleton — https://arxiv.org/abs/2610.41981
5. Patellar-tendon moment arm, in-vivo biplane X-ray — https://visualize.jove.com/34062347-moment-arm-of-the-knee-extensor-mechanism-measured-in-vivo-across-a-range-of-daily-activities
6. Patellar-tendon moment arm, MRI — https://www.academia.edu/127661023/Changes_of_the_Patellar_Tendon_Moment_rm_Length_in_Different_Knee_Angles_A_Biomechanical_in_Vivo_Study
7. Tsaopoulos et al. 2006, moment-arm methods review — https://smithengineering.queensu.ca/mme/faculty/deluzio/jam/files/6.26.2009_Stacey.pdf
8. CubeMars AK10-9 V3.0 — https://openelab.io/products/cubemars-ak10-9-v3-0-actuator
9. CubeMars AK80-9 V3.0 — https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html
10. Unitree GO-M8010-6 — http://www.unitree.com/go1/motor/
11. Physical AI Lab actuator torque-density guide (AK80-64, secondary) — https://physicalailab.io/en/robot-actuator-torque-density-guide/
12. arXiv 2506.12314, variable-ratio humanoid knee — https://arxiv.org/abs/2506.12314
13. Parker hydraulic cylinder offering — https://www.parker.com/us/en/divisions/hydraulic-actuator-division/solutions/cylinder-and-actuator-product-offering.html
14. Festo DMSP-40 datasheet — https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/541405.pdf
15. Festo DMSP-20 datasheet — https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Datasheet/EN_GB/8114534.pdf
16. Dimonte et al. 2026, DMSP-10 force — https://re.public.polimi.it/bitstream/11311/1318847/1/Dimonte_2026_Bioinspir._Biomim._21_046004.pdf
17. MDPI BPA force characterisation, DMSP cycle life — https://www.mdpi.com/2076-0825/15/5/230
18. IJME fluid-muscle vs cylinder test — https://ijme.us/issues/spring%202002/articles/fluid%20muscle.dco.htm
19. Kellaris et al. 2018, Peano-HASEL — https://pubmed.ncbi.nlm.nih.gov/33141696/
20. arXiv 2603.24357, Peano-HASEL hand — https://arxiv.org/abs/2603.24357
21. Stacked-membrane DEA, 87 N compression — https://www.sciencedirect.com/science/article/abs/pii/S2352431618301019
22. Actuators 2024, 13(10):381, commercial SDEA — https://ouci.dntb.gov.ua/en/works/4EBWJkAl/
23. 2025 SDEA evaluation, 32.82 N — https://pubmed.ncbi.nlm.nih.gov/40644058/
24. Haines et al. 2014, coiled nylon muscles — http://fennetic.net/irc/ray_baughman_coiled_monofilament_fishing_line_actuator_muscle.pdf
25. arXiv 2611.37099, TCP finger — https://arxiv.org/abs/2611.37099
26. Dynalloy Flexinol tech data — https://musclewires-com.3dcartstores.com/Actuator-Wire-Tech-Data-Sheet_c_111.html
27. Maximal voluntary knee torque (already in repo, via landscape doc) — https://www.researchsquare.com/article/rs-7653142/v1.pdf
28. Modelled stair-ascent quadriceps force (already in repo) — https://pubmed.ncbi.nlm.nih.gov/36054682/
