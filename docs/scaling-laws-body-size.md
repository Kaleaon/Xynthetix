# Scaling laws: how mass, torque, and power scale from ~1.4 m to ~2.7 m bodies, and where designs break

**Date:** 2026-12-08 (Tuesday, 3D body plan rotation)
**Backlog item:** `docs/research-queue.md` → 3D body plan → "Scaling laws"
**Status:** research doc. All numbers are sourced below or derived with
their arithmetic shown; anything not verified is in §9, not in the body.

**Relation to the rest of the repo.** `docs/body-plan-research-map.md` §3
already states the short version of this story (isometric L³ mass vs the
empirical L² law, τ ∝ mL, ×7.2–×13.9 torque from 1.4 → 2.7 m). This doc is
the deep dive that §3 deferred: it re-derives every number with the
arithmetic shown, checks the anchor paper against 12 real 2026 humanoids,
works each actuator class and each subsystem at four sizes, and names the
concrete breakpoints — the sizes at which the current approach stops
closing the budget and the architecture has to change. It reuses anchored
numbers from `docs/knee-extensor-problem.md` (200 Nm / 4,348 N knee demand
at a 46 mm moment arm), `docs/skeleton-materials-comparison.md` (worked
femur, EI ≈ 1,194 N·m²), `docs/power-thermal-budget.md` (Du Bois areas,
222 W bare-skin loss, ~104 W passive rejection, 180 Wh/kg pack planning
figure) and `docs/tcp-deep-dive.md` (198 mm² / 81 g, 18.5 kJ per extension)
rather than re-sourcing them.

**Conventions.** L = a characteristic length (body height unless stated as
leg length); m = body mass; τ = joint torque. The programme range is
1.4 → 2.7 m, a length ratio r = 2.7/1.4 = 1.929. Powers of r used
throughout: r² = 3.72, r³ = 7.17, r⁴ = 13.83, r^0.5 = 1.39, r^−0.5 = 0.72.
Four reference sizes recur: **1.4 m / 40 kg** (small body), **1.8 m /
100 kg** (the knee doc's demand anchor), **2.7 m / 150 kg** (empirical
mass law, m ∝ L²) and **2.7 m / 287 kg** (isometric mass law, m ∝ L³).
"Breakpoint" means the size at which the *current* approach stops closing
the budget — not the size at which physics forbids the body.

---

## 1. The two mass laws

### 1.1 The isometric baseline — and why real robots don't follow it

If a body is scaled geometrically (every length × L, same density, same
proportions), mass scales as L³ and muscle/bone cross-sections — hence
force capacity — as L². Relative strength falls as 1/L. Galileo stated
the consequence in 1638: doubling linear dimension multiplies weight ×8
while limb-bone cross-section grows only ×4, so bone stress doubles — a
60-foot man "would break his thighs at every step" in Haldane's 1926
retelling ("On Being the Right Size": "For every type of animal there is
a most convenient size, and a large change in size inevitably carries
with it a change of form").
https://www.courseshub.world/savanna-megafauna/module0-scaling-laws —
https://emend.press/haldane.html

Real bipedal robots do not follow the isometric law. That is the headline
result of the anchor paper of this doc.

### 1.2 The anchor paper: Oke et al., "Allometric Scaling Laws for Bipedal Robots"

Oke, Carter, Gu, Man, Pride, Bergbreiter & Johnson, arXiv:2603.22560v5,
first published 2026-03-23, v5 updated 2026-09-21. Read in full (HTML) for
this doc; the abstract alone confirms the headline relations.
https://arxiv.org/abs/2603.22560 — https://arxiv.org/html/2603.22560v5

**The survey (n = 50 robots).** 10 lower bipeds, 20 full bipeds,
14 quadrupeds, 6 hexapods; leg length L is hip height in nominal standing
posture. Mass vs leg length for bipeds: **m ∝ L^1.95 (R² = 0.96, lower
bipeds) and m ∝ L^1.91 (R² = 0.59, full bipeds)** — below the isometric
L³. Against body length the exponents are m ∝ L_B^1.96 (lower) and
L_B^2.27 (full). Quadrupeds scale more steeply (m ∝ L^2.72 vs leg length);
hexapods m ∝ L^2.23; global across all 50: m ∝ L^2.12 (R² = 0.87).
Body length vs leg length is L_B ∝ L^1.00 (R² = 0.99) for lower bipeds but
L_B ∝ L^0.86 for full bipeds — as robots get bigger their legs become
relatively larger compared with their bodies, the same trend as in
biology. The authors' own caution: the regressions "only describe the
robots represented in the dataset"; speed, efficiency and mass
distribution were not reported consistently enough for statistically
significant trends. The survey does **not** establish a universal robotic
law.
https://arxiv.org/html/2603.22560v5

**The controlled study.** Two quasi-passive hip-actuated bipeds with the
same morphology but 6× different leg length — Mugatu (leg 0.153 m, mass
900 g) and Zippy (leg 0.0247 m, mass 25 g) — reconstructed in Drake and
scaled over leg lengths 0.02–1.2 m under both mass models (m ∝ L² and
m ∝ L³), minimum walking torque manually tuned at each scale, stride
frequency scaled to preserve pendular dynamics. Results:

- **Velocity: v ∝ L^0.47–0.51** across both robots and both mass models —
  dynamic similarity, v ∝ L^1/2, holds regardless of mass model, because
  mass cancels in the pendulum frequency ω = √(g/L). Leg-length-normalised
  velocity falls as L^−0.49 to L^−0.53: larger versions are faster in
  absolute terms but slower in body lengths per second.
- **Torque: minimum walking torque τ ∝ mL in every case.** Fitted
  exponents: with m ∝ L², **L^2.92 (Zippy, R² = 1.00) and L^3.49 (Mugatu,
  R² = 0.97)**; with m ∝ L³, **L^3.90 (Zippy) and L^4.07 (Mugatu)**. No
  case supports the isometric rotational estimate τ ∝ mL² ∝ L⁵. The
  paper's design guidance: budget torque near L⁴ if you scale density
  uniformly, near L³ if you follow the observed biped mass trend.
- **Mechanism:** gravitational torque τ = mgL, and swing-inertia torque
  τ_i ∼ Iα with I ∝ mL² and α ∼ ω² ∝ L⁻¹, so τ_i ∝ mL — the same
  dependence from two routes.
- **Feet:** feasible foot-axis dimensions scale as **L^0.95–L^1.03** on all
  three axes under either mass model — geometric similarity preserves a
  *feasible* foot, but the speed-maximising shape and the gait mechanism do
  not transfer: Mugatu gains speed through lateral roll, Zippy through its
  imposed stride and loses speed through pitch/retraction. Body attitude
  amplitudes are roughly scale-invariant (roll ~9–11°, pitch ~20–28°,
  yaw ~7–10°).
- **Motor-torque availability, as the paper frames it:** theoretical motor
  torque vs size ranges τ ∝ L^3.5 to L⁵ depending on magnetic loading,
  current density and cooling assumptions; empirical studies span τ ∝ L³
  to L⁵; stress-limited speed ω ∝ L⁻¹. Even in the worst case (m ∝ L³,
  torque exponent ~4), the paper finds minimum required walking torque
  "at the lower end of the torque available in existing motors" for
  quasi-passive walkers — motors *can* scale with these designs, but the
  margin is thinnest under the isometric mass model.

**Stated limits of the paper.** The controlled study spans leg lengths
0.02–1.2 m only; the survey is dominated by small robots. The results come
from two quasi-passive walkers with one hip actuator each; simulation does
not reproduce manufacturing tolerances, transmission losses, sensing
limits, friction variability or impact damage; "more highly actuated
bipeds, running gaits, compliant legs, and active stabilization may follow
different coefficients or even different dominant relationships." No power,
cost of transport, thermal, actuator-class, structural, battery or skin
analysis — those are §§4–6 of this doc.
https://arxiv.org/html/2603.22560v5

**Redesign workflow (§V-C of the paper), six steps:** (1) start from
isometric scaling but scale body dimensions more slowly, L_B ∝ L^0.87;
(2) scale the mass budget with m ∝ L² for bipeds; (3) scale walking
velocity as v ∝ L^1/2; (4) scale torque requirement by τ ∝ mL;
(5) re-identify the gait mechanism at the target scale; (6) re-optimise
contact morphology around that mechanism. Steps 1–4 are offered as
plausible starting points for other gravity-dominated natural legged
systems; steps 5–6 are deliberately system-specific.
https://arxiv.org/html/2603.22560v5

### 1.3 The programme-range factors, both laws

| Quantity | Empirical law (m ∝ L²) | Isometric law (m ∝ L³) |
|----------|------------------------|------------------------|
| Mass, 40 kg → | ×3.72 → 149 kg | ×7.17 → 287 kg |
| Knee torque demand (τ ∝ mL) | ×7.2 | ×13.8 |
| Walking speed (v ∝ L^1/2) | ×1.39 | ×1.39 |
| Cadence (f ∝ L^−1/2) | ×0.72 | ×0.72 |
| Fall energy (mgh) | ×7.2 | ×13.8 |

The two laws disagree by a factor of ~2 on mass and torque at the top of
the range. Everything below is therefore computed under **both** laws, and
any design claim that only works under one of them is flagged as such.
The empirical law is the planning prior (it is what real robots do); the
isometric law is the stress test (it is what happens if the design gets
relatively heavier as it grows — which is exactly what adding skin,
battery and warmth tends to do; see the open question at the end of §6).

---

## 2. Why biology scales the way it does

### 2.1 Kleiber's law — idle power per kg falls with size

Kleiber (1932) compiled basal metabolic rate for 13 mammal species from a
150 g rat to a 679 kg steer; log–log slope 0.74 ± 0.02, ruling out the 2/3
surface-area prediction. Canonical form B = B₀·M^(3/4), B₀ ≈ 3.4
W·kg^(−3/4) for placental mammals; mass-specific metabolic rate B/M ∝
M^(−1/4). McMahon (1973) derived the 3/4 exponent from elastic-similarity
arguments (energy metabolism during maximal sustained work depends on body
cross-sectional area, not total surface area; biological frequencies scale
as M^(−1/4); total body surface area scales as M^(5/8)). *Science*
179(4079):1201–1204. West, Brown & Enquist's fractal-network model (late
1990s) is the other standard derivation, from branching supply networks.
https://www.courseshub.world/savanna-megafauna/module0-scaling-laws —
https://pubmed.ncbi.nlm.nih.gov/4689015/ —
https://www.4biology.com/articles/scaling-laws-why-a-mouse-and-an-elephant-live-at-different-speeds/

**Robot relevance:** basal (idle) power per kg *falls* with size in
biology. For robots the analogue is not automatic — compute and sensor
power are roughly size-independent in absolute terms (see §6.3), so a
robot's idle W/kg falls *faster* than biology's, while its actuation W/kg
is set by §4, not by Kleiber. Do not quote Kleiber as a robot power law;
use it as the reason warm-body heating per kg falls with size (§6.1).

### 2.2 McMahon elastic similarity vs geometric similarity

**Geometric (isometric) similarity:** all lengths ∝ L, mass ∝ L³,
cross-sections ∝ L², stress ∝ L. **Elastic similarity (McMahon 1973):**
lengths increase as the (2/3) power of diameter — d ∝ L^(3/2) — so that a
column's deflection under its own weight stays proportional; somatic
dimensions of several animal species and many trees fit this rule.
*Science* 179:1201–1204.
https://pubmed.ncbi.nlm.nih.gov/4689015/

Measured mammalian limb-bone allometry sits between the two: Alexander et
al. (1979, *J. Zool.* 189:305–314) found mammalian mass vs bone length
m ∝ L^2.85 (shrew to elephant); Kilbourne & Hoffman (2013, *PLoS ONE*
8:e78392) found m ∝ L^2.5 for forelimbs and m ∝ L^2.7 for hindlimbs of
quadrupeds; avian bipeds show m ∝ L^2.44. Biewener (2005, *J. Exp. Biol.*
208:1665–1676) summarises the modern position: skeletal allometry is
modest — most groups scale with length ∝ diameter^0.89, closer to
geometric similarity (exponent 1.0) than to elastic similarity (0.67) or
stress similarity (0.5). All as cited in 2603.22560 §I-A.
https://arxiv.org/html/2603.22560v5 — https://pubmed.ncbi.nlm.nih.gov/15855398/

### 2.3 Biewener — constant peak stress, and posture as the cheat

Biewener (1989, *Science* 245(4913):45–48): peak bone stress during
strenuous activity is *independent of size* across mammals, maintaining a
safety factor of 2–4 (peak stresses 25–50% of failure strength). The
mechanism is postural: small animals run crouched, large animals run
upright, aligning limbs with the ground reaction force; muscle forces
required scale as body mass^0.74, not mass^1.0. The cost: upright posture
"likely limits the maneuverability and accelerative capability of large
animals." Biewener (1990, *Science* 250:1097–1103; and the 2005 review):
limb muscle mechanical advantage (EMA, the ratio of ground impulse to
muscle impulse) increases with body weight as W^0.25, matching bone/muscle
area scaling W^0.72–0.80 against muscle-force requirements W^0.75,
keeping bone and muscle stresses roughly constant over 0.04–300 kg. Above
~300 kg, mammals show more pronounced skeletal allometry and reduced
locomotor ability.
https://pubmed.ncbi.nlm.nih.gov/2740914/ —
https://pubmed.ncbi.nlm.nih.gov/15855398/

**Robot translation — a design point, not yet in any repo doc:** a robot
cannot change its posture the way an animal does unless the design
*allows* it. A humanoid with human-like crouched knees at 2.7 m pays the
full τ ∝ mL price; a design that straightens the leg (column-like stance,
larger effective moment arm for the ground force, smaller joint moments)
buys back torque exactly the way elephants do. Posture is a design
variable, not a given. Any scaling argument that holds posture fixed is
conservative — and any Titan-scale design that keeps a deep knee bend is
paying for it in torque.

### 2.4 Muscle force ∝ cross-sectional area (specific tension)

Muscle isometric force = specific tension × physiological cross-sectional
area (PCSA). The long-accepted mammalian value is 22.5 N/cm² (0.225 MPa).
A 2024 systematic review of human muscle in vivo (Persad et al., *J. Appl.
Physiol.* 137(4):945–962; 1,506 papers screened, 30 studies, 96 values)
proposes **26.8 N/cm² (0.268 MPa)** as the best human value, with knee
extensors at a median 29 N/cm² and reported values spanning 2–73 N/cm²
depending on method. Human quadriceps forces reach ~70 N/cm² during
running/jumping and ~100 N/cm² under isometric conditions in pinnate
muscle; the 250–500 W/kg of active muscle for isotonic power is the usual
power-density planning figure.
https://pubmed.ncbi.nlm.nih.gov/39169839/ —
https://pmc.ncbi.nlm.nih.gov/articles/PMC11486478/ —
https://basicmedicalkey.com/muscles-2/

Consequence for scaling: muscle force ∝ L² under isometry, while the load
it must carry ∝ L³ — relative strength falls as 1/L. Biology compensates
with posture (§2.3) and allometry (§2.2); a synthetic muscle with the same
0.27 MPa specific tension faces the identical wall, and the repo's
DEA/HASEL/TCP numbers must be judged against it (see §7.1).

### 2.5 Dynamic similarity (Froude) and the speed hump

Hill (1950) and Alexander & Jayes (1983, *J. Zool.* 201:135–152):
geometrically similar animals move at equal Froude number Fr = v²/(gL), so
v ∝ L^1/2 and stride frequency f ∝ L^−1/2. The 2603.22560 simulation
recovers exactly this (§1.2).
https://arxiv.org/html/2603.22560v5

Maximum running speed is *not* monotonic in size: Hirt et al. (2017,
*Nature Ecology & Evolution* 1:1116–1122) show a hump-shaped scaling law —
the largest animals are not the fastest, because of acceleration limits
and metabolic constraints; before the peak, velocity scales as v ∝ L^0.25.
Labonte et al. (2024, *Nature Communications* 15:2181) refine this with
dynamic-similarity analysis. Both as cited in 2603.22560 §I-A — their DOIs
were not opened for this doc; see §9.
https://www.nature.com/articles/s41559-017-0241-4 —
https://www.nature.com/articles/s41467-024-46269-w

A 2.7 m body will not be 1.39× faster than a 1.4 m body in practice unless
its power and acceleration budgets allow it — and its acceleration is
capped by the same torque limits as §7.1.

---

## 3. Real humanoids in 2026 — the L² law survives contact with hardware

### 3.1 The table

Heights are standing body height; masses include battery unless noted.
"Peak knee" is the vendor's peak joint-torque *rating* for the knee where
published — a rating, not a measured walking demand (see §3.3 for why the
distinction matters). Battery Wh is computed from mAh × nominal voltage
where the vendor gives mAh only (G1: 9,000 mAh × 13S × 3.7 V ≈ 432 Wh).

| Robot | Height | Mass | Peak knee torque | Battery | Runtime (vendor claim) |
|---|---|---|---|---|---|
| Berkeley Humanoid Lite | 0.80 m | 16 kg | ~20 Nm (6512 actuator) | 6S 4,000 mAh (~89 Wh) | ~30 min |
| Berkeley Humanoid (full) | 0.85 m | 16 kg | 9.7–81.1 Nm across 4 actuator types | 2× DJI TB50 | not stated |
| Unitree G1 (base) | 1.32 m | 35 kg | 90 Nm (120 Nm EDU) | 9,000 mAh, ~432 Wh | ~2 h |
| Honda ASIMO (2011) | 1.30 m | 48 kg | not published | Li-ion, capacity not published | ~40 min |
| Figure 02 | 1.68 m | 70 kg | 220 Nm (secondary source) | 2.25 kWh torso pack | ~5 h |
| Tesla Optimus Gen 2 | 1.73 m | 57 kg | not published (rotary 20/110/180 Nm classes; linear 500/3,900/8,000 N) | 2.3 kWh | ~8 h (light tasks) |
| Agility Digit 4 | 1.75 m | 63.5–64 kg | not published | capacity not disclosed | up to 4 h |
| Unitree H1 | 1.80 m | 47 kg | 360 Nm | 864 Wh (15 Ah, 67.2 V max) | not stated by vendor |
| Unitree H1-2 | 1.78 m | 70 kg | 360 Nm | 864 Wh | not stated |
| Agility Digit 5 (ann. Sep 2026) | 1.81 m | 129 kg | not published | not disclosed | 90 min |
| AIST HRP-5P | 1.82 m | 101 kg | not published (~2× HRP-2 joint torque/speed) | not published | not published |
| Boston Dynamics Atlas (electric) | 1.90 m | 90 kg | not published | capacity not disclosed | 4 h (2 h heavy lifting) |

Sources per row: Berkeley Lite — paper arXiv:2504.17249 as summarised at
https://peasant98.github.io/digest/2504.17249/ and
https://engineering.berkeley.edu/news/2025/11/building-bots-on-a-budget/
(0.8 m, 16 kg, ~20 Nm 6512, 6S 4000 mAh ~30 min, $4,312 BOM); Berkeley
Humanoid — https://merarobotics.com/en-us/humanoids/berkeley-humanoid/
(85 cm, 16 kg, 12 DoF, 9.7–81.1 Nm, 2× TB50); G1 —
https://www.robotshop.com/products/unitree-g1-humanoid-robot-us (1320 mm,
35 kg, 90 Nm knee, 9,000 mAh, ~2 h) and
https://www.robotshop.com/products/unitree-g1-edu-ultimate-h-humanoid-robot-us
(120 Nm EDU knee); ASIMO — http://aiwiki.ai/wiki/list_of_humanoid_robots
and https://ui44.com/categories/research (2011 model 130 cm, 48 kg,
57 DoF, 9 km/h, ~40 min); Figure 02 —
https://www.chipsilicon.com/humanoid/figure-02-humanoid-robot (168 cm,
70 kg, 2.25 kWh, 5 h, 25 kg) and https://specslib.com/en/humanoids/
(220 Nm peak torque — secondary); Optimus —
https://aihumanlove.com/tools/robots/optimus/specs.html and
https://optimusk.blog/blog/tesla-optimus-hardware-specs/ (173 cm, ~57 kg,
2.3 kWh, ~8 h, actuator classes 20/110/180 Nm and 500/3,900/8,000 N —
secondary compilations, Tesla publishes no spec sheet; see §9); Digit 4 —
https://www.humanrobots.si/robots/agility-robotics-digit-4/ (175 cm,
63.5 kg, 16 kg payload, up to 4 h) and
https://www.robotsusa.com/Agility-Digit.htm (2:1 run-to-charge); H1/H1-2 —
https://www.unitree.com/h1/ (180 cm, 47 kg, 360 Nm knee, 220 Nm hip,
189 Nm/kg, 864 Wh, 3.3 m/s); Digit 5 —
https://biorobot.ai/en/robot/agility-digit (181 cm, 129 kg, 22.7 kg,
90 min); HRP-5P — http://aiwiki.ai/wiki/list_of_humanoid_robots (182 cm,
101 kg, 37 DoF) and https://robottoday.com/suppliers-discovery/aist (~2×
HRP-2 torque, 2.9 kg outstretched arm hold); Atlas —
https://bostondynamics.com/wp-content/uploads/2026/01/atlas-spec-sheet.pdf
(1.9 m, 90 kg, 56 DoF, 4 h / 2 h heavy, 30/50 kg payload, 3 min swap,
IP67, rev. 10/15/2026 — PDF read in full).

Quadruped anchors for the small end (from the 2603.22560 survey's own
set): MIT Mini Cheetah 9 kg, 12 modular motors, 6:1 gearboxes, 40 rad/s
max joint speed, ~2.5 m/s; MIT Cheetah 3: 45 kg, body 0.600 m, leg links
0.34 m, 7.67:1 single-stage planetary, cost of transport 0.45 trotting,
0.45 kWh battery ~2 h runtime.
https://news.mit.edu/index.php/2019/mit-mini-cheetah-first-four-legged-robot-to-backflip-0304
— http://dspace.mit.edu/bitstream/handle/1721.1/126619/IROS.pdf —
https://spectrum.ieee.org/mit-mini-cheetah-accelerate-research

### 3.2 A fit of the table

A log–log regression of mass on body height over the 12 humanoids in the
table gives **m = 23.5 · H^2.01, R² = 0.85** — an exponent of 2.01,
essentially the paper's L² finding reproduced on an independent, current,
height-based dataset (the paper used leg length and found 1.91–1.95 for
bipeds). Arithmetic: regression recomputed for this doc from the table
values; predicted-vs-actual ratios run 0.61 (H1, the lightest for its
height) to 1.67 (Digit 5, the heaviest), with 9 of 12 robots within ±20%
of the fit. The fit is *not* a law — R² = 0.85 leaves real scatter, and
the scatter is the story: H1 (0.61×) is a deliberately skeletal speed
machine; Digit 5 (1.67×) nearly doubles Digit 4's mass at the same height
for payload and reach; HRP-5P (1.29×) carries heavy-labour structure.
Design choices move a robot ±40–70% off the line; the line itself is the
prior, not a cage.

Three families sit on or near that line, and the repo's size range spans
all three — which is why "the" scaling law is really a family choice:

- **Light-robot family** (G1 anchor: 35 kg at 1.32 m; H1: 47 kg at 1.80 m)
  — skeletal, minimal structure, short runtime or small pack.
- **Human-density family** (100 kg at 1.8 m — the knee doc's anchor;
  Figure 02: 70 kg at 1.68 m; Atlas: 90 kg at 1.90 m) — the Titan brief's
  family, since a warm furred body with a human-like surface cannot be
  skeletal.
- **Heavy-labour family** (HRP-5P: 101 kg at 1.82 m; Digit 5: 129 kg at
  1.81 m) — payload and structure dominate.

The mass at 2.7 m differs by family: ~150 kg on the empirical L² line
from a 40 kg / 1.4 m start, ~88 kg for the light family extrapolated from
G1, ~287 kg isometric. Any breakpoint stated as a *height* must name its
family; the ~2.1 m knee breakpoint in §7.1 is robust across families
precisely because all three routes land on the same height.

### 3.3 Torque per unit mass×length is roughly constant — except for the dynamic outlier

Knee peak torque divided by (body mass × body height), τ/(m·H), a check
of τ ∝ mL:

- G1: 90 / (35 × 1.32) = **1.95 Nm per kg·m**.
  https://www.robotshop.com/products/unitree-g1-humanoid-robot-us
- Berkeley Lite 6512: 20 / (16 × 0.80) = **1.56 Nm per kg·m**.
  https://peasant98.github.io/digest/2504.17249/
- Figure 02: 220 / (70 × 1.68) = **1.87 Nm per kg·m** (secondary torque
  figure — treat as approximate). https://specslib.com/en/humanoids/
- H1: 360 / (47 × 1.80) = **4.26 Nm per kg·m** — more than double the
  others.

Three independent platforms cluster at τ/(mH) ≈ 1.6–2.0 Nm/(kg·m) for
their *peak knee rating*. H1's 4.26 is not a refutation of τ ∝ mL; it is
a different design point — a peak rating sized for running at 3.3 m/s and
dynamic recovery, not for walking demand. **A peak rating and a demand are
different numbers, and comparing them across robots without saying which
is which produces fake contradictions.** The demand-side anchor is human
biomechanics: stair ascent ~116 Nm mean and sit-to-stand up to ~197 Nm
at ~100 kg scale (Costigan 2002; Yoshioka 2007 — as sourced in
`docs/knee-extensor-problem.md`), i.e. ~1.2–2.0 Nm per kg of body mass at
the knee for the hardest daily tasks, or ~2.0 Nm/kg at the 200 Nm
reference peak (200 Nm / 100 kg) with a 46 mm patellar-tendon moment arm
(4,348 N tendon force). The G1/H1 *ratings* sit 1.3–3.8× above that
demand — headroom for dynamics, not the demand itself.

### 3.4 Battery and runtime: the scale-invariant fraction

Average electrical draw implied by vendor capacity/runtime (capacity ÷
runtime — *average* power over the claimed runtime, not peak):

- G1: ~432 Wh / 2 h ≈ **216 W avg → 6.2 W/kg**.
  https://www.robotshop.com/products/unitree-g1-humanoid-robot-us
- Figure 02: 2,250 Wh / 5 h = **450 W avg → 6.4 W/kg**.
  https://www.chipsilicon.com/humanoid/figure-02-humanoid-robot
- Optimus Gen 2: 2,300 Wh / ~8 h ≈ **290 W avg → 5.1 W/kg**
  (light-to-moderate tasks; the 8 h figure is the most
  duty-cycle-dependent in the table).
  https://aihumanlove.com/tools/robots/optimus/specs.html
- Berkeley Lite: ~89 Wh / 0.5 h ≈ 178 W avg → **11.1 W/kg** — small
  robots pay more per kg (fixed compute/overhead, short runtime, no
  duty-cycle optimisation).
  https://peasant98.github.io/digest/2504.17249/
- Atlas and Digit 4: capacities undisclosed, no W/kg computable (a
  secondary source claims a 1.2 kWh LiPo pack and 1 h runtime for Digit 4,
  contradicting the vendor's 4 h; the vendor figure is used here and the
  1.2 kWh claim is listed in §9 as unverified).

Three of the four computable full-size platforms cluster at **5–6.5 W/kg
average draw** during their claimed runtimes. Against the repo's pack
planning figure of ~180 Wh/kg (`docs/power-thermal-budget.md`), an 8-hour
active day at 6 W/kg needs 48 Wh per kg of body mass, i.e. a pack mass of
48/180 = **27% of body mass** — and that fraction is *scale-invariant* as
long as W/kg draw is constant, because both the energy needed and the
energy stored scale with mass. The repo's own reference-body budget is
gentler (2.35 kWh / 13.06 kg pack for an 8 h day at ~235 W average),
reflecting a mixed duty cycle with idle time rather than continuous active
operation; the two figures bracket the planning range (roughly 10–27% of
body mass in battery for 8 h, depending on duty cycle), they do not
contradict each other. The breakpoint is therefore not energy — it is
*power delivery and heat* (§§4, 6), and at the small end it is *minimum
pack overhead* (BMS, housing, connectors) which does not scale down with
the cells.

---

## 4. Motor and actuator scaling: what torque density is actually available at each size?

### 4.1 The motor physics: torque ∝ gap radius², mass ∝ gap radius

The MIT Biomimetic Robotics Lab's actuator design method (Wensing et al.
2017, *IEEE Trans. Robotics*): "the output torque scales with the square
of the gap radius and the mass with the gap radius, assuming the
thicknesses of the rotor and stator remain constant" — so **torque density
(τ/mass) scales ∝ gap radius**, and the design optimum is to maximise gap
radius (large-diameter, short pancake motor) and minimise gear ratio. The
Cheetah implementation: an Emoteq HT-5001 PMSM with 77.5 mm gap radius
behind a 5.8:1 single-stage planetary; Cheetah 3 moved to 7.67:1; Mini
Cheetah uses ~6:1.
https://biomimetics.mit.edu/research/1a9ba04b-d200-4743-b8fc-bf231f3231f0/ —
https://dspace.mit.edu/entities/publication/8b15bcc8-c288-43aa-b923-69ce3c13b818

Consequences for scaling: if a motor is scaled isometrically (gap radius
∝ L, length ∝ L), torque ∝ r² × length ∝ L³ and mass ∝ L³, so **torque
density is flat under isometric scaling** — while knee-torque demand per kg
of body mass rises ∝ L (τ ∝ mL, so τ/m ∝ L). The actuator mass *fraction*
must therefore rise ∝ L unless torque density is improved by growing the
diameter faster than the length (pancake motors), raising the gear ratio
(losing backdrivability and speed), or switching actuator class. Worked in
§4.3 below.

The paper 2603.22560 §I-A records the literature disagreement on motor
torque scaling: theoretical τ ∝ L^3.5 (Haddadin et al. 2012; Seok et al.
2015) to τ ∝ L⁴ (Honsinger 1987; Chatzakos & Papadopoulos 2008; Reichert
et al. 2009) to τ ∝ L⁵ (Spletzer 1999), depending on assumptions about
magnetic loading, current density and cooling; empirical studies span
τ ∝ L³ (Dermitzakis et al. 2011) to τ ∝ L^3.5, L^3.8, L⁴ and L⁵.
Stress-limited speed ω ∝ L⁻¹.
https://arxiv.org/html/2603.22560v5 — Dermitzakis, Carbajal & Marden,
"Scaling laws in robotics", *Procedia Computer Science* 2011, verified via
Crossref: https://doi.org/10.1016/j.procs.2011.09.038

### 4.2 The buyable QDD ladder (CubeMars, module-level, peak ratings)

All figures from CubeMars product pages, read for this doc; torque density
computed here as peak torque ÷ module mass (the vendor's own "maximum
torque weight ratio" is quoted where it differs — see the AK10-9 note).

| Actuator | Peak torque | Rated torque | Mass | Peak torque density | Ratio |
|---|---|---|---|---|---|
| AKE60-8 KV80 | 12.5 Nm | 5 Nm | 260 g | 48.1 Nm/kg (vendor: 46) | 8:1 |
| AK80-9 V3.0 KV100 | 22 Nm | 9 Nm | 490 g | 44.9 Nm/kg (vendor: 44.9) | 9:1 |
| AK70-10 KV100 | 24.8 Nm | 8.3 Nm | 621 g | 39.9 Nm/kg | 10:1 |
| AK70-9 V3.0 KV60 | 29.2 Nm | 8.5 Nm | 540 g | 54.1 Nm/kg | 9:1 |
| AK10-9 V3.0 KV60 | 53 Nm | 18 Nm | 940 g | 56.4 Nm/kg | 9:1 |
| AK10-9 V2.0 KV100 | 48 Nm | 18 Nm | 960 g | 50.0 Nm/kg (vendor states 39.6) | 9:1 |
| AKA10-9 KV60 | 53 Nm | 18 Nm | 1,060 g | 50.0 Nm/kg (vendor: 50) | 9:1 |
| AK80-64 KV80 | 120 Nm | 48 Nm | 850 g | 141 Nm/kg | 64:1 |

Sources: https://www.cubemars.com/goods-1148-AK109V20KV100.html (AK10-9
V2.0: 48 Nm peak, 18 Nm rated, 960 g, Km 0.45 Nm/√W, back-drive 0.8 Nm,
backlash 0.33°) — https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html
(AK80-9 V3.0: 22 Nm, 490 g, 44.9 Nm/kg) —
https://www.cubemars.com/product/aka10-9-kv60-robotic-actuator.html
(AKA10-9: 53 Nm, 1,060 g, 50 Nm/kg, Km 0.32, Kt 0.16 Nm/A) —
https://www.cubemars.com/goods-1173-AKE608.html (AKE60-8: 12.5 Nm, 260 g,
46 Nm/kg) — comparison tables on the same pages for AK70-10 (24.8 Nm,
621 g), AK70-9 V3.0 (29.2 Nm, 540 g), AK80-64 (120 Nm, 850 g, 64:1),
AK10-9 V3.0 (53 Nm, 940 g).

**Reading the ladder:** buyable QDD modules cluster at **40–56 Nm/kg
peak** (module level, driver included), roughly flat across a 5× mass
range (260 g → 1,060 g) — i.e. torque density does *not* rise with module
size in this catalogue, because the gap-radius advantage is spent on the
gearbox and housing, not banked as density. The 141 Nm/kg AK80-64 is not a
free lunch: it buys torque with a 64:1 ratio, sacrificing the speed
(37–75 rpm no-load) and backdrivability that define QDD. The MIT
Cheetah's custom motor achieved a saturation torque density of ~27 Nm/kg
*at the motor level* behind a 5.8:1 stage (Wensing et al. 2017, as
summarised in secondary sources — the paper text itself was not re-read
for this doc; see §9). Unitree's M107 claims 189 Nm/kg peak (knee
360 Nm) — but the mass basis is not stated on Unitree's page, and an
independent review notes the page "does not disclose the M107 reduction
ratio" and that the density figure cannot be recalculated from published
data; the implied module mass is 360/189 = 1.90 kg.
https://www.unitree.com/h1/ —
https://www.mdpi.com/2079-9292/15/17/3834/pdf (review: M107 mass boundary
and reduction ratio not reported) —
https://humanoid.guide/torque-density-humanoid-actuators/ (189 Nm/kg is a
motor-level figure; the denominator's contents are unstated). Atlas's
actuators are claimed at 220 Nm/kg in a secondary aggregator; Boston
Dynamics publishes no joint-torque or actuator-mass figures, so that
number is unverified (see §9).
https://www.chipsilicon.com/humanoid/atlas-humanoid-robot

**The honest torque-density bands for this repo:** buyable QDD modules
40–56 Nm/kg peak (verified, module level); custom/proprietary integrated
joints 150–220 Nm/kg *claimed* (vendor figures, mass basis unstated,
peak-only, duty cycle unpublished). Any scaling argument that assumes
>60 Nm/kg from buyable hardware is assuming a custom motor programme.

### 4.3 Worked example — copper loss, and the actuator mass fraction vs size

**Copper loss scales with torque².** For a motor with motor constant Km
(Nm/√W), copper loss P_cu = τ_motor² / Km², where τ_motor is the torque
*at the motor shaft*, before the gear ratio. AK10-9 V2.0 KV100: Km = 0.45
Nm/√W, 9:1 ratio. At rated output 18 Nm, motor torque = 18/9 = 2.0 Nm,
so P_cu = (2.0/0.45)² = **19.8 W**. At peak output 48 Nm, motor torque =
5.33 Nm, P_cu = (5.33/0.45)² = **140 W** — 7.1× the rated copper loss for
2.7× the torque (the square law: (48/18)² = 7.11). Sources: Km and torques
from https://www.cubemars.com/goods-1148-AK109V20KV100.html ; the
P_cu = τ²/Km² relation is the standard motor-constant definition, as used
on the MIT actuator method page.
https://biomimetics.mit.edu/research/1a9ba04b-d200-4743-b8fc-bf231f3231f0/

**Actuator mass fraction vs size (demand-anchored).** Take the human
knee-demand anchor (200 Nm at 100 kg / 1.8 m, §3.3) and the empirical mass
law (m ∝ L², so τ_demand ∝ L³):

- 1.4 m / 40 kg body: demand = 200 × (40/100) × (1.4/1.8) = **62 Nm**.
  At 50 Nm/kg (buyable QDD): one knee motor = 62/50 = 1.24 kg = **3.1% of
  body mass**; at 189 Nm/kg (M107 claim): 0.33 kg = 0.8%.
- 1.8 m / 100 kg body: demand **200 Nm**. At 50 Nm/kg: 4.0 kg = **4.0%**
  per knee; at 189 Nm/kg: 1.06 kg = 1.1%.
- 2.7 m / 150 kg body (empirical law): demand = 200 × 1.5 × 1.5 =
  **450 Nm**. At 50 Nm/kg: 9.0 kg = **6.0%** per knee, **12% for both
  knees**; at 189 Nm/kg: 2.38 kg = 1.6% per knee.
- 2.7 m / 287 kg body (isometric law): demand = 200 × 2.87 × 1.5 =
  **861 Nm**. At 50 Nm/kg: 17.2 kg = **6.0%** per knee (same fraction —
  the fraction scales with L, not with the mass law, because τ/m ∝ L in
  both); at 189 Nm/kg: 4.56 kg = 1.6% per knee.

So with buyable QDD hardware the two knee motors alone grow from ~6% of
body mass at 1.4 m to ~12% at 2.7 m, before hips, ankles, arms, gearboxes,
drivers and structure are counted; with M107-class density they stay under
~3.2% for both knees. The breakpoint is not a cliff in the motor — it is
the point where the *catalogue* stops closing the budget and a custom
motor programme (large gap radius, integrated joint) becomes mandatory. On
the numbers above that point is crossed somewhere around 1.8–2.0 m for a
human-density body on buyable QDD alone (4 × AK10-9 peak = 212 Nm just
covers the 200 Nm demand at 1.8 m — `docs/knee-extensor-problem.md`
reaches the same verdict by a different route).

**Joint power scales with mass only.** Joint mechanical power P = τ·ω
with τ ∝ mL and stress-limited speed ω ∝ L⁻¹ (2603.22560 §I-A), so
**P ∝ m** — a 2.7 m body needs ~3.75× the joint power of a 1.4 m body
under the empirical mass law (150/40), not 7.2×. This is the one scaling
relation that is kind to large bodies, and it is why the battery fraction
in §3.4 is scale-invariant.
https://arxiv.org/html/2603.22560v5

### 4.4 What the other actuator classes do at scale

Force demand on a tendon scales only with mass, not with mL, because the
moment arm grows with the body: tendon force F = τ/arm, arm ∝ L, so
F ∝ m. At the 100 kg / 1.8 m anchor the knee needs 4,348 N at a 46 mm arm;
at 150 kg / 2.7 m (arm 46 × 2.7/1.8 = 69 mm) it needs 450/0.069 =
**6,522 N** (×1.5 = the mass ratio); at 287 kg it needs 861/0.069 =
**12,478 N** (×2.87). Against the repo's per-class verdicts at 100 kg
(`docs/knee-extensor-problem.md`, `docs/tcp-deep-dive.md`):

- **Electric (QDD):** passes at 1.8 m (4× AK10-9 = 212 Nm), needs
  dual-motor or custom joints beyond ~2.1 m (see §7.1).
- **McKibben (Festo DMSP-40, 6,000 N at 6 bar, 1M cycles at 6,000 N):**
  one unit = 276 Nm at the 100 kg anchor; 2 units cover the 150 kg /
  2.7 m demand (12,000 N ≥ 6,522 N), 3 cover the isometric 287 kg case
  (18,000 N ≥ 12,478 N). Pneumatics scale *gracefully* in force — the
  breakpoint is the compressor/power pack, not the muscle. Source for
  DMSP-40 figures: repo doc (Festo datasheet cited there).
- **Hydraulic (25 mm bore at 210 bar = 10,308 N → 474 Nm at the 100 kg
  anchor):** bore needed scales as √F, so the bore that exactly meets the
  150 kg demand is 25 × √(6,522/10,308) = **19.9 mm** — *smaller* than the
  100 kg bore, because the moment arm grew faster than the force.
  Equivalently the same 25 mm bore delivers 10,308 N × 0.069 m =
  **711 Nm** at the 2.7 m geometry, well above the 450 Nm demand.
  Hydraulics scale gracefully: pressure is size-independent, bore ∝
  √mass. The breakpoint is the wearable power pack (pump, valves, fluid,
  hoses), which the repo flags as unsourced. Source: repo doc.
- **DEA:** largest single-device compression force 87 N (repo doc, Sens.
  Actuators A 2019); 50 units at 100 kg → 75 units at 150 kg → 144 units
  at 287 kg. Fails at every size in this range as a prime mover; the count
  scales with mass and never gets better. Source: repo doc.
- **TCP (coiled nylon):** 198 mm² / 81 g of fibre passes on paper at
  100 kg → 297 mm² / 122 g at 150 kg; but heat per 200 J extension is
  18.5 kJ at 100 kg, scaling with force (∝ mass) to ~27.8 kJ at 150 kg —
  ~18.5 kW per knee at 1 Hz at 100 kg, ~27.8 kW at 150 kg. Fails on
  thermodynamics at every size; worse at large size because cooling area
  per kg falls (§6). Source: repo doc `docs/tcp-deep-dive.md`.
- **HASEL:** 172 triple-stacks at 100 kg → 258 at 150 kg; fails. Source:
  repo doc.

---

## 5. Structural scaling: beams, columns, and where a limb stops working

### 5.1 The governing relations

- **Euler buckling:** P_cr = π²EI / (KL)², where E = Young's modulus,
  I = second moment of area, L = unsupported length, K = effective-length
  factor (1.0 pinned–pinned, 0.5 fixed–fixed, 2.0 fixed–free). Doubling
  the length cuts the critical load to a quarter; the formula depends on
  stiffness and geometry, not on material strength, and is valid only
  while the critical stress stays below the proportional limit.
  https://en.wikipedia.org/wiki/Euler%27s_critical_load —
  https://www.hsmuniversity.org/us/course/pet-240-mechanics-of-solids/lesson-12-columns-and-buckling
- **Scaling of the buckling load:** for a tube scaled isometrically (all
  cross-section dimensions ∝ L), I ∝ L⁴, so P_cr ∝ L⁴/L² = **L²**, while
  the axial load it must carry ∝ mass ∝ L² (empirical) or L³ (isometric).
  Buckling margin is therefore *constant* under the empirical mass law
  and falls as 1/L under the isometric law. For a *fixed* section carried
  to a larger body, P_cr ∝ 1/L² while load ∝ L²–L³, so the margin
  collapses as L⁻⁴ to L⁻⁵.
- **Bending:** for equal deflection under a transverse load, diameter
  must grow as d ∝ (F·L²)^(1/4) with F ∝ m. Under the empirical law
  (m ∝ L²) that gives d ∝ (L²·L²)^0.25 = **L^1.0** — isometric
  proportions suffice. Under the isometric law (m ∝ L³) it gives
  d ∝ **L^1.25** — the limb must get relatively stockier with size. This
  is the structural version of McMahon's elastic similarity (§2.2): the
  empirical mass law is what lets real robots (and, approximately, real
  animals) keep near-isometric proportions.
- **Material choice is not a stiffness-per-weight choice among metals:**
  aluminium 6061-T6, A36 steel and Ti-6Al-4V all sit at 25.5–25.7 GPa per
  g/cm³ specific stiffness — metal choice is about strength, fatigue and
  cost, never stiffness per weight (repo's table,
  `docs/skeleton-materials-comparison.md`).

### 5.2 Worked example — the femur as a column, 1.4 m → 2.7 m

Anchor: the repo's worked femur — 450 mm long (≈ a 1.75 m body; human
femur ≈ 26% of height), 30 mm OD aluminium tube, 1.63 mm wall,
EI ≈ 1,194 N·m² (`docs/skeleton-materials-comparison.md`). P_cr at
K = 1: π² × 1,194 / 0.45² = 11,784 / 0.2025 = **58.2 kN**.

- **1.4 m body (femur 360 mm, section scaled isometrically: 24 mm OD,
  EI = 1,194 × (24/30)⁴ = 489 N·m²):** P_cr = π² × 489 / 0.36² = 4,826 /
  0.1296 = **37.2 kN**. Single-leg dynamic peak load ≈ 3 × body weight =
  3 × 40 × 9.81 = **1,177 N**. Buckling margin **31.6×**.
- **2.7 m body, empirical mass 150 kg (femur 694 mm, 46.3 mm OD,
  EI = 1,194 × (46.3/30)⁴ = 6,756 N·m²):** P_cr = π² × 6,756 / 0.694² =
  66,672 / 0.4816 = **138.4 kN**. Load = 3 × 150 × 9.81 = **4,415 N**.
  Margin **31.3×** — preserved, as §5.1 predicts.
- **2.7 m body, isometric mass 287 kg (same 694 mm section):** load =
  3 × 287 × 9.81 = **8,446 N**. Margin **16.4×** — halved, still
  comfortable.
- **2.7 m body, but the 1.4 m section carried unchanged (24 mm OD, EI 489,
  stretched to 694 mm):** P_cr = π² × 489 / 0.694² = 4,826 / 0.4816 =
  **10.0 kN**. Against the empirical load (4,415 N) the margin is
  **2.3×**; against the isometric load (8,446 N) it is **1.19×** —
  essentially at the edge, before any safety factor, impact load, or
  bending moment is counted.

**Verdict:** Euler buckling of the femur is *not* the binding constraint
if the section is scaled with the body — the margin survives. The
breakpoint is a *design-discipline* failure, not a physics wall: a section
sized for the small body and carried unchanged to the large body is at
buckling failure. The repo's equal-stiffness femur masses (aluminium /
steel / titanium ~187 g, pultruded carbon tube 54 g, solid PLA rod
1,139 g at 51 mm diameter — `docs/skeleton-materials-comparison.md`) scale
with the section, so the same conclusion holds in mass terms: the carbon
femur is 54 g at 1.75 m scale and ~54 × (2.7/1.75)³ ≈ 198 g isometrically
at 2.7 m — still trivial against a 150 kg body. Structure is cheap at
these scales; **what actually breaks first is bending stiffness at the
joints, joint-housing strength, and fastener/bolt shear — none of which
follow the clean L² buckling law, and none of which any repo doc has yet
quantified.** That is a gap for this programme to name explicitly (§9).

The 3× body-weight single-leg dynamic peak load used above is a planning
assumption (running/jumping peaks), not a measured value for these robots;
margins scale linearly with it, so a 2× assumption would raise every
margin by 1.5×.

### 5.3 What the skeleton numbers imply for the 2.7 m end

- At 2.7 m the femur is ~694 mm long; a carbon-tube femur at equal
  stiffness is ~187 g (scaling above) — the skeleton stays a small
  fraction of body mass at every size in the range. The skeleton does not
  force a regime change; the actuators (§4) and the cooling (§6) do.
- The real structural breakpoint in the range is more likely the **joint
  housing and bearing**: `docs/joint-design-survey.md` found no open design
  publishing a 200 Nm bearing joint, and the bearing is not the problem —
  the housing, preload and integration are the unpublished craft. Housing
  loads scale with joint torque (∝ L³ empirical), while housing *mass* at
  fixed wall thickness scales ∝ L² — so housing wall thickness must grow
  ∝ L to hold stress constant (for a housing of diameter ∝ L and wall t,
  section modulus ∝ L²·t, so t ∝ τ/L² ∝ L³/L² = L), i.e. housing mass
  ∝ L³, faster than body mass under the empirical law. This is derived
  arithmetic, not a published result; the doc presents it as such and
  flags the lack of published housing data (§9).

---

## 6. Thermal and power scaling

### 6.1 Surface area, heat rejection, and the asymmetry that matters

**Du Bois surface area** A = 0.202 · W^0.425 · H^0.725 (W in kg, H in m),
the standard human body-surface formula used in
`docs/power-thermal-budget.md`. Computed here:

- 1.4 m / 40 kg: A = 0.202 × 40^0.425 × 1.4^0.725 = 0.202 × 4.795 ×
  1.276 = **1.24 m²**
- 2.7 m / 150 kg (empirical): A = 0.202 × 8.410 × 2.055 = **3.49 m²**
- 2.7 m / 287 kg (isometric): A = 0.202 × 11.078 × 2.055 = **4.60 m²**
- Check against the repo: its reference body is ≈1.9 m² — consistent with
  ~72 kg / 1.8 m by the same formula.

**Passive heat rejection** (Newton's law of cooling, Q = h·A·ΔT; natural
convection in still air h ≈ 5–25 W/m²·K, forced air 10–200 W/m²·K —
typical engineering ranges). Using the repo's h = 7.8 W/m²·K and a 37 °C
skin in 30 °C air (ΔT = 7 K), the same conditions as the repo's ~104 W
figure for its 1.9 m² body (7.8 × 1.9 × 7 = 103.7 W ✓):

- 1.4 m / 40 kg: 7.8 × 1.24 × 7 = **67.5 W → 1.69 W/kg**
- 2.7 m / 150 kg: 7.8 × 3.49 × 7 = **190.6 W → 1.27 W/kg**
- 2.7 m / 287 kg: 7.8 × 4.60 × 7 = **251.0 W → 0.87 W/kg**

**Passive rejection per kg falls ~25% (empirical) to ~48% (isometric)
across the range.** Sources: Du Bois formula and h = 7.8 as used in the
repo's `docs/power-thermal-budget.md`; convection ranges
https://cfdland.com/natural-convection-understanding-heat-transfer-in-fluid-systems/
(air free convection 5–25 W/m²K) and
https://globalcalc.net/c/us/heat-transfer-coefficient-calculator/ (still
air 5–25, forced air 10–200 W/m²·K).

**Warm-body heating goes the other way.** Bare skin at 36–37 °C in 21 °C
air (ΔT = 15 K, h = 7.8 — repo's conditions, which give 222 W at 1.9 m²):

- 1.4 m: 7.8 × 1.24 × 15 = **145 W → 3.6 W/kg**
- 2.7 m / 150 kg: 7.8 × 3.49 × 15 = **408 W → 2.7 W/kg**
- 2.7 m / 287 kg: 7.8 × 4.60 × 15 = **538 W → 1.9 W/kg**
- At 1 clo of cover the repo's factor is 101/222 = 0.455, giving 66 W /
  186 W / 245 W respectively.

**Heating per kg *falls* with size while cooling per kg also *falls* with
size.** Both follow surface/volume — but they bite on opposite ends of the
design: a large body is easier to keep warm per kg (good for the Titan
brief) and harder to keep cool per kg (bad for actuators). The repo's
`docs/power-thermal-budget.md` already contains the 1.9 m² numbers; the
size dependence above is new.

**Open question carried from the research map:** does the empirical
m ∝ L² law survive the addition of skin, battery, and warmth requirements,
which are closer to surface- or volume-driven than structure-driven? The
numbers above suggest a partial answer: skin mass scales with area (L²),
battery with mass (L²–L³), warmth with area — none of them pushes the
total back to L³ on its own. But the *packaging* of a 27%-of-mass battery
in a torso whose volume scales as L³ while its surface scales as L² is a
different question, and it is the packaging — not the energy — that may
break first (§7.4).

### 6.2 Actuator heat per unit torque

Copper loss is the dominant actuator heat at high torque: P_cu =
τ_motor²/Km² (§4.3). Per unit *output* torque, with gear ratio N:
P_cu/τ_out = τ_out/(N²·Km²) — so heat per Nm falls as the square of the
gear ratio, which is why high-ratio joints run cooler per Nm but slower.
At the AK10-9's numbers: 19.8 W copper at 18 Nm rated (1.10 W per Nm) vs
140 W at 48 Nm peak (2.93 W per Nm). The peak is thermally expensive:
7.1× the heat for 2.7× the torque.

**The thermal breakpoint, stated as a condition rather than a false
precision:** passive cooling fails when sustained actuator heat per kg
exceeds the rejection per kg in §6.1 — ~1.27 W/kg at 2.7 m empirical
(30 °C ambient, still air, 37 °C skin). The repo's reference body already
carries a 120 W actuation line against ~104 W max passive rejection at
30 °C (`docs/power-thermal-budget.md` /
`docs/power-thermal-budget-model.md` — the 120 W figure is the note's own
softest number, per the Dec 6 log). The honest statement: **the programme
is already at the passive-cooling boundary at human scale in a warm room;
scaling up halves the margin per kg, so forced air (h 10–200 W/m²·K, i.e.
up to ~10× the still-air coefficient) or liquid cooling becomes mandatory
somewhere in the 2.0–2.4 m band for a warm-skinned body doing sustained
work** — the exact crossover needs the thermal model run at each size
with a measured actuation duty cycle, and this doc does not invent one.
For a *cold-skinned* industrial body the same arithmetic applies with a
larger ΔT (skin at ambient + 20 K instead of +7 K roughly triples the
passive budget), which is why Atlas/Figure/Digit do not hit this wall:
they are not warm, and they are not insulated by fur/skin.

### 6.3 Battery energy vs mass — size-independent, with two caveats

Cell level: Samsung INR21700-50S, 5,000 mAh, 18 Wh, 72 g → **250 Wh/kg**
computed (18/0.072); the datasheet's own typical energy density is
267 Wh/kg (18.15 Wh). Pack level ~180 Wh/kg is the repo's planning figure
(`docs/power-thermal-budget.md`).
https://cellsaviors.com/cell-database/samsung-inr21700-50s —
https://www.18650batterystore.com/products/samsung-50s-21700-5000mah-25a-battery
(datasheet V1.0 2021-04-19: 5,000 mAh typ, 72.0 g max, 18.0 Wh)

**Runtime scaling:** Wh/kg is size-independent, and W/kg draw is roughly
size-independent for full-size platforms (§3.4: 5–6.5 W/kg), so runtime is
scale-invariant *if* the pack mass fraction is held — 8 h active needs
~27% of body mass in battery at 6 W/kg and 180 Wh/kg (§3.4). No breakpoint
from energy.

**Caveat 1 — peak power:** peak draw scales ∝ m (joint power ∝ m, §4.3)
and pack current capability scales with pack mass ∝ m, so C-rate is
scale-invariant too — *provided* the pack fraction is held. If a design
shrinks the pack fraction at large size to save mass, peak current per
cell rises and the pack becomes the limit.

**Caveat 2 — small end:** at 1.4 m / 40 kg, an 8 h active pack is
0.27 × 40 = 10.8 kg — over a quarter of the robot, in a torso with
~1.24 m² of surface and limited volume. Cell/BMS/housing overhead does not
scale down linearly, so the small body pays a worse pack fraction than the
large one. The repo's G1 data point is consistent: ~432 Wh in a 35 kg
robot is 12.3 Wh/kg of body mass, i.e. only ~2 h at its 6.2 W/kg draw —
Unitree chose a small pack and a short runtime, not a big pack.

**Compute/idle power breaks the scale-invariance at the small end:** an
Orin-class module draws tens of watts regardless of body size; at 40 kg
that is ~1 W/kg before any actuator moves, at 150 kg it is ~0.3 W/kg.
Biology's Kleiber law (§2.1) says the same thing in reverse for idle
metabolism — small bodies pay more per kg for their brains. The power
budget at every size should carry a fixed-overhead term (compute +
sensors + idle electronics), not a pure W/kg figure.

### 6.4 Fall energy and test safety scale the worst of all

Fall energy from standing (CoM at ~half height): 1.4 m / 40 kg:
40 × 9.81 × 0.70 = **275 J**; 2.7 m / 150 kg: 150 × 9.81 × 1.35 =
**1,987 J** (×7.2, empirical); 2.7 m / 287 kg: 287 × 9.81 × 1.35 =
**3,801 J** (×13.8, isometric). Same factors as the research map's §3
table, arithmetic shown. A 2.7 m fall carries the energy of a ~2 kJ
impact — the structure, skin and test rig must absorb it, and human
testers must not be in the fall zone. This is the steepest scaling in the
whole doc (L³–L⁴ for energy, since mgh with m ∝ L²–L³ and h ∝ L).

---

## 7. Where designs break — concrete breakpoints in the 1.4 → 2.7 m range

### 7.1 Actuator classes at the knee (the binding joint)

Demand anchor: 200 Nm at 100 kg / 1.8 m (`docs/knee-extensor-problem.md`);
demand scales τ ∝ mL. Tendon forces use the moment arm scaled with
height: arm(1.4 m) = 46 × 1.4/1.8 = 35.8 mm, so the 1.4 m tendon force is
62.2 Nm / 0.0358 m = 1,739 N; arm(2.7 m) = 69 mm, giving 6,522 N
(empirical) and 12,478 N (isometric) as in §4.4.

| Actuator class | 1.4 m / 40 kg (demand 62 Nm) | 1.8 m / 100 kg (demand 200 Nm) | 2.7 m / 150 kg empirical (demand 450 Nm) | 2.7 m / 287 kg isometric (demand 861 Nm) | Breakpoint |
|---|---|---|---|---|---|
| QDD electric, buyable (AK10-9, 53 Nm peak) | 2 units (106 Nm) ✓ | 4 units (212 Nm) ✓ | 9 units (477 Nm) — absurd count | 17 units — absurd | **~2.1 m**: the largest single QDD knee (H1 M107, 360 Nm) is the ceiling; see below |
| QDD electric, custom (M107-class, 360 Nm) | ✓ | ✓ | 450 > 360 ✗ — needs dual-motor knee or higher ratio | ✗ | **~2.1–2.2 m / ~150 kg** (both mass laws agree on height) |
| McKibben DMSP-40 (6,000 N) | 1 unit (6,000 N ≥ 1,739 N needed at 40 kg) | 1 unit (6,000 ≥ 4,348 N) ✓ | 2 units (12,000 ≥ 6,522 N) ✓ | 3 units (18,000 ≥ 12,478 N) ✓ | No force breakpoint in range; compressor/power pack is the limit |
| Hydraulic, 210 bar | 25 mm bore → 10,308 N × 0.0358 m arm = 369 Nm ≥ 62 Nm ✓ | 25 mm bore = 474 Nm ✓ | same 25 mm bore = 711 Nm ≥ 450 Nm ✓ | bore 25 × √(12,478/10,308) = 27.5 mm ✓ | No cylinder breakpoint in range; power pack is the limit |
| DEA (87 N record device) | 16 units (1,348/87) | 50 units | 75 units | 144 units | Fails at every size; count ∝ mass |
| TCP (198 mm² at 100 kg) | 79 mm² | 198 mm² | 297 mm², heat 27.8 kJ/extension | 569 mm², heat 53 kJ/extension | Fails on thermodynamics at every size; worse with size |
| HASEL (172 triple-stacks at 100 kg) | 69 stacks | 172 stacks | 258 stacks | 495 stacks | Fails at every size; count ∝ mass |

**The single-QDD-knee breakpoint, worked three ways.** Set demand =
360 Nm (largest published QDD knee, H1 M107). Human-density family:
200 × (L/1.8)³ = 360 (empirical law, since m ∝ L² makes τ ∝ L³) →
(L/1.8)³ = 1.8 → L/1.8 = 1.216 → **L = 2.19 m, m = 100 × 1.216² =
148 kg**. Under the isometric law: 200 × (L/1.8)⁴ = 360 →
(L/1.8)⁴ = 1.8 → L/1.8 = 1.158 → **L = 2.08 m, m = 155 kg**.
Light-robot family (G1 anchor, 90 Nm at 35 kg / 1.32 m):
90 × (L/1.32)³ = 360 → **L = 2.10 m, m = 88 kg**. **All three routes land
at ~2.1 m.** The height breakpoint is robust; the mass at the breakpoint
is family-dependent (88 vs ~150 kg). Beyond ~2.1 m a knee needs dual
motors, a higher-ratio (non-backdrivable) gearbox, or a different actuator
class.

### 7.2 Cooling: the passive boundary is crossed inside the range

From §6.1–6.2: passive rejection per kg falls 1.69 → 1.27 W/kg
(empirical) from 1.4 → 2.7 m at 30 °C ambient, still air, 37 °C skin. A
warm-skinned body doing sustained work needs forced air (h up to
10–200 W/m²·K) or liquid cooling once its sustained actuator heat per kg
exceeds that line. The repo's reference body is already at the boundary at
human scale (120 W actuation vs ~104 W max passive rejection at 30 °C).
**Breakpoint: ~2.0–2.4 m for a warm-skinned, furred/insulated body in a
30 °C room** — stated as a band, because the exact point needs a measured
actuation duty cycle per size, which does not exist yet. A cold-skinned
industrial body (ΔT ~20 K instead of 7 K) roughly triples the passive
budget and does not hit this wall in the range. This is the single most
programme-relevant breakpoint in the doc: it is the one that forces an
*architectural* change (cooling system) rather than a *sizing* change, and
it interacts with the skin/fur workstream (insulation that keeps heat in
for warmth also keeps actuator heat in).

### 7.3 Structure: no physics wall, one discipline wall

From §5.2: a section scaled with the body keeps its buckling margin (31×)
across the range; a section carried unchanged from the 1.4 m body to the
2.7 m body drops to 2.3× (empirical) or 1.19× (isometric) — the discipline
breakpoint, not a material limit. Bending requires diameter ∝ L^1.25 under
the isometric mass law (§5.1), i.e. the isometric family must get
relatively stockier; under the empirical law isometric proportions survive.
Joint housings are the unquantified risk (§5.3): housing wall thickness
must grow ∝ L to hold stress constant, so housing mass grows ∝ L³ —
faster than body mass under the empirical law.

### 7.4 Battery and runtime: no breakpoint; the fraction is the story

From §3.4/§6.3: 8 h of active operation needs ~27% of body mass in
battery at 6 W/kg and 180 Wh/kg, at every size. No breakpoint — but the
*consequence* is that a 2.7 m / 150 kg body carries a ~40 kg battery
(0.27 × 150), and a 2.7 m / 287 kg body carries ~77 kg. That battery is a
structural and thermal mass that must be placed, cooled, and protected; at
1.4 m the same fraction is 10.8 kg in a much smaller torso. The
breakpoint, if any, is packaging and crash safety of a 40–77 kg pack, not
energy.

### 7.5 Control, gait, and the good news

- **Cadence falls:** stride frequency f ∝ L^−1/2, so a 2.7 m body runs its
  gait ~28% slower than a 1.4 m body (factor 0.72). Control bandwidth,
  sensor latency budgets and actuator response requirements all *loosen*
  with size. Small is hard for control; large is hard for torque and heat.
- **Speed rises, then must fall:** v ∝ L^1/2 under dynamic similarity
  (2.7 m walks 1.39× faster than 1.4 m at the same Froude number), but
  Hirt et al.'s hump (§2.5) says maximum speed peaks at intermediate size
  and the largest animals are not the fastest. A 2.7 m body will not be
  1.39× faster in practice unless its power and acceleration budgets allow
  it — and its acceleration is capped by the same torque limits as §7.1.
- **Feet scale cleanly:** feasible foot dimensions ∝ L^0.95–1.03 (§1.2) —
  geometric similarity works for feet; only the *optimum* needs
  re-finding per size.
- **The summary table** (factors from 1.4 → 2.7 m, r = 1.929):

| Quantity | Empirical law (m ∝ L²) | Isometric law (m ∝ L³) | Which binds |
|---|---|---|---|
| Mass | ×3.72 (40 → 149 kg) | ×7.17 (40 → 287 kg) | — |
| Knee torque demand | ×7.2 (62 → 450 Nm) | ×13.83 (62 → 861 Nm) | §7.1 |
| Tendon force | ×3.75 (1,739 → 6,522 N) | ×7.17 (1,739 → 12,478 N) | — |
| Joint power | ×3.75 | ×7.17 | — |
| Walking speed | ×1.39 | ×1.39 | — |
| Cadence | ×0.72 | ×0.72 | — |
| Surface area (Du Bois) | ×2.82 (1.24 → 3.49 m²) | ×3.71 (1.24 → 4.60 m²) | §7.2 |
| Passive rejection per kg | ×0.75 (1.69 → 1.27 W/kg) | ×0.52 (1.69 → 0.87 W/kg) | §7.2 |
| Fall energy | ×7.2 (275 → 1,987 J) | ×13.8 (275 → 3,801 J) | §6.4 |
| Femur buckling margin (scaled section) | ×1.0 (31× preserved) | ×0.52 (31× → 16×) | §7.3 |
| Knee-motor mass fraction (50 Nm/kg QDD) | ×1.93 (3.1% → 6.0% per knee) | ×1.93 (same) | §4.3 |

---

## 8. Design rules per size band

The research map's conclusion stands — one architecture cannot span the
range — and this doc now says *where* it changes and *what* changes:

**1.4 m class (small body, ~40 kg).** Buyable QDD closes the knee with
2× AK10-9 (106 Nm vs 62 Nm demand) and the knee motors are ~6% of body
mass for both knees. Structure is trivially strong (31× buckling margin).
The hard problems here are the *small-end* ones: the battery is 10.8 kg
in a small torso for 8 h active (pack overhead does not scale down),
compute/idle is ~1 W/kg before any actuator moves, and control cadence is
fastest. Warmth is cheap per kg in absolute terms (145 W bare) but the
heating *fraction* of the power budget is the largest. Build this size
first: it is the only size where the catalogue closes every budget.

**1.8 m class (human scale, ~100 kg).** Buyable QDD just closes the knee
(4× AK10-9 peak = 212 Nm vs 200 Nm demand) — with no headroom for
dynamics, which is why every real platform at this size runs a custom or
oversized joint (H1's 360 Nm, Figure's 220 Nm class). Passive cooling is
already at the boundary in a warm room (120 W actuation vs ~104 W max
rejection at 30 °C). This is the size to prove the warm-skin + cooling
architecture, because the margin is thinnest here relative to the
attention it gets: everyone designs for human scale, and human scale is
already marginal on cooling.

**2.1 m — the knee breakpoint.** Past ~2.1 m, no single published QDD
knee serves the joint. The design must fork: dual-motor knees, a
high-ratio (non-backdrivable) gearbox, or a force-scaling class
(McKibben / hydraulic, whose tendon force scales only with mass). This
fork is a *programme decision*, not a sizing tweak — it changes the
transmission, the control (backdrivability), and the power pack
(compressor or hydraulics) at once. Do not cross 2.1 m on a QDD roadmap
without making that decision explicitly.

**2.7 m class (~150 kg empirical / ~287 kg isometric).** Two knee motors
at buyable density are 12% of body mass; M107-class density keeps them
under 3.2%. Forced or liquid cooling is mandatory for a warm-skinned body
(the ~2.0–2.4 m band is crossed). The battery is a 40–77 kg structural
mass. Fall energy is 2–3.8 kJ — the test rig and the fall zone are safety
engineering, not a footnote. Structure itself is still fine *if* sections
are scaled with the body; joint housings are the unquantified risk. The
good news: cadence is 28% slower, joint power scales only with mass, and
heating per kg is at its lowest (2.7 W/kg bare) — the large body is the
easiest to keep warm and the hardest to keep cool.

**Posture as a lever at every size.** A straighter-legged stance buys back
torque the way elephants buy it (§2.3). The knee demand numbers in this
doc assume human-like geometry (46 mm moment arm at 1.8 m, scaled with
height). A design that straightens the leg under load, or lengthens the
effective moment arm, changes the demand itself — the cheapest torque in
the programme is the torque you do not need.

---

## 9. Gaps, unverified items, and what to measure

- **G1 — No published scaling law exists for soft-actuator force or power
  vs size** (DEA/HASEL/TCP/McKibben), for battery-pack mass fraction vs
  size for humanoids, for thermal rejection vs size for a warm-skinned
  body, or for structural joint-housing mass vs size. Those four are
  original contributions the programme will have to make itself, by
  measurement. This doc states them as gaps, not as covered ground.
- **G2 — Unitree M107 mass and reduction ratio:** Unitree publishes
  360 Nm knee torque and 189 Nm/kg peak torque density but not the module
  mass or gear ratio; the implied 1.90 kg is arithmetic (360/189), not a
  published figure. An MDPI review (2026) confirms the ratio and mass
  boundary are not reported. Treat 189 Nm/kg as a vendor claim with an
  unstated denominator.
  https://www.unitree.com/h1/ — https://www.mdpi.com/2079-9292/15/17/3834/pdf
- **G3 — Atlas actuator torque density 220 Nm/kg:** appears only in a
  secondary aggregator (ChipSilicon); Boston Dynamics' own spec sheet
  (read in full) publishes no joint torque or actuator mass. Do not use
  220 Nm/kg as a fact.
  https://www.chipsilicon.com/humanoid/atlas-humanoid-robot —
  https://bostondynamics.com/wp-content/uploads/2026/01/atlas-spec-sheet.pdf
- **G4 — Figure 02 peak torque 220 Nm:** from SpecsLib (secondary
  aggregator claiming manufacturer-sourced data); Figure AI's own pages do
  not publish a torque figure. Used in §3.3 with the flag.
  https://specslib.com/en/humanoids/
- **G5 — Digit 4 battery 1.2 kWh / 1 h runtime:** claimed by a secondary
  aggregator (ChipSilicon) and contradicted by Agility's own "up to 4 h"
  claim; Agility does not publish capacity. The vendor's 4 h figure is used
  in this doc.
  https://www.chipsilicon.com/humanoid/digit-humanoid-robot
- **G6 — MIT Cheetah saturation torque density ~27 Nm/kg:** stated in
  secondary summaries of Wensing et al. 2017; the paper text was not
  re-read for this doc (only the DSpace record and the MIT method page
  were opened).
  https://dspace.mit.edu/entities/publication/8b15bcc8-c288-43aa-b923-69ce3c13b818
- **G7 — CubeMars AK10-9 V2.0 vendor-stated torque density 39.6 Nm/kg**
  is inconsistent with its own published 48 Nm peak and 960 g mass
  (48/0.96 = 50.0). The computed 50.0 is used in this doc; the discrepancy
  is unexplained (possibly a different mass basis, e.g. including
  cables/driver, or a stale figure).
  https://www.cubemars.com/goods-1148-AK109V20KV100.html
- **G8 — Rodriguez & Hess (2026), R. Soc. Open Sci. rsos.252471:** the
  motor-scaling paper 2603.22560 cites as [26]; existence and venue
  verified via Crossref review records; full text not read. Its exponents
  must be read before this doc cites them.
  https://doi.org/10.1098/rsos.252471
- **G9 — Labonte et al. 2024 and Hirt et al. 2017 DOIs** in §2.5 were
  constructed from the journal/volume/article numbers in 2603.22560's
  reference list and were not opened. Verify before citing as links.
- **G10 — Saerens et al. 2019/2020, Waldron & Hubert 2000, Chatzakos &
  Papadopoulos 2008, Seok et al. 2015:** cited in 2603.22560's reference
  list; venues/DOIs not verified for this doc. No URLs given for them.
- **G11 — 2603.22560's promised open-source survey dataset and simulation
  repository:** the paper states both "will be released"; neither was
  located or checked for this doc.
- **G12 — Optimus actuator torque classes (20/110/180 Nm rotary;
  500/3,900/8,000 N linear) and the ~8 h runtime:** from secondary spec
  compilations, not from a Tesla spec sheet — Tesla has published no Gen 3
  spec sheet, and Gen 2 figures are reported/leaked.
- **G13 — H1 battery runtime:** Unitree does not state one; reseller
  figures of 1–1.5 h were not used.
- **G14 — Thermal crossover band 2.0–2.4 m (§7.2):** an estimate from the
  per-kg rejection arithmetic, not a measured fact; it needs the thermal
  model run per size with a measured actuation duty cycle.
- **G15 — Joint-housing wall-thickness scaling (§5.3):** derived
  arithmetic, not a published result; no published housing data was found.
- **G16 — The 3× body-weight single-leg dynamic peak load** used in §5.2
  is a planning assumption (running/jumping peaks), not a measured value
  for these robots; margins scale linearly with it.
- **G17 — Human 100 kg / 1.8 m demand anchor:** a design reference, not a
  population statistic; the knee-torque figures themselves (116 Nm stair,
  ~197 Nm sit-to-stand) are sourced in `docs/knee-extensor-problem.md`.

**Cheap experiments this doc enables (no hardware spend until the curve
says the tail earns its mass):**

- **E1 — Knee-torque demand vs height, measured.** The τ ∝ mL law rests
  on two quasi-passive walkers and human biomechanics. Put the SO-101 /
  ODRI leg on a force plate at two heights and measure stance knee torque
  per kg·m; one number either confirms or breaks §3.3's cluster.
- **E2 — Thermal model per size.** Run the `thermal/` model at 1.4, 1.8
  and 2.7 m with a stated actuation duty cycle; the crossover band in §7.2
  becomes a number instead of a band.
- **E3 — Housing stress vs size.** One aluminium knee housing, FEA at
  62 / 200 / 450 Nm with wall thickness swept; the §5.3 derived claim
  (t ∝ L) either survives or dies on the first run.
- **E4 — Posture lever.** Same leg, two stance geometries (crouched vs
  straight); measure the knee torque for the same ground force. The
  Biewener cheat, quantified on our own hardware.

---

## Sources

Full URLs, in order of first use. Papers read in full are marked [read];
abstracts/API records only are marked [abstract]. Repo docs are local
files (no URL) and are cited by path.

1. Oke et al., "Allometric Scaling Laws for Bipedal Robots",
   arXiv:2603.22560v5 [read — HTML full text; abstract re-verified live
   2026-12-08] — https://arxiv.org/abs/2603.22560 —
   https://arxiv.org/html/2603.22560v5
2. Galileo, *Two New Sciences* (1638), Second Day, via the scaling-law
   notes [read] —
   https://www.courseshub.world/savanna-megafauna/module0-scaling-laws
3. Haldane, "On Being the Right Size" (1926) [read — restored 1927 text]
   — https://emend.press/haldane.html —
   https://en.wikipedia.org/wiki/On_Being_the_Right_Size
4. Kleiber's law / megafauna scaling notes [read] —
   https://www.courseshub.world/savanna-megafauna/module0-scaling-laws
5. McMahon, "Size and shape in biology", *Science* 179:1201–1204 (1973)
   [abstract via PubMed] — https://pubmed.ncbi.nlm.nih.gov/4689015/
6. Scaling-laws explainer incl. West–Brown–Enquist [read] —
   https://www.4biology.com/articles/scaling-laws-why-a-mouse-and-an-elephant-live-at-different-speeds/
7. Biewener, "Scaling body support in mammals: limb posture and muscle
   mechanics", *Science* 245:45–48 (1989) [abstract] —
   https://pubmed.ncbi.nlm.nih.gov/2740914/
8. Biewener, "Biomechanical consequences of scaling", *J. Exp. Biol.*
   208:1665–1676 (2005) [abstract] —
   https://pubmed.ncbi.nlm.nih.gov/15855398/
9. Biewener, "Biomechanics of mammalian terrestrial locomotion",
   *Science* 250:1097–1103 (1990) [via ResearchGate text] —
   https://www.researchgate.net/publication/20903571_Biomechanics_of_Mammalian_Terrestrial_Locomotion
10. Persad et al., "Specific tension of human muscle in vivo: a systematic
    review", *J. Appl. Physiol.* 137:945–962 (2024) [abstract + PMC full
    text excerpt] — https://pubmed.ncbi.nlm.nih.gov/39169839/ —
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11486478/
11. Muscle mechanics / bone strength textbook material [read] —
    https://basicmedicalkey.com/muscles-2/ —
    https://enersection.io/how-much-force-can-a-human-withstand
12. Miller & Clark, "Dynamic similarity and scaling for the design of
    dynamical legged robots", IROS 2015 [Crossref record] —
    https://doi.org/10.1109/iros.2015.7354189
13. Rodriguez & Hess, "Scaling of electric motor performance in theory and
    practice", *R. Soc. Open Sci.* 2026 [Crossref review records only] —
    https://doi.org/10.1098/rsos.252471
14. Dermitzakis et al., "Scaling laws in robotics", *Procedia Computer
    Science* 2011 [Crossref record] —
    https://doi.org/10.1016/j.procs.2011.09.038
15. Kott et al., "From cockroaches to tanks…", *PLoS ONE* 16(4):e0249066
    (2021) [Crossref record] — https://doi.org/10.1371/journal.pone.0249066
16. Burden et al., "Why animals can outrun robots", *Science Robotics*
    9:eadi9754 (2024) [cited via 2603.22560] —
    https://www.science.org/doi/10.1126/scirobotics.adi9754
17. Labonte et al., *Nature Communications* 15:2181 (2024) [DOI
    unverified, see G9] — https://www.nature.com/articles/s41467-024-46269-w
18. Hirt et al., *Nature Ecology & Evolution* 1:1116–1122 (2017) [DOI
    unverified, see G9] — https://www.nature.com/articles/s41559-017-0241-4
19. Ai et al., "Towards Embodiment Scaling Laws in Robot Locomotion",
    arXiv:2505.05753 [abstract via API] — https://arxiv.org/abs/2505.05753
20. Wensing et al., "Proprioceptive Actuator Design in the MIT Cheetah",
    *IEEE Trans. Robotics* 2017 [DSpace record + MIT method page] —
    https://dspace.mit.edu/entities/publication/8b15bcc8-c288-43aa-b923-69ce3c13b818
    — https://biomimetics.mit.edu/research/1a9ba04b-d200-4743-b8fc-bf231f3231f0/
21. Bledt et al., "MIT Cheetah 3: Design and Control of a Robust, Dynamic
    Quadruped Robot", IROS 2018 [read — DSpace PDF text] —
    http://dspace.mit.edu/bitstream/handle/1721.1/126619/IROS.pdf
22. MIT News, Mini Cheetah (2019) [read] —
    https://news.mit.edu/index.php/2019/mit-mini-cheetah-first-four-legged-robot-to-backflip-0304
    — https://spectrum.ieee.org/mit-mini-cheetah-accelerate-research
23. Unitree H1/H1-2 product page [read] — https://www.unitree.com/h1/
24. Unitree G1, RobotShop listings [read] —
    https://www.robotshop.com/products/unitree-g1-humanoid-robot-us —
    https://www.robotshop.com/products/unitree-g1-edu-ultimate-h-humanoid-robot-us
25. Boston Dynamics Atlas spec sheet, rev. 10/15/2026 [read — PDF in full]
    — https://bostondynamics.com/wp-content/uploads/2026/01/atlas-spec-sheet.pdf
26. Figure 02 specs [secondary] —
    https://www.chipsilicon.com/humanoid/figure-02-humanoid-robot —
    https://specslib.com/en/humanoids/
27. Tesla Optimus specs [secondary compilations] —
    https://aihumanlove.com/tools/robots/optimus/specs.html —
    https://optimusk.blog/blog/tesla-optimus-hardware-specs/
28. Agility Digit 4 [read] —
    https://www.humanrobots.si/robots/agility-robotics-digit-4/ —
    https://www.robotsusa.com/Agility-Digit.htm —
    https://biorobot.ai/en/robot/agility-digit
29. AIST HRP-5P [read] — http://aiwiki.ai/wiki/list_of_humanoid_robots —
    https://robottoday.com/suppliers-discovery/aist
30. Honda ASIMO [read] — https://ui44.com/categories/research —
    http://aiwiki.ai/wiki/list_of_humanoid_robots
31. Berkeley Humanoid Lite, arXiv:2504.17249 [digest + university news] —
    https://peasant98.github.io/digest/2504.17249/ —
    https://engineering.berkeley.edu/news/2025/11/building-bots-on-a-budget/
32. Berkeley Humanoid (full), arXiv:2407.21781 [secondary catalogue] —
    https://merarobotics.com/en-us/humanoids/berkeley-humanoid/
33. CubeMars actuator pages [read] —
    https://www.cubemars.com/goods-1148-AK109V20KV100.html —
    https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html —
    https://www.cubemars.com/product/aka10-9-kv60-robotic-actuator.html —
    https://www.cubemars.com/goods-1173-AKE608.html
34. M107 / torque-density reviews [read] —
    https://www.mdpi.com/2079-9292/15/17/3834/pdf —
    https://humanoid.guide/torque-density-humanoid-actuators/
35. Atlas torque-density claim [secondary, unverified] —
    https://www.chipsilicon.com/humanoid/atlas-humanoid-robot
36. Digit battery claim [secondary, contradicted] —
    https://www.chipsilicon.com/humanoid/digit-humanoid-robot
37. Samsung INR21700-50S datasheet (V1.0, 2021-04-19) [read via reseller
    spec plates quoting the datasheet] —
    https://cellsaviors.com/cell-database/samsung-inr21700-50s —
    https://www.18650batterystore.com/products/samsung-50s-21700-5000mah-25a-battery
38. Natural/forced convection coefficient ranges [read] —
    https://cfdland.com/natural-convection-understanding-heat-transfer-in-fluid-systems/
    — https://globalcalc.net/c/us/heat-transfer-coefficient-calculator/
39. Euler's critical load [read] —
    https://en.wikipedia.org/wiki/Euler%27s_critical_load —
    https://www.hsmuniversity.org/us/course/pet-240-mechanics-of-solids/lesson-12-columns-and-buckling
40. Repo docs re-read for this doc (local files, no URL):
    `docs/body-plan-research-map.md` §3, `docs/skeleton-materials-comparison.md`
    (femur EI 1,194 N·m², equal-stiffness masses, cortical-bone and metal
    table), `docs/knee-extensor-problem.md` (200 Nm / 4,348 N at 46 mm;
    DMSP-40; hydraulic 474 Nm; DEA 87 N; HASEL 172 stacks),
    `docs/tcp-deep-dive.md` (198 mm² / 81 g; 18.5 kJ per extension),
    `docs/power-thermal-budget.md` (Du Bois 1.9 m²; 222 W bare / 101 W at
    1 clo; ~104 W passive rejection at 30 °C; 180 Wh/kg pack; 2.35 kWh /
    13.06 kg for the 8 h day), `docs/joint-design-survey.md` (no open
    200 Nm bearing joint; housing/preload as the unpublished craft),
    `docs/research-queue.md` (backlog item and log).

**Source count:** 40 entries; the anchor paper read in full; 12 humanoid /
quadruped platforms with primary or near-primary specs; 4 actuator
datasheet pages read; Atlas spec-sheet PDF read in full. Two papers
were verified only through Crossref records, and four more only through the
anchor paper's reference list — all flagged in §9.
