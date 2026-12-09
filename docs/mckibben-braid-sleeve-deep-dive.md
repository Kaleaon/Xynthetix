# The braided sleeve at the heart of a McKibben muscle

**Date:** 2026-12-09 (Wed — braiding & woven tissue rotation)
**Status:** research note, sourced. Builds on
[braid-geometry-validation.md](braid-geometry-validation.md) (the
simulator's geometry relations, checked against published formulas),
[yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md)
(fibre properties and buying order), and
[knee-extensor-problem.md](knee-extensor-problem.md) (the demand:
~4,348 N tendon force, ~96 mm excursion at a 100 kg knee, and the
finding that one Festo DMSP-40 delivers 6,000 N with the only proven
soft lifetime). It does not repeat them. Where this note disagrees
with the knee doc, it says so explicitly: the knee doc's "one DMSP-40
= 276 Nm" is the zero-contraction headline, and §2 below shows the
mid-stroke figure is 167 Nm.

**Question:** what does the braided sleeve itself do — and cost — in
a McKibben / pneumatic artificial muscle? The sleeve is the only
structural element: it converts radial pressure into axial pull, it
carries the entire load, and it is where the ideal model, the
friction, the wear, and most of the failure modes live. The bladder
is a seal; the fittings are terminations; the braid is the muscle.

**Conventions used throughout.** Braid angle θ is measured from the
muscle's long axis, as in Chou & Hannaford and in the repo simulator
— except where a source is quoted as measuring it from the
circumferential direction, which is flagged in place (§4.1). "Rest"
means the unloaded, unpressurised state. Numbers marked *[computed]*
are arithmetic from cited figures, not measurements; the arithmetic
is shown so it can be re-done. Pressures are gauge unless stated.

## Headline findings

1. **Festo's headline forces imply a ~25° rest braid angle, and an
   independent paper confirms it.** Inverting the Chou & Hannaford
   model against the DMSP-40's 6,000 N and the DMSP-20's 1,500 N at
   6 bar gives θ₀ = 25.29° for both *[computed]*; a 2026
   characterisation of the DMSP-20 tabulates its braid angle as
   25° [5]. The DMSP-10's 630 N implies 20.46° and the DMSP-5's
   140 N implies 21.5° *[computed]*.
2. **The headline force is not the working force.** The ideal model
   says a DMSP-40 falls from 6,000 N at rest to 3,626 N at 12.5%
   contraction and 1,568 N at 25% *[computed]*. At the knee's
   mid-stroke a single DMSP-40 gives 167 Nm, not 276 Nm — a
   knee-scale McKibben needs a 43.8 mm muscle, or two DMSP-40s,
   to hold 4,348 N at mid-stroke at 6 bar *[computed]*.
3. **The ideal model over-predicts real force by far more than the
   textbook corrections suggest.** Wall thickness costs ~8–9% [2];
   braid stretch costs up to 70% of force with a low-stiffness
   braid [4]; a 2002 bench test of a DMSP-10 measured 235 N
   blocked force against 630 N theoretical — 37% of ideal — and
   zero force below ~3 bar [14]. Festo's own sizing tool
   over-predicted a DMSP-10 by 42% at short rest length [6].
4. **Fibre tension is small, calculable, and checkable.** The
   published tension relation, applied to a 22.2 mm Kevlar-braid
   muscle's own geometry, predicts 37 N per thread against 38 N
   measured [4] *[computed]*. At 48 carriers a DMSP-40 puts
   ~156 N on each fibre at rest, falling to ~117 N at 25%
   contraction *[computed]* — a safety factor of ~4 against a
   1760 dtex Dyneema SK78 thread, and an impossible load for a
   PET sleeve at that carrier count (§4.3).
5. **Festo's own construction sidesteps the friction problem the
   literature measures.** Its membrane embeds up to 240 aramid
   fibres in the rubber wall so the fibres never touch each other
   [12]; the academic literature's hysteresis is dominated by
   strand-on-strand Coulomb friction [1, 2, 3]. A sleeved muscle
   and an embedded-fibre muscle are different friction systems
   and should not be modelled as the same thing.
6. **The bladder, not the braid, is what dies first — by a large
   margin.** Fatigue testing puts latex bladders at 24× the life
   of silicone at large contraction [13]; the only published
   cycle lives above 10⁶ are a latex/embedded-fibre commercial
   muscle and a thin McKibben at low pressure [9]. No published
   study compares sleeved vs unsleeved cycle life (G9).
7. **Round yarn leaves the bladder mostly uncovered.** A 48-carrier
   sleeve of 0.48 mm round SK78 yarn on a 40 mm muscle covers
   ~19% of the surface *[computed]*. Reaching 90% cover needs
   3.2 mm flat tape at 48 carriers, or 96–144 carriers of
   narrower tape (§9.3). Cover *falls* as the muscle contracts,
   so herniation risk peaks at full contraction, not at rest.
8. **The DIY state of the art is a bought sleeve, not a braided
   one.** The best-documented open build (LT-PAM, 2026) buys a
   polyester braided sleeve off the shelf, heat-seals it, and
   crimps it — $5, rupture 600–800 N, >9,000 cycles [9]. No
   published paper describes braiding a McKibben sleeve on a
   maypole machine (G10); the repo's own maypole survey found no
   openly licensed complete desktop braider
   [maypole-braider-prior-art.md](maypole-braider-prior-art.md).

---

## 1. Anatomy and history in brief

A McKibben muscle has three parts: an elastomeric bladder (the
pressure seal), a braided sleeve (the structure), and two end
fittings (the terminations) [8]. Pressurised, the bladder tries to
expand in all directions; the sleeve's inextensible fibres constrain
it to a pantograph motion — diameter grows, length shrinks — and the
axial component of the fibre tension is the muscle's pull [1, 2].

The device is older than the robotics literature around it. J. L.
McKibben, a physician, built the first ones in the 1950s as
orthotics for his polio-paralysed daughter; Richard Gaylord
invented the same geometry in 1955 and patented it in 1958 (US
Patent 2,844,126, assigned to the Clevite Corporation); H. F.
Schulte characterised it in 1961 (NAS–NRC Publication 874); it was
commercialised by Bridgestone as the "Rubbertuator" in the 1980s,
then by Shadow Robot (2001) and Festo (2001) [14, 2]. Tondu's 2012
review is the standard history and model survey [2]; Chou &
Hannaford 1996 is the standard measurement and modelling paper [1].

Two construction families matter for everything that follows, and
they are easy to confuse because both are sold as "braided":

- **Separate sleeve.** A bladder inside a braided tube, the tube
  made on a braiding machine (or bought as braided sleeving) and
  clamped or crimped at the ends. This is the LT-PAM [9], the
  Fang et al. thin PAMs [8], the Maryland test muscle [4], and
  every DIY build. Strand-on-strand friction is present and
  dominates the hysteresis [1, 2, 3].
- **Embedded fibres.** The fibres are laid into the rubber wall
  itself during manufacture, so they never touch each other [12].
  This is Festo's DMSP/MAS construction: up to 240 aramid fibres
  per muscle, 0.1–0.3 mm diameter, in a 2 mm wall (the smallest
  model has ~60 fibres in a 1 mm wall), arranged in a
  diamond-shaped structure [12]. There is no separate sleeve to
  slip, walk, or abrade against the bladder — and no
  strand-on-strand friction to pay for. The cost is that the
  muscle cannot be re-sleeved, re-braided, or repaired; the braid
  angle and fibre count are whatever Festo chose.

Any number quoted for "a McKibben muscle" without saying which
family it belongs to is suspect on friction, hysteresis, and
lifetime. This note keeps the two apart.

## 2. The classic braid-angle model

### 2.1 The model

Chou & Hannaford's model [1] — the Gaylord/Schulte model in modern
form — treats the braid as inextensible threads of fixed length `b`,
each making `n` turns about the muscle, on a zero-wall-thickness
cylinder. With θ the braid angle from the axis:

```
L = b · cos θ          D = b · sin θ / (n · π)
```

Virtual work on the enclosed volume gives the axial force (their
equation, with P′ the gauge pressure):

```
F = P′ · b² · (3cos²θ − 1) / (4πn²)
```

It is often more useful in the rest-diameter form. Let D₀ be the
diameter at θ = 90° (so D₀ = b/(nπ) — *not* the rest diameter),
A_rest the rest cross-section, θ₀ the rest braid angle, and ε the
contraction (ε = 1 − L/L₀). Then:

```
F(ε) = P′ · A_rest · [ 3(1−ε)²/tan²θ₀ − 1/sin²θ₀ ]
D(ε) = D_rest · sin θ / sin θ₀ ,   cos θ = (1−ε)·cos θ₀
```

Force is zero when 3cos²θ = 1, i.e. at the neutral or "magic"
angle θ_c = arctan √2 ≈ **54.74°**. Below it the muscle contracts
and pulls; above it the same geometry pushes — it becomes an
extensor. The maximum *kinematic* contraction follows directly:

```
ε_max = 1 − cos θ_c / cos θ₀ = 1 − 0.5774 / cos θ₀
```

The model assumes: inextensible fibres, zero bladder thickness and
stiffness, a perfect cylinder (no end cones), no friction, and
quasi-static loading. Every one of those assumptions fails in a
real muscle, in a direction and magnitude §3 quantifies. The
validation doc already verified the simulator implements this model
exactly
([braid-geometry-validation.md](braid-geometry-validation.md) §4.4);
what follows is what the model *says* about real muscles, and
where measurement contradicts it.

### 2.2 Worked numbers: the whole Festo range implies its own braid angle

Festo publishes theoretical force at 6 bar for four sizes: 140 /
630 / 1,500 / 6,000 N for Ø5 / 10 / 20 / 40 mm [9, 10]. Inverting
the rest-force equation against those headlines gives the rest
braid angle each size must have been designed around *[computed]*:

| Muscle | D_rest | F₀ at 6 bar | Implied θ₀ | F at 12.5% | F at 25% | ε_max (kinematic) |
|---|---|---|---|---|---|---|
| DMSP-5 | 5 mm | 140 N | 21.50° | 87 N | 40 N | 37.9% |
| DMSP-10 | 10 mm | 630 N | 20.46° | 392 N | 186 N | 38.4% |
| DMSP-20 | 20 mm | 1,500 N | 25.29° | 906 N | 392 N | 36.1% |
| DMSP-40 | 40 mm | 6,000 N | 25.29° | 3,626 N | 1,568 N | 36.1% |

Two things stand out. First, the 20 mm and 40 mm sizes share
θ₀ = 25.29° exactly (their forces scale precisely with D², as the
model requires) — and a 2026 characterisation of the DMSP-20
independently tabulates its braid angle as **25°** [5]. The
headline forces and the measured angle agree: Festo builds the
larger sizes at a 25° rest angle. Second, the 5 mm and 10 mm sizes
imply lower angles (~20–21.5°) — smaller muscles are built
flatter, which is consistent with Davis & Caldwell's finding that
fewer strands drive the minimum braid angle down (§4.2) [3], though
no source states Festo's small-size angles directly. A 2021
review [19] notes the same direction from the other side:
blocked force falls with increasing initial braid angle up to
the critical 54.44°.

The practical consequence is in the last three columns. Festo
rates the 10/20/40 mm sizes at 25% maximum contraction [10, 11]
(the 5 mm size is rated to 20% [9], so its 25% column above is
shown for comparison only), but the force at 25% is only ~26%
of the headline (1,568/6,000 for the DMSP-40), and the
kinematic ceiling is 36–38% — the 25% rating stops well short
of it, because force is already small there and the bladder
and end effects (§3) bite first.

### 2.3 The DMSP-40 force curve, worked in full

For the DMSP-40 at 6 bar, θ₀ = 25.29° *[computed]*:

| Contraction ε | θ | Force (N) | Diameter (mm) | Force as % of F₀ |
|---|---|---|---|---|
| 0% (blocked) | 25.29° | 6,000 | 40.0 | 100% |
| 5% | 30.80° | 5,012 | 47.9 | 84% |
| 10% | 35.54° | 4,075 | 54.4 | 68% |
| 12.5% (mid-stroke) | 37.71° | 3,626 | 57.3 | 60% |
| 15% | 39.78° | 3,189 | 59.9 | 53% |
| 20% | 43.67° | 2,353 | 64.7 | 39% |
| 25% (Festo max) | 47.30° | 1,568 | 68.8 | 26% |
| 30% | 50.74° | 833 | 72.5 | 14% |
| 36.1% (force = 0) | 54.74° | 0 | 76.4 | 0% |

Read the diameter column against the datasheet: Festo states the
DMSP-40 grows to **80 mm** diameter at maximum contraction [10].
The inextensible model says 76.4 mm at the force-zero point and
68.8 mm at the rated 25%. The measured 80 mm exceeds the model's
absolute ceiling by ~5% — the braid stretches, the bladder bulges
past the braid, or both (§3.2, §3.3). Either way the ideal geometry
does not contain the real muscle at full contraction, and a housing
designed to the model's 69–76 mm would foul a real DMSP-40.

### 2.4 Cross-checks from independent builds

- **LT-PAM (open build, 2026).** The bought polyester sleeve's
  initial fibre angle was measured at θ₀ ≈ 32° in the unloaded,
  unpressurised state, giving a kinematic ceiling of
  ε_max ≈ 32% *[computed: 1 − cos 54.74°/cos 32° = 0.319]*; the
  paper states the same ~32% [9]. Measured no-load contraction
  was ~25%, saturating near θ ≈ 50° — not because of the braid
  geometry, but because the silicone bladder's wall bunches and
  self-contacts first [9]. The braid is not always the limit;
  here the bladder is.
- **Shadow Air Muscle (secondary sources only).** Shadow's own
  material, as reported in the trade press, claims contraction
  of up to 40% at 0–5 bar (never above 6 bar, ≤3 bar unloaded),
  sizes 6 / 20 / 30 mm, smallest 10 g with 7 kg maximum pull
  [21]. A 40% kinematic ceiling implies θ₀ ≈ 15.8° *[computed]* —
  a much flatter braid than Festo's 25° or the LT-PAM's 32°. No
  primary Shadow datasheet was locatable, so treat the 40% and
  the inferred angle as secondary-source figures, not
  measurements (G11).
- **Fang et al. thin PAMs (2023).** A 16-carrier vertical braider
  held the braid angle at ~20° for all samples, on the stated
  basis that 18–30° gives maximum actuation performance [8].
  Tondu's design range is likewise 20–30° initial braid angle
  [2]. The field converges on the low-20s for force muscles and
  the low-30s for bought sleeving — nobody builds a force muscle
  at 45°, despite the validation doc's 45° example being a
  convenient round number.

### 2.5 What the angle buys and costs

Lower θ₀ means more force at rest (the bracket
3/tan²θ₀ − 1/sin²θ₀ grows steeply as θ₀ falls) and more kinematic
contraction — but a longer, thinner muscle for the same fibre
length, and a braid closer to axial, where small angle errors
cost more force. Higher θ₀ means less force, less contraction,
and a fatter muscle. The trade is visible in the Festo table:
the DMSP-10 at θ₀ ≈ 20.5° gets 630 N from a 10 mm bore (a
bracket of 13.4× the pressure-area product), while the DMSP-40
at 25.3° gets a bracket of 8.0×. The angle is the cheapest
force multiplier in the design — and the one most often left
unstated in papers that report only diameter and pressure.

---

## 3. Where the ideal model breaks

The ideal model is a useful sizing tool and a poor prediction
tool. The departures below are each measured, and their
magnitudes are large enough that a design budgeted on the ideal
curve will be wrong by a factor, not a percentage.

### 3.1 Bladder wall thickness and stiffness (~8–9% of max force)

Tondu's review [2] works the finite-wall-thickness correction
through: for a wall-thickness ratio h₀ = t₀/r₀ = 0.01, the real
max force falls ~9% below ideal at α₀ = 20° and ~8% at α₀ = 30°.
The curves converge from ~15% contraction, and the maximum
contraction is nearly unchanged — wall thickness does *not*
explain why real muscles stop short of the kinematic ceiling.
It also sets a minimum working pressure: ~1 bar for soft (45
IRHD) natural rubber at α₀ = 20°, ~2.5 bar for harder (65 IRHD)
synthetic rubber, up to ~4 bar at h₀ = 0.15 with 65 IRHD rubber
[2]. Below that pressure the muscle does nothing at all — the
bladder's own stiffness eats the pressure before any force
reaches the load. The 2002 DMSP-10 bench test (§3.5) shows the
same dead-band in practice: no measurable force below ~3 bar
[14].

### 3.2 Braid elasticity: the assumption that costs up to 70%

The "inextensible braid" assumption is the model's load-bearing
fiction, and a 2022 University of Maryland study finally
measured what it costs [4]. On a 22.2 mm latex-bladder muscle
with a 144-thread Kevlar-49 sleeve, photogrammetry showed the
diameter growing 1.1 mm from 0 to 689 kPa at fixed rest length
— braid stretch up to 1.3 mm (0.5%) on a 251 mm thread, maximum
braid strain 0.0052. The consequences, computed by re-solving
the geometry with the stretched thread length: models using the
inelastic assumption **underestimate diameter by up to 30% and
overestimate actuation force by up to 70%**, worst with
low-stiffness braids [4]. The Kevlar thread's own modulus was
117 GPa measured (112 GPa cited); the in-situ braid modulus
inferred from the muscle was 80 GPa overall and 107 GPa on the
high-pressure fit — the low-strain region is nonlinear because
the fibres first straighten and uncrimp before they carry load
[4]. Two consequences for Xynthetix: (a) a stiff braid is not a
luxury, it is what keeps the model honest — §5; (b) the first
~0.5% of braid strain is nearly free (uncrimping), so a sleeve
braided slack will consume stroke before it carries force.

### 3.3 End effects and the non-cylindrical shape

The model assumes a perfect cylinder. A real muscle has conical
end regions where the braid meets the fittings, and the cone
angle changes with contraction. Tondu [2] notes the end-region
conical deformation is itself strand-on-strand sliding, not a
separate hysteresis source — but it is a real geometric
departure, and it is length-dependent: short muscles have
proportionally more cone and less cylinder. That is the
mechanism behind the strongest model failure in this note: Bolen
et al. (2026) [6] found Festo's own sizing tool over-predicts
force increasingly at short rest lengths — at l_rest = 112 mm
on a Ø10 muscle, the tool said 498.6 N against 350.9 N
measured (**42.1% error**), while their refit model managed
335.3 N (4.5% error) over 537 data points. Their fitted
asymptotes for long muscles are 470 N (Ø10) and 1,460 N (Ø20),
against the Festo tool's 490 N and 1,570 N [6]. Kothera et al.
(2009) [16] reached the same conclusion from the other
direction, characterising 4/6/8 in. muscles at 1/8–3/8 in.
diameters and 10–60 psi and finding that existing models
predict static behaviour with varying accuracy, which motivated
model improvements for elastic energy storage, noncylindrical
shape, and variable thickness — the same three corrections
§3.1–§3.3 quantify. A newer
volume-accurate model (AVBDL, 2025) [7] puts numbers on the
general problem: existing virtual-work models carry 20–68%
normalised RMS error, and the bladder's radial-deformation loss
is the largest missing term; their model reaches 6.7–16.4%,
validated on four muscle types including a DMSP-20 (Ø20 ×
200 mm, 1–6 bar, 0–30 mm contraction) [7]. Short muscles are
worse than long ones; the knee muscle (§9) at 384 mm is long
enough that end effects should be a correction, not a veto —
but that is an inference, not a measurement (G5).

### 3.4 Friction: Coulomb, pressure-dependent, and large

Hysteresis in a McKibben is dominated by dry (Coulomb) friction
between strands, not by viscosity and not by the bladder.
Chou & Hannaford [1] measured a hysteresis loop 0.2–0.5 cm wide
and 5–10 N tall on a 14 cm nylon-shell muscle, found the loop
width almost unchanged from 1 Hz to 10 Hz (velocity-insensitive),
and modelled friction as a constant ±2.5 N offset (added in
contraction, subtracted in extension). Viscous friction was
immeasurable. Tondu [2] gives the mechanism: strands stick to
the rubber tube (high static rubber friction) and slip only on
each other, so the loss is strand-on-strand contact, with a
Hertz-contact model |F_friction| = f_s·S_contact·P/S_scale and
S_scale ≈ 13 at 400 kPa in Tondu & Lopez's data. Because the
contact area itself grows with pressure (Hertz: S_scale ∝ P^⅓),
friction grows as ~P^0.7, not ∝ P — confirmed by
hysteresis-width ratios of 1.7, 2.3, 2.6 and 3.0 at 2/3/4/5 bar
against 1 bar, where a linear law would give 2/3/4/5 [2].
Davis & Caldwell [3] measured the same structure with
f_s = 0.15–0.25 for nylon-on-nylon and S_scale = 20 at 200 kPa
and 16 at 300 kPa experimentally (Hertz-calculated 18.1 and
15.8, within 10%), and found the hysteresis-loop width constant
across motion ranges at fixed pressure. No published figure
states friction as a single "X% of force" — the honest summary
is that friction is a pressure-dependent Coulomb offset of
order several newtons on a ~100 N muscle and tens of newtons
on a kN muscle, and it is the reason force–length curves are
loops, not lines (G8).

### 3.5 Case study: a DMSP-10 measured against its own headline

Lightner & Lincoln (2002) [14] bench-tested a 10 mm × 200 mm
Festo fluidic muscle against a load cell at fixed length
(blocked force) from 0 to 6 bar. At 6 bar it delivered
**234.93 N** — against 630 N theoretical, **37% of ideal**.
And it delivered nothing at all below 3 bar (14.3 N at 3 bar,
49.9 N at 3.5 bar, 86.1 N at 4 bar, 123.8 N at 4.5 bar,
160.2 N at 5 bar, 198.9 N at 5.5 bar). Two cautions: this is a
2002-generation Festo MAS, not a current DMSP, and a blocked
test at fixed length is the harshest comparison for a model
that assumes a free cylinder. But the direction and size are
consistent with every other correction in this section: the
ideal curve is an upper bound, and a small muscle at rest
length realises barely more than a third of it. Any Xynthetix
sleeve budget that uses 630 N for a DMSP-10-class muscle
without a measured derating is wrong by ~2.7×. The knee doc's
use of the DMSP-40 headline should be read with the same
discount in mind until a DMSP-40 is measured the same way (G1).

---

## 4. Fibre load sharing

### 4.1 The tension in one fibre

The axial force balance on a muscle, including the pressure
force on the end fittings and the bladder's own axial stress,
gives the tension in each braid thread [4, eq. 4]. In the
axis-convention used in this note (θ from the muscle's long
axis; the Maryland paper measures its angle from the
circumferential direction, so its sin θ is this note's cos θ —
the convention trap the validation doc warned about):

```
T = ( F_act + P · π · R² − σ_z · V_bld / L ) / ( N · cos θ )
```

`F_act` is the actuation force, `P·π·R²` the pressure force on
the end cross-section, the σ_z term the bladder's axial-stress
contribution (negligible at rest length), `N` the thread count,
θ the braid angle from the axis. The pressure term is not a
correction: at rest it is ~11% of the numerator for a DMSP-40
(754 N of 6,754 N) and it grows with contraction as the muscle
fattens (§4.3). Dropping it understates fibre tension by that
much. Note also what the formula says about sharing: tension is
shared equally *only if* every thread carries the same load —
true for a uniform machine braid, false near the end cones, at a
splice, or where one thread is slack from uncrimping (§3.2).

### 4.2 The formula checks out against measurement

The Maryland muscle [4]: 22.2 mm diameter, 236 mm long, latex
bladder, 144 Kevlar-49 threads, thread length B₀ = 251 mm,
1.09 turns per thread, tested 69–689 kPa. From its own geometry
(θ_axis = arccos(236/251) = 19.91°, Gaylord diameter
D₀ = 251/(1.09π) = 73.3 mm), the Gaylord force at 689 kPa is
4,803 N *[computed]*, and the tension formula gives
T = (4,803 + 267)/(144 × cos 19.91°) = **37.4 N** per thread
*[computed]*. The paper's measured value, from its force and
photogrammetry data, is **38 N** [4]. Agreement within 2% —
with the caveat that the paper's own geometry does not quite
close (the triangle diameter from B₀ and N is 24.96 mm against
22.2 mm measured, because of crimp, end cones, and bladder
wall), and using the measured 22.2 mm diameter instead gives
30.0 N *[computed]*. So the tension relation is verified, and
its input-geometry uncertainty is ±20% on a real muscle. The
38 N is 14% of the thread's 264 N cited breaking strength [4]
— a large margin at 689 kPa, which is why braid breakage is
rare in well-built muscles and the bladder fails first (§8).

Davis & Caldwell [3] give the design-side version of the same
physics: a minimum strand count from a hoop-stress analysis,
N_min = P·D₀²·π·cosθ·sinθ/(2·σ·A_strand), which for nylon
(UTS 75 MPa) at 500 kPa on their braid is **97 strands**.
Halving their strand count from 240 to 120 drove the minimum
braid angle from 19.0° to 9.6°, raised stroke ~7% and peak
force 16% — but the maximum inter-strand gap area grew from
0.22 mm² to 2.84 mm² [3], which is the herniation trade (§6.1).
Fewer, thicker strands buy force and stroke and sell bladder
safety.

### 4.3 Worked tensions: DMSP-40 and the knee sleeve

DMSP-40 at 6 bar, tension per fibre *[computed]* from §4.1
(bladder term neglected):

| Contraction | F (N) | T at N=48 | T at N=144 | T at N=240 |
|---|---|---|---|---|
| 0% | 6,000 | 155.6 N | 51.9 N | 31.1 N |
| 5% | 5,012 | 147.9 N | 49.3 N | 29.6 N |
| 12.5% | 3,626 | 136.2 N | 45.4 N | 27.2 N |
| 25% | 1,568 | 116.7 N | 38.9 N | 23.3 N |

Fibre tension is highest at rest and *falls* with contraction,
even though the muscle fattens: the falling actuation force
dominates the rising pressure-area term. The sizing case is
therefore the blocked/rest state, not full contraction.

Against the repo yarn shortlist
([yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md)):
a 1760 dtex Dyneema SK78 thread breaks at ~618 N, so at
N = 48 the safety factor at rest is 618/155.6 ≈ **4.0**
*[computed]* — comfortable, and the shortlist's 65–80% braid
derating is already generous against this. A 1670 dtex PET HT
thread breaks at ~109 N: at N = 48 it would be loaded to
143% of break at rest. A PET knee sleeve at 6 bar needs
N ≥ 138 carriers for a safety factor of 2 *[computed]*. PET
is a learning yarn; it is not a knee-sleeve yarn at any
carrier count a desktop maypole can reach (§7.4). Against
Festo's own numbers: up to 240 aramid fibres of 0.1–0.3 mm [12]
— at N = 240 the rest tension is 31 N, and a 0.2 mm aramid
fibre breaks at ~94 N (3.0 GPa × 0.0314 mm²) *[computed]*, a
safety factor of ~3; a 0.1 mm fibre would break at ~24 N,
below the 31 N load, so the DMSP-40's fibres must sit at the
thicker end of Festo's stated range — an inference, flagged
(G12).

### 4.4 Inextensible vs elastic fibres

The whole of §2 assumes the fibre length `b` never changes.
With elastic fibres it does, and the model must be solved with
`b` as a function of tension (§3.2). The practical rule from
Fang et al. [8] is: stiffer yarn gives higher blocking force
and higher free contraction, but the effect saturates above a
stiffness threshold — beyond it, more stiffness buys nothing,
because the bladder and the geometry are the limit. Below the
threshold, soft yarn is a tax on every stroke: its extension
stores elastic energy that never becomes axial work [8]. That
is the quantitative case for the shortlist's ranking (SK78 /
Vectran / aramid as load yarns, PET and nylon as learning and
compliant yarns) — and the reason a nylon sleeve, however nice
its abrasion and recovery, will always under-deliver force
against the same geometry. Elastic fibres also change the
failure story: a stretching braid grows in diameter (§3.2),
opens its gaps (§6.1), and walks more easily under cyclic load
(§8).

---

## 5. Sleeve materials in published builds

### 5.1 The nearest thing to a head-to-head

Fang et al. (2023) [8] is the closest the literature comes to
comparing sleeve yarns in the same muscle: seven yarns
(Dyneema, Spectra, nylon/polyamide, polyester; multifilament vs
braided-yarn vs monofilament structures) braided on a 16-carrier
machine over silicone bladders, tested at 100–450 kPa (thick
bladders) and 250–700 kPa (thin bladders). Findings: stiffer yarn
gives higher blocking force and free contraction, saturating
above a stiffness threshold; larger yarn diameter gives higher
blocking force below that threshold; braided yarn (rougher
surface) gives slightly *lower* free contraction than smooth
multifilament or monofilament of the same material — the
roughness tax on sliding; softer bladders give higher free
contraction but bulge through the braid pores and fail (§6.1).
The authors recommend inextensible, high-stiffness yarns
(aramid/Kevlar, UHMWPE/Dyneema/Spectra) with smooth surfaces
[8]. What the study does *not* do is compare PET vs nylon vs
aramid vs UHMWPE vs steel in one muscle with one bladder — no
such head-to-head exists in the literature found (G7). The
table below is therefore a synthesis across studies, not a
single experiment, and the "in a McKibben" column says where
each claim comes from.

| Fibre | Buys in a sleeve | Costs in a sleeve | Published McKibben evidence |
|---|---|---|---|
| PET (polyester) | Cheap, grips, holds a braid; forgiving on the machine | Weakest load yarn (~109 N/thread at 1670 dtex); 13–18% elongation stores energy | LT-PAM's bought sleeve is polyester [9]; no characterised PET-braid muscle found (G7) |
| Nylon 6,6 | Excellent abrasion; elastic recovery; compliant | Lowest modulus; creeps into shape; 3–5% moisture regain shifts dimensions | Chou & Hannaford's nylon shell is the classic friction measurement [1]; Davis's f_s = 0.15–0.25 is nylon-on-nylon [3] |
| UHMWPE (SK78 / Spectra) | Strongest per weight; ~618 N/thread at 1760 dtex; excellent flex fatigue | μ ≈ 0.05 fibre–fibre — knots slip, braids walk; melts 147 °C; creeps under sustained load | Fang's Dyneema/Spectra yarns: stiffest group, highest blocking force [8] |
| Aramid (Kevlar 49) | 3.0 GPa, 112 GPa; heat/cut resistant; the Festo fibre | Poor bending fatigue; fibrillates; sheds material into the braid track; poor abrasion unsheathed | Festo embedded fibre [12]; Maryland 144-thread Kevlar sleeve, E 117 GPa measured [4] |
| Vectran (LCP) | Lowest creep; excellent flex fatigue; <0.1% moisture; dimensionally stable | Speciality yarn; fewer suppliers; 75 GPa modulus below UHMWPE/aramid | No characterised McKibben build found (G7) |
| Stainless / metal wire | Stiffest braid; no creep; precise positioning | Heavy; no Hill-like force–velocity behaviour; fatigue at crossings unquantified | Tondu 2013: metal-wire sleeve tracks precisely but does not mimic muscle [18] |
| Rayon | High friction — mimics Hill's force–velocity curve | Weak; not a load yarn | Tondu 2013: rayon braid gives human-like hyperbolic tension–velocity [18] |
| Fibreglass | Very stiff; cheap | Brittle; breaks at crossings under cyclic flex | Chou & Hannaford's fibreglass shell test muscle [1] |

### 5.2 What the yarn shortlist adds

The shortlist
([yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md))
already gives the fibre-level numbers (tenacity, modulus,
elongation, creep, melt, moisture, Martindale abrasion) and the
buying order (PET → nylon → SK78 → Vectran → Kevlar only on a
named heat/cut need). This note adds the muscle-level
consequences: PET cannot carry a knee sleeve at any realistic
carrier count (§4.3); SK78's μ ≈ 0.05 is a *braid-stability*
problem, not just a knot problem — crossings can walk under
cyclic load (§8); aramid's fibrillation is a *track-contamination*
problem in a maypole machine, not just a strength problem; and
Vectran's dimensional stability is worth paying for exactly
where the sleeve carries sensors or must hold a calibration
(§10, E5). One correction to the shortlist's framing: its
"65–80% braid derating" for sleeve strength is a rope-industry
rule of thumb. The fibre-tension arithmetic of §4 gives a
sharper tool — compute T per thread at rest, compare with the
lot's measured break force, and the derating falls out of the
geometry instead of a handbook.

### 5.3 Festo's answer to the material question

Festo's embedded-aramid membrane [12] is best read as a
decision to *remove* the material trade-offs rather than solve
them: no strand-on-strand friction (fibres never touch), no
braid walk, no bladder abrasion from the sleeve, no cover
factor to manage — at the price of an unrepairable,
unadjustable muscle whose braid angle (25°) and fibre count
are fixed at purchase. For Xynthetix the lesson cuts both
ways: an embedded-fibre muscle is the right *product* shape
for a joint that must survive 10⁶ cycles, and the separate
sleeve is the right *research* shape, because it is the only
one whose angle, count, and yarn can be varied on the bench.
Do not benchmark a DIY sleeved muscle against a DMSP and call
the gap a materials problem; much of the gap is the
construction family (§1).

---

## 6. Bladder–sleeve interaction

### 6.1 Herniation: the gap is the failure

The bladder can only escape the muscle through the gaps
between yarns, so gap area is the herniation metric. Davis &
Caldwell [3] measured it directly: halving the strand count
240 → 120 grows the maximum inter-strand gap area from
0.22 mm² to 2.84 mm² — a 13× increase — and they note thinner
bladder material is more likely to rupture through the gap.
Fang et al. [8] photographed the failure: a soft bladder
bulges through the braid pores and fails destructively, and
high yarn–bladder friction stops the braid conforming to its
optimal configuration, forming non-uniform pores that localise
the bulge. Two design rules follow: cover factor is a safety
specification, not a cosmetic one (§9.3), and a soft bladder
needs a tight braid more than a stiff bladder does. The gap
also *grows* with contraction (§9.3), so the worst herniation
case is a soft bladder at full contraction under high pressure
— exactly the state a naive test reaches first.

### 6.2 Slip: what slides on what

Tondu [2] is explicit and it matters for modelling: strands
stick to the inner tube (high static rubber friction) and slip
only on each other. There is no strand–bladder slip to model,
and the end-region conical deformation is strand-on-strand
sliding. The practical consequences: lubricating the bladder
does not reduce the friction that matters (it is not the
sliding interface); roughening or smoothing the *yarn* does
(Fang: rougher braided yarn → lower free contraction [8]); and
a sleeve that is loose on the bladder at rest pays a dead-band
tax (§6.3) without gaining any friction benefit.

### 6.3 Dead-band: the pressure that does nothing

Two distinct dead-bands stack. The bladder's own stiffness
sets a minimum working pressure (§3.1: ~1–2.5 bar depending on
rubber hardness, up to ~4 bar for thick hard walls [2]). On
top of that, Fang et al. [8] show a yarn-to-bladder gap at rest
raises the dead-band pressure "dramatically": the muscle stays
inactive until the bladder expands into contact with the
sheath. A sleeve braided slack on its bladder is therefore a
muscle with a pressure threshold nobody budgeted — and the
threshold is invisible in the ideal model, which assumes
contact from zero pressure. The bench rule is simple: the
sleeve must be snug on the bladder at rest, and the snugness
must be measured (E1), not assumed from the braid schedule.

### 6.4 Bladder materials and lifetime

| Bladder | What it buys | What it costs | Lifetime evidence |
|---|---|---|---|
| Natural latex | Most compliant; longest fatigue life by far | Ages, oxidises; allergy issues in products; needs protection | Klute & Hannaford [13]: 24× silicone life at large contraction (table below) |
| Silicone | Stable, easy to source as tubing; LT-PAM's choice | Short fatigue life; bunches and self-contacts at high contraction | Klute & Hannaford [13]: 180 cycles at 25% contraction, 3.6 bar |
| Chloroprene (CR) | Festo's choice; oil/ozone resistant; −5…60 °C rated | Stiffer than latex/silicone; higher dead-band | Festo DMSP membrane [10, 11]; 10⁵–10⁷ strokes rated [9] |
| Polyurethane | Tough; castable as a matrix | Stiffer; creep | Capps 2014: casting a muscle in a cylindrical PU resin matrix increases life [20] |

Klute & Hannaford's fatigue study [13] is the only
sleeve/bladder lifetime dataset with both materials on the same
rig (14 experiments, 1 Hz, no load, ≤4 bar; failure is bladder
rupture by fatigue crack growth from an initial ~10 µm crack,
driven by hoop stress, crack perpendicular to the
circumferential axis):

| Contraction λ (L/L₀) | Pressure | Silicone cycles | Latex cycles | Latex ÷ silicone |
|---|---|---|---|---|
| 0.75 (25%) | 3.6 bar | 180 | 4,320 | 24× |
| 0.80 (20%) | 3.0 bar | 480 | 6,140 | 13× |
| 0.85 (15%) | 2.3 bar | 1,290 | 8,730 | 7× |
| 0.90 (10%) | 1.6 bar | 3,490 | 12,400 | 4× |
| 0.95 (5%) | 0.9 bar | 9,440 | 17,620 | <2× |

The latex advantage collapses as contraction shrinks — at 5%
contraction the materials are within 2×, at 25% they are 24×
apart. Lifetime is therefore a *stroke* specification, not a
material constant, and a muscle cycled at small contraction can
be built from either material while a muscle cycled at full
contraction effectively cannot be silicone. Two life-extension
findings from the same study: a nitrogen atmosphere roughly
doubles life, and maintaining a minimum strain between cycles
(never fully relaxing) gains "several orders of magnitude" by
Lake's earlier result [13]. Capps (2014) [20], at abstract
level, adds that thicker latex walls live longer and that
casting the muscle in a cylindrical polyurethane resin matrix
increases life, with larger resin diameter living longer — a
cheap life-extension route nobody in the repo has tested (E4).
A 2016 bladder-geometry study [17], also at abstract level,
finds actuator force and maximum contraction depend strongly
on both bladder prestrain and wall thickness, and that a
thick-walled bladder model is needed to explain prestrain
effects. No published study compares sleeved vs unsleeved
cycle life head-to-head (G9) — the closest evidence is that
Festo's embedded construction, which removes braid–bladder
friction, is the one with 10⁵–10⁷ rated strokes [9].

### 6.5 Hysteresis and cycle life, summarised

| Quantity | Value | Source |
|---|---|---|
| Hysteresis loop (14 cm nylon muscle) | 0.2–0.5 cm × 5–10 N; velocity-insensitive 1–10 Hz | [1] |
| Coulomb friction offset | ±2.5 N on that muscle | [1] |
| Friction scaling with pressure | ~P^0.7 (not ∝ P) | [2] |
| Nylon-on-nylon friction coefficient | f_s = 0.15–0.25 | [3] |
| Quasi-stationary efficiency | 0.29–0.49 (two cycle definitions) | [1] |
| McKibben efficiency (releasable energy ÷ gas energy) | 0.40 at 69 kPa → 0.93 at 345 kPa | [15] |
| Festo DMSP rated life | 10⁵–10⁷ strokes, condition-dependent | [9] |
| s-muscle thin McKibben | >10⁶ cycles at 0.3 MPa | [9] |
| LT-PAM | >9,000 cycles at 0–0.6 MPa, 200 N, no rupture/leakage | [9] |
| Latex bladder, 25% contraction, 3.6 bar | 4,320 cycles to rupture | [13] |
| Silicone bladder, same condition | 180 cycles to rupture | [13] |

The two efficiency rows measure different things — Chou &
Hannaford's includes a hypothetical compressor cycle, Liu &
Realmuto's is releasable mechanical energy over enclosed-gas
fluid energy — and the numbers are not comparable across
definitions. The literature's efficiency figures should never
be quoted without the definition attached (G8).

---

## 7. Manufacturing: how sleeves are actually made

### 7.1 Machine-braided sleeves

Fang et al. [8] give the cleanest published machine recipe: a
Steeger K80-16 vertical braiding machine with **16 yarn
carriers**; picks-per-inch (PPI) set by take-up speed at fixed
carrier speed sets the braid angle (higher PPI → larger angle);
~20° maintained for all samples; samples cut to 20 cm plus
3 cm allowance for end fittings; barbed + push-to-connect end
fittings, custom brass clamps, adhesive plus mechanical clamps.
The K80-16 is an industrial vertical braider, not a desktop
machine — and it is the *only* concrete carrier count attached
to a published McKibben sleeve build in this pass. No paper
describes braiding a McKibben sleeve on a maypole machine (G10).

### 7.2 The LT-PAM recipe: buy the sleeve, crimp the ends

The LT-PAM [9] is the build Xynthetix should copy first,
because it is fully dimensioned, openly licensed (CERN-OHL-P-2.0
hardware, CC BY 4.0 documentation), and characterised:

- Silicone tube, ID 8 / OD 10 mm; braided **polyester** sleeve
  (Denka Electron NFL-9, fray-resistant, bore matched to tube
  OD); two-ear metal crimp clamps at each end over sleeve, tube,
  and 3D-printed ABS end plug; SMC one-touch fittings.
- Cut the sleeve slightly longer than the tube; heat-seal cut
  ends with a lighter; slide the assembly in; crimp both ears
  at each end over the plug. The crimp geometry doubles as a
  hook for attachment. No adhesive in the load path (ABS cement
  optional, non-structural, seal-smoothing only).
- Leak-test 0.2–0.3 MPa underwater; ramp ≤0.1 MPa/s; never
  exceed 0.8 MPa. Cost ~USD 5 per 150 mm actuator.
- Result: rupture 600–800 N at 0.6 MPa (n = 5), working limit
  400 N (safety factor 1.5), >9,000 cycles at 0–0.6 MPa square
  wave, 4 s period, 200 N load, with stroke ~14 mm (ε ≈ 0.095)
  stable within <3% after ~100-cycle conditioning — though
  absolute displacements drifted +28%/+14% by cycle 9,000 [9].

The design point is the crimp: it carries the load, seals the
tube, and suppresses end-cap blowout and braid slippage without
adhesive, curing time, or operator skill. Other DIY recipes in
the literature are cruder — heat-straightened sleeve with
Kevlar-string knots, balloon + nylon sleeve + zip ties and hot
glue [22] — and none of them is characterised to LT-PAM's
standard.

### 7.3 End fittings across builds

| Fitting | Where | What it does well | Weakness |
|---|---|---|---|
| Pressed / swaged (Festo) | DMSP range [5, 10] | Permanent, compact, rated to 10⁷ strokes | Unrepairable; needs factory tooling |
| Clamping nut + simmer-ring seal | CPAM [5] | Serviceable; same sleeve as DMSP-20 in the comparison | Heavier; needs a threaded fitting body |
| Barbed + push-to-connect, brass clamps, adhesive + mechanical | Fang thin PAMs [8] | Lab-friendly; holds to 700 kPa on thin bladders | Adhesive in the load path; fiddly at small diameters |
| Two-ear metal crimp over 3D-printed plug | LT-PAM [9] | No adhesive; doubles as a hook; reproducible by hand | Crimp tool required; plug orientation matters |
| Gear clamps + crimp rings, looped ends | Shadow (secondary) [21] | Simple; field-serviceable | Reported as the weak seal and load limit (secondary source) |

No published pull-out force exists for any of these fittings
as a standalone number (G13) — the LT-PAM's 600–800 N rupture
figure is a *system* figure (sleeve + crimp + plug together),
and in that system the crimp was *not* the limiting site: all
five specimens degraded gradually through slow leakage, sleeve
thinning, or progressive clamp slippage, with no bursting, no
plug crushing, and no failure initiating at the crimp [9].

### 7.4 What a desktop maypole can and cannot produce

The repo's maypole survey
([maypole-braider-prior-art.md](maypole-braider-prior-art.md))
found five documented DIY builds and concluded the only
complete desktop design is paid / personal-use licensed, with
no openly licensed complete braider in existence. Against that
background, the sleeve requirements from this note are:

- **Carrier count.** Published McKibben sleeves use 16
  carriers (Fang) to 144 threads (Maryland) to ≤240 fibres
  (Festo). A 12–16 carrier desktop maypole can make a learning
  sleeve and a finger-scale muscle; it cannot make a knee sleeve
  at the carrier counts §4.3 and §9.3 require (48 for tension,
  96–144 for cover with narrow tape) unless each carrier
  carries multiple threads — which is how industrial braiders
  reach 144–240 ends, and which a desktop machine must be
  designed for from the start.
- **Angle control.** The braid angle is set by the ratio of
  carrier orbit speed to take-up speed
  ([braid-geometry-validation.md](braid-geometry-validation.md)
  P1; [carrier-schedule-design.md](carrier-schedule-design.md)
  §3). A maypole that cannot hold take-up steady cannot hold
  an angle, and §2.5 shows angle errors are force errors. The
  carrier-schedule design note's validation rules (V1–V10)
  exist for exactly this.
- **Braiding over a bladder vs over a mandrel.** Every
  published machine build braids over the bladder (or a mandrel
  of the bladder's diameter) with the braid snug from the
  start — a loose braid pays the dead-band tax of §6.3. A
  desktop build must braid onto the tube, not braid a tube and
  stuff a bladder into it afterwards.
- **Pre-tensioning.** Carrier tension sets the uncrimping
  take-up (§3.2) and the braid's stability under cyclic load.
  Pre-stretching the yarn before braiding is standard practice
  for UHMWPE (the shortlist's creep warning) and is unmeasured
  for its effect on McKibben force (G6).

---

## 8. Failure modes of the sleeve itself

| Failure mode | Mechanism | Published numbers | What to do about it |
|---|---|---|---|
| Bladder rupture by fatigue crack growth | Hoop-stress-driven crack from ~10 µm initial flaw, perpendicular to the circumferential axis; the most common failure [13] | 180–17,620 cycles depending on material and contraction (§6.4) [13] | Latex over silicone at large stroke; keep a minimum strain between cycles; thicker walls |
| Bladder herniation through the braid | Bladder bulges through inter-yarn gaps, then ruptures | Gap area 0.22 → 2.84 mm² when strands halved 240 → 120 [3]; soft bladder bulges through pores and fails destructively [8] | Cover factor is a safety spec (§9.3); tight braid for soft bladders; worst case is full contraction |
| Fibre breakage | Per-thread tension exceeds break force; uneven sharing overloads individual threads | N_min = 97 strands (nylon, 500 kPa) [3]; measured 38 N vs 264 N break on a Kevlar sleeve [4] | Size by §4.1 at rest, not at contraction; measure the lot's break force (§9.4) |
| Braid walk / slip | Crossings migrate under cyclic load; low-friction yarns worst | No published cycle count for walk in a muscle (G14); UHMWPE μ ≈ 0.05 fibre–fibre (shortlist) | Carrier tension; pre-stretch; mark crossings and photograph after cycling (E5) |
| End-fitting pull-out / braid slippage | Sleeve pulls out of the clamp or crimp under load | No standalone pull-out force published (G13); LT-PAM crimp was *not* the limiting site to 600–800 N [9] | Crimp over adhesive; test the fitting as a system (E6) |
| Abrasion wear | Yarn-on-yarn and yarn-on-bladder fretting; aramid fibrillation sheds material | No cycle-to-wear number for a McKibben sleeve (G14); aramid fibrillation documented in rope service (shortlist) | Smooth yarns; sheath aramid; inspect sleeve interior on teardown |
| Sleeve thinning / gradual degradation | Repeated cycling thins the sleeve and loosens clamps | LT-PAM: sleeve thinning and progressive clamp slippage after 9,000 cycles; stroke stable <3% but displacements drifted +28%/+14% [9] | Treat drift as a retirement signal; log displacement, not just stroke |
| Bladder bunching / self-contact | Thick bladder wall folds on itself before the braid reaches neutral angle | LT-PAM saturates near θ ≈ 50° instead of 54.7° [9] | Thinner bladder or larger braid angle budget; measure the saturation angle (E2) |

The LT-PAM's failure character deserves emphasis for anyone
building bodies: every specimen degraded *gradually* — slow
leakage, sleeve thinning, progressive clamp slippage — with
no bursting, and degradation announced itself by audible
hissing first [9]. A sleeved McKibben fails safe in the same
sense a tyre fails safe: it leaks before it bursts. That is
true of the LT-PAM's crimped construction at ≤0.8 MPa; it is
not a guarantee for a zip-tie build at 6 bar, and the
knee-scale muscle (§9) should be burst-tested behind a shield
before it is trusted near a body (E6).

---

## 9. Design rules and a worked knee sleeve

### 9.1 The demand, restated from the knee doc

[knee-extensor-problem.md](knee-extensor-problem.md): 200 Nm
reference peak, 46 mm patellar-tendon moment arm, **4,348 N**
tendon force, **96 mm** excursion, thigh-length direct drive.
At the McKibben's 25% usable strain the rest length is
96/0.25 = **384 mm** *[computed]* — it fits a thigh.

### 9.2 The force correction the knee doc is owed

The knee doc's "one DMSP-40 = 6,000 N → 276 Nm" is the
zero-contraction headline. At the knee's mid-stroke (12.5%
contraction) the ideal model gives **3,626 N → 167 Nm**
*[computed]*, and at 25% contraction 1,568 N → 72 Nm. The
muscle that holds 4,348 N at mid-stroke at 6 bar needs
D₀ = **43.8 mm** (rest force 7,195 N) *[computed]*; two
DMSP-40s in parallel give 7,252 N → 334 Nm at mid-stroke
*[computed]*. Either option must then be discounted by the
measured-model gap of §3.5 (a DMSP-10 realised 37% of ideal
in a blocked test) until a DMSP-40 is measured the same way
(G1). Budget the mid-stroke force, not the headline — the
knee doc already says this; §2.3 is the arithmetic behind it.

### 9.3 Worked sleeve spec (one 43.8 mm muscle, 6 bar)

| Parameter | Value | Basis |
|---|---|---|
| Rest diameter / length | 43.8 mm / 384 mm | §9.2 *[computed]* |
| Rest braid angle θ₀ | 25.3° | Festo 25° [5] (§2.2) |
| Braid angle at 25% contraction | 47.3° | §2.3 *[computed]* |
| Diameter at 25% contraction | 75.4 mm | §2.3 scaling *[computed]* |
| Force at 0 / 12.5 / 25% | 7,195 / 4,348 / 1,880 N | §2.1 *[computed]* |
| Work per full extension | ~424 J | Mean force × 96 mm *[computed]* |
| Air per extension (vented, single-acting) | ~9.0 L free air | V(25%) × 7 bar abs *[computed]* |
| Yarn | Dyneema SK78, 1760 dtex | Shortlist load yarn |
| Carriers / threads | 48 | §4.3 tension case |
| Fibre tension at rest / 25% | 187 / 140 N | §4.1 *[computed]* |
| Safety factor vs 618 N thread break | 3.3 at rest | *[computed]* |
| Sleeve yarn total | ~20.4 m, ~3.6 g | §9.3 note *[computed]* |
| Muscle mass (muscle only) | ~140 g | 340 g/m scaled by circumference *[computed, unverified]* |

Two numbers in that table should stop a designer. First, the
air: the muscle's volume grows from 579 cm³ at rest to
1,284 cm³ at 25% contraction *[computed]*, so a single-acting
cycle vents ~9.0 L of free air per extension — ~540 L/min at
1 Hz for one knee, before compressor inefficiency. The
compressor, not the muscle, is the knee's power budget, as the
knee doc already concludes. Second, the cover: 48 carriers of
0.48 mm round SK78 yarn on a 43.8 mm muscle covers only ~18%
of the surface at rest, falling to ~14% at 25% contraction
*[computed]*. Cover *falls* as the muscle contracts (diameter
grows ×1.72 while cos θ falls ×0.75), so the herniation risk
of §6.1 peaks exactly where the muscle works hardest.
Reaching 90% cover needs 3.5 mm flat tape at 48 carriers, or
96 carriers of 1.8 mm tape, or 144 carriers of 1.2 mm tape
*[computed]* — and the jamming check passes (D_min = 40 mm
at 47.3° against 75.4 mm actual *[computed]*). The round-yarn
cover model is conservative: real multifilament yarns flatten
and cover up to ~25% more than the round model predicts
(validation doc P6), so treat 90% as a design target with a
measured confirmation (E3), not a guarantee. The two-DMSP-40
alternative avoids the custom sleeve entirely — at the price
of two compressors' worth of air and two sets of fittings.

### 9.4 What to measure on the bench

Before any knee sleeve is trusted: rest braid angle from a
photograph (count picks over a known length); blocked force at
6 bar against the §2.3 curve; force at 12.5% and 25%
contraction on a rig, not from the datasheet; diameter at rest
and at full contraction (check the 80 mm lesson of §2.3);
dead-band pressure (the pressure at which force first
registers); hysteresis loop area at 6 bar; leak rate at 6 bar
over 10 minutes; cover factor from a photograph of the sleeve
against a backlight; and after 1,000 cycles, re-photograph the
crossings for walk (E5) and re-measure the rest length for
creep. Record the yarn lot, the measured single-thread break
force (five samples), and the measured yarn width flattened —
datasheet values are typical values, and §4.3 shows the
difference between 109 N and 618 N per thread is the
difference between a sleeve that holds and one that does not.

---

## 10. Gaps

- **G1 — No measured DMSP-40 force–contraction curve.** The
  knee's prime-mover case rests on a headline plus a model.
  The only blocked-force measurement in this note is a
  2002-generation DMSP-10 at 37% of ideal [14]. A current
  DMSP-40 on a rig (E2) is the single most valuable measurement
  in this document.
- **G2 — Festo construction unpublished.** Braid angle, carrier
  count, and yarn are published only for the DMSP-20 (25° [5]).
  The 5/10/40 mm angles in §2.2 are inferred from force
  headlines, not stated by Festo.
- **G3 — No sleeved-vs-unsleeved cycle-life comparison.** The
  lifetime literature compares bladder materials, not sleeve
  presence. Whether a sleeve helps or hurts bladder life is
  unmeasured.
- **G4 — No friction-as-percentage figure.** Friction is
  quantified as offsets, S_scale values, and loop areas, never
  as a single "% of force" (E5 would produce one for a stated
  geometry).
- **G5 — End effects vs length unquantified at knee scale.**
  Bolen et al. [6] show the error grows at short rest lengths;
  the 384 mm knee muscle is assumed long enough for end
  effects to be a correction, not a veto. Unmeasured.
- **G6 — Pre-tension / pre-stretch effect unmeasured.** Carrier
  tension and yarn pre-stretch are standard practice and
  unquantified for McKibben force, stroke, and walk.
- **G7 — No cross-material head-to-head.** No study compares
  PET vs nylon vs aramid vs UHMWPE vs steel in one muscle; no
  characterised PET-braid or Vectran-braid McKibben build was
  found.
- **G8 — Efficiency definitions inconsistent.** Compressor-cycle
  efficiency (0.29–0.49 [1]) and gas-energy efficiency (0.40–
  0.93 [15]) are different quantities; quoting either without
  its definition is meaningless.
- **G9 — Bladder bunching unmodelled.** The LT-PAM saturates
  near θ ≈ 50° because the silicone bladder bunches [9]; no
  model predicts the saturation angle from bladder dimensions.
- **G10 — No maypole-braided McKibben sleeve in the literature.**
  The only machine-braided sleeve build found uses an
  industrial vertical braider [8]. A desktop maypole sleeve is
  unproven.
- **G11 — Shadow numbers are secondary-only.** No primary
  Shadow datasheet was locatable; the 40% contraction and the
  inferred ~16° rest angle rest on trade-press summaries [21].
- **G12 — DMSP-40 fibre size inferred.** Festo states up to 240
  fibres of 0.1–0.3 mm [12]; the pairing of count to diameter
  per size is not published, and §4.3's consistency check rules
  out the thinnest fibres at the highest count.
- **G13 — No standalone end-fitting pull-out forces.** All
  fitting strength figures are system figures (LT-PAM 600–
  800 N [9]); the fitting alone is uncharacterised.
- **G14 — Braid walk and wear unquantified.** No published
  cycle count for crossing migration or abrasion wear in a
  McKibben sleeve, for any yarn.
- **G15 — Herniation threshold unmeasured.** Gap area vs
  bladder thickness vs pressure has no published failure
  envelope; the design rule (§9.3) is a cover target, not a
  tested limit.

## 11. Bench experiments (cheapest first)

- **E1 — Rest-angle and snugness survey (one afternoon, $0).**
  Photograph each sleeve on its bladder against a scale;
  measure θ₀ by counting picks over a known length; measure
  dead-band pressure (first force on a luggage scale). Closes
  G2 for Xynthetix's own sleeves and §6.3's snugness rule.
  Pass: measured θ₀ within 2° of the schedule; dead-band
  below 0.5 bar.
- **E2 — LT-PAM force curve vs the ideal model (one day,
  ~$10).** Build one LT-PAM [9]; measure blocked force and
  force at 12.5% and 25% contraction at 2, 4, and 6 bar on a
  luggage scale / load cell; record diameter at each point and
  the saturation angle. Closes G1 at small scale and G9 for a
  silicone bladder. Pass: the measured/modelled ratio is
  reported at all nine points, not just the headline.
- **E3 — Cover vs herniation (one day, ~$15).** Braid or buy
  sleeves at three cover levels (sparse / medium / 90% target)
  over the same silicone tube; pressurise in 0.5 bar steps to
  6 bar behind a shield; record bulge and herniation pressure
  and photograph the gaps. Closes G15 with a tested envelope.
  Pass: the 90% sleeve survives 6 bar at 25% contraction
  without visible bulge.
- **E4 — Bladder-life A/B (two weeks, ~$30).** Same sleeve,
  latex vs silicone bladders, 25% contraction at 1 Hz, cycles
  to first leak; plus one PU-resin-cast variant per Capps [20].
  Closes G3 in part and tests the cheapest life-extension
  claim in the literature. Pass: a cycle count with a stated
  failure mode, not a "still running" note.
- **E5 — Yarn A/B: force, hysteresis, walk (one week, ~$40).**
  PET vs SK78 vs Vectran sleeves, same geometry (16 carriers,
  ~20°); measure blocked force and hysteresis loop area at
  4 bar, then 1,000 cycles with crossings marked and
  photographed before/after. Closes G4, G7 in part, and G14.
  Pass: a friction-as-%-of-force figure for one stated
  geometry, and a walk distance in mm.
- **E6 — End-fitting pull-out and burst test (one day, ~$20,
  behind a shield).** LT-PAM crimp vs barbed+clamp vs zip-tie
  fittings, pulled to failure; then one knee-scale sleeve
  pressurised to burst behind a shield. Closes G13 and the
  safety case for §9. Pass: a pull-out force per fitting type
  and a burst pressure with a stated failure mode.

---

## Sources

All URLs below were opened and read for this note unless stated
otherwise. Figures marked *[computed]* are arithmetic from cited
figures, not measurements; the arithmetic is shown in the text.
Repo-internal documents are linked inline and are not listed here.

1. Chou, C. P. & Hannaford, B. (1996). *Measurement and modeling
   of McKibben pneumatic artificial muscles.* IEEE Trans. Robot.
   Autom. 12(1):90–102. PDF read in full.
   https://bdml.stanford.edu/twiki/pub/HSR/HumanSafeRobot/ChouHannaford96.pdf
2. Tondu, B. (2012). *Modelling of the McKibben artificial muscle:
   a review.* J. Intell. Mater. Syst. Struct. 23(3):225–253.
   DOI 10.1177/1045389X11435435. PDF read in full.
   https://scream.alogs.space/.media/93b6bb91e2193865067a10ca805772c90c8f0e35e94fe335119bc963a2e1810b.pdf
3. Davis, S. & Caldwell, D. G. (2006). *Braid effects on
   contractile range and friction modeling in pneumatic muscle
   actuators.* Int. J. Robot. Res. 25(4):359–369.
   DOI 10.1177/0278364906063227. PDF read in full (research pass).
   https://robotcub.org/misc/papers/06_Davis_Caldwell_IJRR.pdf
4. *Analysis of pneumatic artificial muscles and the inelastic
   braid assumption.* Actuators 2022, 11, 219. Read in full.
   https://www.mdpi.com/2076-0825/11/8/219
5. Csikós, S., Mészáros, A. & Sárosi, J. (2026).
   *Pressure-dependent hysteresis in a spring–rod compact
   pneumatic artificial muscle compared with a commercial
   McKibben actuator.* Actuators 2026, 15, 80. Read in full.
   https://www.mdpi.com/2076-0825/15/2/80
6. Bolen, R. et al. (2026). *BPA force characterisation of Festo
   fluidic muscles.* Actuators 2026, 15, 230. Read in full
   (research pass).
   https://www.mdpi.com/2076-0825/15/5/230
7. *AVBDL model for pneumatic artificial muscles.* Actuators
   2025, 14, 560. Read in full (research pass).
   https://www.mdpi.com/2076-0825/14/11/560
8. Fang, Y. et al. (2023). *Effect of material properties on
   fiber-shaped pneumatic actuators performance.* Actuators 2023,
   12, 129. Read in full.
   https://www.mdpi.com/2076-0825/12/3/129
9. Naniwa, K., Sugimoto, Y., Nakanishi, D. & Masuda, Y. (2026).
   *Low-cost and tough pneumatic artificial muscle (LT-PAM).*
   HardwareX 27, e00824. Read in full.
   https://www.hardware-x.com/action/showPdf?pii=S2468-0672%2826%2900084-2
10. Festo. *Fluidic muscle DMSP-40 datasheet* (part 541405).
    Read. https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/541405.pdf
11. Festo. *Fluidic muscle DMSP-20 datasheet* (part 8114534).
    Datasheet text read via render.
    https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Datasheet/EN_GB/8114534.pdf
12. Festo / Design World. *Membrane technology flexes its muscle
    precisely.* Read in full (research pass).
    https://www.designworldonline.com/membrane-technology-flexes-its-muscle-precisely/
13. Klute, G. K. & Hannaford, B. (1998). *Fatigue characteristics
    of McKibben artificial muscle actuators.* Proc. IEEE/RSJ
    IROS 1998. Read in full (research pass; journal version
    IJRR 2002, 21(4):295–309, not opened).
    http://lars.mec.ua.pt/public/LAR%20Projects/RobotActuation/2002_MarcoMelo_VascoQuinteiro/Projecto/Artigos_net/FADIGA2.PDF
14. Lightner, S. & Lincoln, R. (2002). *The fluidic muscle: a
    'new' development.* Int. J. Mod. Eng. 2(2). Read in full.
    https://ijme.us/issues/spring%202002/articles/fluid%20muscle.dco.htm
15. Liu, T. & Realmuto, J. (2026). *Amplifying work capacity in
    bending and twisting soft fabric actuators via McKibben-type
    braiding.* arXiv:2612.03211. Abstract read.
    https://arxiv.org/abs/2612.03211
16. Kothera, C. S., Jangid, M., Sirohi, J. & Wereley, N. M.
    (2009). *Experimental characterization and static modeling of
    McKibben actuators.* ASME J. Mech. Des. 131(9):091010.
    Abstract read.
    https://asmedigitalcollection.asme.org/mechanicaldesign/article-abstract/131/9/091010/444769/Experimental-Characterization-and-Static-Modeling?redirectedFrom=PDF
17. *Effects of bladder geometry in pneumatic artificial
    muscles.* ASME J. Med. Devices 2016, 10(4):041001. Abstract
    read.
    https://asmedigitalcollection.asme.org/medicaldevices/article-abstract/10/4/041001/383880/Effects-of-Bladder-Geometry-in-Pneumatic?redirectedFrom=PDF
18. Tondu, B. (2013). *Use of textile friction to mimic Hill's
    model.* Adv. Sci. Technol. 84:39. Abstract read.
    https://www.scientific.net/AST.84.39
19. Sangian, D. (2021). *Pneumatic artificial muscles: a review.*
    Biomed. J. Sci. Tech. Res. 38(5). Used at review level.
    https://biomedres.us/fulltexts/BJSTR.MS.ID.006211.php
20. Capps, T. (2014). *Fatigue life of McKibben artificial
    muscles* (M.S. thesis, Virginia Tech). Abstract-level use;
    full thesis not opened.
    https://vtechworks.lib.vt.edu/bitstreams/d96656d1-31e7-45c8-b7a4-8e3189d95bcd/download
21. Shadow Air Muscle — trade-press summaries of Shadow's own
    material; no primary Shadow datasheet located. Secondary
    source, flagged in the text.
    https://drivesncontrols.com/pneumatic-membranes-muscle-in-on-new-applications/
    https://slidetodoc.com/pneumatic-actuators-brief-overview-kunal-sinha-grad-general/
22. DIY McKibben recipes cited in [9]: Niiyama mini-McKibben,
    Soft Robotics Toolkit pneumatic muscles, Honus "How to make
    air muscles!" (Instructables). Summary-level use only.
    https://opensoftmachines.com/2018/04/mini-mckibben/
    https://softroboticstoolkit.com/book/pneumatic-artificial-muscles
    https://www.instructables.com/How-to-make-air-muscles!/

*Method note: all computed figures in this note were produced with
an independent Python script from the cited inputs (Festo headline
forces and datasheet dimensions, the Maryland muscle's published
geometry, the knee doc's demand figures, and the shortlist's yarn
break forces), and cross-checked two ways where a second route
exists — the fibre-tension formula against the Maryland paper's
measured 38 N (§4.2), and the DMSP-20's implied 25.29° against
the 25° tabulated in [5] (§2.2). Full texts of [1], [2], [4], [5],
[8], [9], [10], [14] were read by this run's author; [3], [6],
[7], [12], [13] were read in full by the research pass and their
headline figures spot-checked here (Tondu's 9%/8% loss, the CPAM
Table 1 braid angle, the LT-PAM θ₀ and rupture figures, the
Chou & Hannaford ±2.5 N offset and 0.29/0.49 efficiencies — all
re-verified in the original texts). Abstract-level sources are
flagged as such in the list above.*
