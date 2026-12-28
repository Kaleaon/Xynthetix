# LT-PAM replication data sheet

**Date:** 2026-12-28. **Workstream:** artificial muscles.
**Subject:** Naniwa et al., "Low-Cost and Tough Pneumatic Artificial
Muscle (LT-PAM)", *HardwareX* 27 (2026) e00824 [1], and its Zenodo
design-file record [2]. This note is the bench-facing companion to
[mckibben-braid-sleeve-deep-dive.md](mckibben-braid-sleeve-deep-dive.md),
which covers sleeve mechanics in general; here the job is narrower:
exactly what to buy, what the published tests do and do not prove,
and how not to misread the headline numbers when sizing a bundle.

## 0. The one misreading to avoid

The paper's most quotable figures — rupture 600–800 N, recommended
working load ≈400 N [1] — are **tensile load limits of the actuator
body**, measured by extending pressurised specimens to failure.
They are not the force the muscle generates while contracting.
Generated force is shown only as force–length curves (Fig. 6 of [1],
0.3 / 0.6 / 0.8 MPa, n = 5 per pressure, quasi-static at
≈0.1 mm/s); no blocked-force number is tabulated in the text.

That distinction changes bundle arithmetic by roughly a factor of
two to three (§5). Anyone sizing from "400 N per unit" is sizing
from the wrong column.

## 1. What it is

A separate-sleeve McKibben muscle: silicone inner tube as pressure
bladder, braided polyester sleeve over it, 3D-printed ABS end
plugs, and a two-ear metal crimp clamp at each end locking sleeve,
tube, and plug together with no structural adhesive [1]. The only
adhesive in the build is optional ABS cement used to smooth plug
layer lines for sealing; it carries no load [1]. The protruding
crimp doubles as a hook for the printed mounting holders [1][2].

Design files are CERN-OHL-P-2.0; documentation, BOM, and video are
CC BY 4.0 [1][2]. CERN-OHL-P is the permissive variant: commercial
use, modification, and distribution are allowed with notices
preserved and changes stated, and derivatives may be distributed
under different terms without sources [5]. The Zenodo record
checked 2026-12-28 is version v3 (published 2026-08-09, modified
2026-08-21) and lists nine files totalling 66.0 MB: STL and
Autodesk Inventor (.ipt) sources for stopper, holder, and
long-holder, plus `BOM_LT-PAM.csv`, `README.md`, and a 61.4 MB
assembly video [2]. Note the editable CAD is Inventor format;
shops without Inventor get the STLs and must remodel to change
plug geometry.

## 2. Bill of materials, as published

Per-actuator quantities are for the characterised 150 mm unit;
prices are the paper's Japanese purchase-unit prices [1].

| ID | Part | Spec | Qty/unit | Purchase price |
|---|---|---|---|---|
| C1 | Denka Electron NFL-9 braided sleeve | fray-resistant, polyester | ≈0.2 m | ¥648/m |
| C2 | Monotaro MGJG-8×10 silicone tube | ID 8 mm, OD 10 mm (1 mm wall) | ≈0.2 m | ¥279/m |
| C3 | ESCO EA463AE-11 hose clamp | two-ear, 9–11 mm | 2 | ¥506/10 pcs |
| C4 | SMC KQ2H04-00A one-touch fitting | straight union, 4 mm tube | 2 | ¥159 ea |
| C5 | Tamiya 87137 ABS cement | non-structural seal smoothing | trace | ¥278/bottle |
| C6 | Printed ABS end plugs | `LT-PAM_stopper`, 100% infill | 2 | filament only |
| C7 | Printed mounting holders | holder or long-holder, any rigid material | 2 | filament only |
| T1 | Apollo crimping tool | reusable | — | ¥2,290 |

The paper quotes ≈US$5 (≈¥800) marginal material cost per 150 mm
actuator, excluding reusable tools [1]. Recomputing from its own
line items — 0.2 m sleeve (¥129.6) + 0.2 m tube (¥55.8) + 2 clamps
(¥101.2) + 2 fittings (¥318) — gives ¥605 of metered material
*[computed]*, so the ¥800 headline carries roughly ¥195 of
rounding, cement, and filament. The two fittings and two clamps
(≈¥420) dominate, as the authors state [1]. First-build cash is
different from marginal cost: one purchase unit of everything
except the tool sums to ¥2,029 *[computed from the table]*, plus
¥2,290 for the crimper, plus a printer, regulator, and an air
source that reaches 0.8 MPa. The $5 figure is real but it is a
marginal cost, not a starting cost.

Substitution notes that follow from the specs, not from new
testing: the sleeve's inner diameter must match the tube's 10 mm
OD, and the authors allow other sleeve diameters/materials to
adjust contraction or force [1] — but then the measured braid
angle (§3) and every number below move with it. The SMC fitting
family is rated −100 kPa to 1 MPa operating, 3 MPa proof, for
4 mm OD tubing in FEP/PFA/nylon/polyurethane [4]; the LT-PAM's
0.8 MPa ceiling therefore sits inside the fitting rating, and the
limiting parts are the silicone tube and printed plugs, exactly
as the paper's safety section says [1]. Supply tubing must be
4 mm OD to use the specified fitting [1][4].

## 3. Characterised performance (150 mm reference unit)

Reference length L₀ = 150 mm between inner faces of the end
fittings, unloaded and unpressurised [1]. Initial braid angle
θ₀ ≈ 32° measured on the bought sleeve [1].

| Quantity | Published value | Conditions |
|---|---|---|
| Operating pressure | 0–0.8 MPa, never exceed | ramp ≤0.1 MPa/s recommended [1] |
| No-load contraction | ≈25% (≈37.5 mm) | quasi-static, to 0.8 MPa [1] |
| Kinematic ceiling | ε_max ≈ 32% | from θ₀ = 32°, neutral angle 54.7° [1] |
| Saturation | θ ≈ 50°, bladder bunches first | wall self-contact, not braid limit [1] |
| Rupture (tensile) | 600–800 N, n = 5 | extended to failure at 0.6 MPa [1] |
| Recommended working load | ≈400 N | safety factor 1.5 on rupture [1] |
| Cyclic stroke | ≈14.2 → 14.6 mm (<3% change after conditioning) | 200 N load, 0–0.6 MPa square wave, 4 s period, >9,000 cycles, n = 5 [1] |
| Cyclic drift | absolute displacements +28% / +14% by cycle 9,000 | stroke stable, endpoints walk [1] |
| Failure character | gradual: slow leak, sleeve thinning, clamp migration | no bursting, no plug crushing in tests [1] |
| Reproducibility | SD within a few % of mean | single fabricator; cross-operator untested [1] |

Three readings of this table matter for replication:

1. **Stroke under load is not 25%.** At a constant 200 N the
   steady stroke is ≈14.6 mm, i.e. ≈9.7% of L₀ *[computed]*, and
   the muscle is still longer than L₀ at both pressure extremes
   (displacements +13.2 / +27.8 mm at cycle 9,000) [1]. The 25%
   figure is the unloaded number. Under 200–300 N dead loads the
   net strain against the unloaded reference stays negative
   across the whole pressure range [1] — passive elongation beats
   active contraction, which is normal McKibben behaviour and a
   trap for anyone reading contraction off a datasheet.
2. **9,000 cycles is a floor, not a lifetime.** The test stopped
   past 9,000 cycles with no rupture or leakage; it did not run
   to failure [1]. For scale, Festo claims 10⁵–10⁷ strokes for
   DMSP/MAS depending on conditions, as tabulated in [1] itself.
   LT-PAM durability is "survives a long experiment", not yet
   "survives a product life", and the endpoint drift (+28%/+14%)
   means position control needs periodic re-zeroing or feedback
   long before anything breaks.
3. **Conditioning is part of the spec.** Stroke settles only
   after ≈100 cycles [1]. A replication that measures cycle 1
   and compares against the paper's stabilised stroke will
   "fail" spuriously; run the conditioning first.

## 4. Generated force: what the ideal model predicts

Because the paper tabulates no generated-force number, the
Chou–Hannaford rest-diameter form used in
[mckibben-braid-sleeve-deep-dive.md](mckibben-braid-sleeve-deep-dive.md)
§2.1 is the honest estimator, with its assumptions stated:
inextensible fibres, zero bladder stiffness, no friction.
Taking D_rest = 10 mm (the tube OD; the sleeve sits over it, so
effective diameter is slightly larger and force scales with D² —
at 11 mm every figure below rises 21% *[computed]*) and
θ₀ = 32° [1]:

| Contraction ε | Braid angle | F @ 0.3 MPa | F @ 0.6 MPa | F @ 0.8 MPa | Diameter |
|---|---|---|---|---|---|
| 0% (blocked) | 32.0° | 97 N | 194 N | 259 N | 10.0 mm |
| 5% | 36.3° | 79 N | 159 N | 212 N | 11.2 mm |
| 9.5% | 39.9° | 64 N | 129 N | 172 N | 12.1 mm |
| 12.5% | 42.1° | 55 N | 109 N | 146 N | 12.7 mm |
| 20% | 47.3° | 32 N | 64 N | 85 N | 13.9 mm |
| 25% | 50.5° | 18 N | 36 N | 48 N | 14.6 mm |

*[All computed; model ignores friction and bladder stiffness, so
treat as an upper-bound planning curve, not a measurement.]*

Sanity check against the one loaded data point the paper does
tabulate: under 200 N at 0.6 MPa the muscle sits ≈8.8% *longer*
than L₀ at high pressure [1], where the model bracket gives
≈261 N *[computed]* — above the 200 N load, leaving room for the
friction and bladder losses the model omits. The model and the
measurement are consistent in sign and rough magnitude; neither
supports a 400 N generated-force claim at any contraction.

Comparator, same nominal diameter: Festo's DMSP-10 is rated
0–0.8 MPa, 25% max contraction, 630 N theoretical force at max
pressure and 480 N at 6 bar, expanding to 24 mm diameter at max
contraction [3]. The commercial unit's theoretical force is
roughly 2.4× the LT-PAM's ideal-model blocked force at 0.8 MPa
*[computed: 630/259]*, consistent with a flatter built-in braid
angle (the sleeve deep dive infers ≈20° for the DMSP-10 from
Festo's own force figures). The LT-PAM's 32° bought sleeve trades
force for contraction and convenience; that is the design's
central compromise, and re-braiding a sleeve at a lower angle is
the obvious lever if force is the goal.

## 5. Bundle sizing, done with the right column

The paper notes ten units in parallel would nominally carry
≈4.0 kN working load, while stating bundled operation was not
tested [1]. Against this programme's knee reference — 4,348 N
tendon force for 200 Nm at a 46 mm moment arm, 5,525 N at the
flexed 36.2 mm arm ([knee-extensor-model.md](knee-extensor-model.md)) —
the counts split by which force you believe:

| Sizing basis | Force/unit | Units for 4,348 N | Units for 5,525 N |
|---|---|---|---|
| Working-load limit (wrong column) | 400 N | 11 | 14 |
| Ideal blocked force @ 0.6 MPa | 194 N | 23 | 29 |
| Ideal force @ 9.5% contraction, 0.6 MPa | 129 N | 34 | 43 |
| Ideal force @ 12.5% contraction, 0.8 MPa | 146 N | 30 | 38 |

*[Counts computed; load sharing assumed perfect, which the paper
explicitly does not claim [1].]*

Length is the second constraint. Knee tendon excursion in the
reference model is ≈96 mm. At the measured loaded stroke
fraction (≈9.7%) a muscle needs ≈990 mm of contractile length to
deliver it directly; at 12.5% contraction ≈768 mm; even at the
unloaded 25% it needs 384 mm *[all computed]*. A 150 mm LT-PAM
delivers 14.6 mm under 200 N [1] — it is an upper-limb /
assistive-scale unit, as the authors themselves position it,
with lower-limb kN forces anticipated from parallel bundles [1].
Lengthening is cheap in this design (tube and sleeve are sold by
the metre, fittings dominate cost), so a knee bundle is really
"≈30–40 long units", at ≈US$5 marginal material each plus
manifolding — before counting the compressor, valves, and the
air budget, none of which the paper measures. Bladder volume of
the 150 mm unit is ≈7.5 mL geometric *[computed from ID 8 mm]*,
so free-air demand per fill at 0.6 MPa gauge is on the order of
50 mL per unit before hose and valve dead volume; a 34-unit
bundle is litre-scale per full stroke. That estimate is crude
(expansion under pressure ignored) and is flagged as such; it
exists to show air supply, not muscle cost, is the bundle's
real budget line.

## 6. Replication protocol (minimum faithful version)

1. Print stoppers in ABS at 100% infill; holders in any rigid
   material [1][2]. Smooth stopper layer lines with ABS cement
   if sealing is marginal; remember it is not structural [1].
2. Cut tube square, seat plug fully, fit the 4 mm union; cut
   sleeve slightly longer than tube, heat-seal ends, slide over,
   position two-ear clamps over the plug regions, crimp both
   ears [1].
3. Leak-test at 0.2–0.3 MPa submerged before any load test;
   re-crimp or replace the plug if bubbles appear [1].
4. Condition ≈100 cycles before recording stroke [1]; ramp at
   ≤0.1 MPa/s; never exceed 0.8 MPa; eye protection and secure
   mounting throughout, vent before handling [1].
5. Record, per unit: L₀ as defined above, θ₀ of the as-bought
   sleeve, blocked force at 0.3/0.6/0.8 MPa (the number the
   paper leaves in a figure), stroke under 100/200/300 N, and
   endpoint drift over cycles. Those five close the gaps in §7
   for any future bundle claim.

## 7. Gaps and unverified items

- **G1 — No tabulated generated force.** Blocked force and the
  force–length curve exist only as Fig. 6 [1]; §4's table is a
  model estimate until someone digitises the figure or measures.
- **G2 — No mass.** Unit mass is never stated [1]; force density
  and bundle mass cannot be computed from the paper.
- **G3 — No air consumption, bandwidth, or hysteresis numbers.**
  All characterisation is quasi-static or 0.25 Hz cycling [1];
  dynamic behaviour is explicitly out of scope [1].
- **G4 — Single fabricator.** Cross-operator reproducibility —
  the design's main claim — is untested [1].
- **G5 — Lifetime is a censored test.** >9,000 cycles without
  failure, endpoint drift already +28%/+14% [1]; no run-to-
  failure, no leak-rate trend.
- **G6 — Bundle behaviour untested** (load sharing, manifold
  pressure drop, one unit leaking) [1].
- **G7 — Sleeve identity is thin.** "NFL-9, fray-resistant,
  polyester" with θ₀ ≈ 32° [1]; yarn size, carrier count, and
  sleeve diameter range are not specified, so a substitute
  sleeve is a new actuator until re-measured. No vendor datasheet
  for NFL-9 was located in this pass — unverified.
- **G8 — Holder/screw load path uncharacterised.** The 400 N
  recommendation covers the actuator body under axial load;
  holders, M3 screws, and print orientation were not separately
  tested [1].

## 8. Verdict for this programme

Replicate it as published first: it is the cheapest characterised
McKibben build available, permissively licensed, and its crimped
termination is the right default for our own sleeves. But plan
with §4–§5 numbers, not the abstract's: ≈130–190 N of usable
generated force per unit at working contraction, ≈10% loaded
stroke, endpoint drift that demands feedback or re-zeroing, and
air supply as the scaling cost. The two experiments that would
most change the picture are a tabulated blocked-force curve
(G1) and a re-braided low-angle sleeve in the same crimped
hardware, which tests whether the 32° compromise can be traded
back toward Festo-class force without losing the $5 build.

## Sources

1. Naniwa, Sugimoto, Nakanishi & Masuda, "Low-Cost and Tough
   Pneumatic Artificial Muscle (LT-PAM)", *HardwareX* 27 (2026)
   e00824. https://doi.org/10.1016/j.ohx.2026.e00824 — read in
   full (PDF via hardware-x.com).
2. LT-PAM design files and documentation, Zenodo record v3,
   published 2026-08-09. https://doi.org/10.5281/zenodo.18665922
   (resolves to record 21862439; file list and licences checked
   live 2026-12-28, nothing downloaded).
3. Festo, "Fluidic muscle DMSP-10" data sheet, part 541403.
   https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Datasheet/EN_US/541403.pdf
4. SMC, Series KQ2 metric one-touch fittings catalogue
   (CAT.NAS50-37A). https://assets.unilogcorp.com/267/ITEM/DOC/SMC_KQ2H04_00A_Catalog.pdf
5. CERN Open Hardware Licence Version 2 – Permissive, licence
   summary. https://choosealicense.com/licenses/cern-ohl-p-2.0/

Internal: [mckibben-braid-sleeve-deep-dive.md](mckibben-braid-sleeve-deep-dive.md)
(model form, DMSP braid-angle inference),
[knee-extensor-model.md](knee-extensor-model.md) (4,348 / 5,525 N
reference forces, 96 mm excursion).
