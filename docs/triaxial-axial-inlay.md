# Triaxial braid and axial inlay yarns: the third yarn system

**Date:** 2026-12-16 (Wed — braiding & woven tissue rotation)
**Status:** research note, sourced. The braiding backlog was complete,
so this takes the open gap the spec itself names: `.braid` v0 is
"single layer, biaxial only — triaxial (axial inlay) yarns and
multi-layer braids are v1+" ([braid-spec.md](braid-spec.md),
Limitations §5). It builds on
[yarn-shortlist-first-sleeves.md](yarn-shortlist-first-sleeves.md)
(fibre data), [mckibben-braid-sleeve-deep-dive.md](mckibben-braid-sleeve-deep-dive.md)
(why a contracting sleeve is a different animal), and
[carrier-schedule-design.md](carrier-schedule-design.md) (the machine
schedule a triaxial option would have to join).

**Question:** what does adding a third, axial (0°) yarn system to a
±θ braid actually buy a synthetic body — in stiffness, strength,
dimensional stability, and machine complexity — and where does it
actively hurt?

**Conventions.** Braid angle θ is measured from the braid's long
axis, as in the repo simulator. "Axial", "inlay", "stuffer", "warp",
"standing end" and "stem" yarns are the same thing in the sources
[1][8]. Numbers marked *[computed]* are arithmetic from cited
figures, shown so they can be re-done. "Dry" means no resin matrix —
the state most body braids will live in; composite (resin-infused)
numbers are labelled as such and never silently transferred to dry
braid, a transfer the 2026 Cardiff study explicitly warns against
[4].

## Headline findings

1. **Axial yarns are the cheapest axial stiffness in braiding, and
   the effect is large.** In carbon composites at ±45°, adding the
   axial system took axial tensile modulus from 14.7 GPa (biaxial)
   to 42.9 GPa (triaxial) and axial strength from 127 MPa to
   657 MPa, both normalised to 60% fibre volume [3] — 2.9× and
   5.2× *[computed]*. A micromechanics study of flat braids reports
   ~4× axial strength from the axial system, while noting the extra
   crimp it forces on the bias yarns *lowers* the overall elastic
   modulus relative to a same-yarn biaxial construction [6]. Both
   can be true: the axial yarns win the axial direction and tax
   everything else.
2. **A quarter of the mass does half to two-thirds of the axial
   work.** On a 16-carrier machine the natural axial count is 8
   (one per horn gear; §5). With equal yarns at θ = 45°, the axial
   system is 26% of braid mass *[computed, §3]* but carries
   50–67% of axial stiffness depending on which orientation model
   is used *[computed, §3]*. At θ = 60° — the quasi-isotropic
   0/±60 architecture sold commercially [9][10] — it is 20% of the
   mass and 67–89% of the axial stiffness *[computed]*.
3. **Dry braid agrees, with a failure-mode signature.** In dry
   (unimpregnated) tubular braids on a 16-carrier machine at 40°,
   a triaxial braid with 8 axial basalt yarns out-pulled a biaxial
   braid containing 12 basalt bias yarns [2]. Triaxial dry braids
   fail in stages — axial yarns first, then a second, lower load
   peak on the bias yarns alone [2][4] — so the headline breaking
   load and the residual load are different design numbers.
4. **In flat PET braid, inlay cores raise breaking load predictably
   but reduce strength efficiency.** The 2026 Cardiff study
   (37 designs, soft-tissue repair) found multi-strand inlay cores
   significantly increase absolute strength, while strength
   efficiency ratio falls from 0.89 (no core) to 0.71–0.80 (cores),
   because cores crimp the bias yarns and stop them aligning and
   sharing load evenly [4]. Adding more cores did not further
   reduce efficiency, which makes core count a clean strength dial
   once the first core is paid for [4].
5. **Axial yarns lock the geometry — which is the point, and the
   veto.** Axial tows "restrict relative motion of tows, generally
   locking the structure in the as-manufactured geometry" [9]; a
   triaxial sleeve's diameter "can't expand/increase to a large
   diameter anymore as the 0° will be compressed" [5]. That is
   exactly what a tendon, ligament, or structural tube wants, and
   exactly what a McKibben sleeve must never have: an inextensible
   axial system fixes the length a pneumatic muscle exists to
   change (§6.2).
6. **The machine change is small; the tension problem is not.**
   Axial yarns feed through hollow horn-gear axles or stationary
   guide tubes from a separate creel [1][7][8] — no extra carriers.
   But they need their own tension control, they are "often
   distributed unequally" enough that triaxial cover factor is
   measured optically rather than calculated [3], and low cover
   hurts triaxial axial properties far more than biaxial ones
   (cover 99.4% → 94.0%: modulus −10.7%, strength −28.9% [3]),
   plausibly via axial-yarn misalignment in the gaps [3].

## 1. What the third system is

A biaxial braid is two helical yarn systems at ±θ. A triaxial braid
adds stationary yarns running straight along the axis at 0°, laid
between the helicals as they interlace [1][5]. The axial yarns in a
conventional triaxial braid lie *without crimp* between the braided
yarns; in the rarer "true triaxial" structure the helicals interlace
with the axials (and not with each other), crimping them, which
preliminary composite work found raises axial stiffness at braid
angles above 45° and improves structural stability [1]. The
distinction matters for a body programme: an uncrimped inlay is a
straight tendon held in place by a braided jacket; a crimped inlay
is a woven-in load path that cannot slip out, at some cost in
straightness.

Commercially the architecture is mature in composites: 0/±60°
"quasi-isotropic" fabric (equal properties in every in-plane
direction, in the vendor's framing) and 0/±45° variants are
catalogue products, with the axial/off-axis percentage variable to
order [9][10]. Eurocarbon's triaxial page lists carbon, glass,
aramid and thermoplastic versions and the same benefit list the
papers measure: axial tensile/flexural strength, quasi-isotropy at
60° bias, damage tolerance, conformability over mandrels [5].

## 2. What the measurements say

### 2.1 Resin-infused composite (the big numbers, with their label)

Heieck & Middendorf (ECCM17, 2016) braided carbon (12k, 800 tex) at
±45° on a Herzog radial machine — 176 bias carriers plus 88
stationary axial yarns — over 120/160/190 mm mandrels, infused, and
tested in axial tension [3]. At full cover, normalised to 60% fibre
volume: biaxial modulus 14.7 GPa, strength 127 MPa; triaxial
42.9 GPa, 657 MPa [3]. The axial system is doing almost all of the
axial work, as the orientation arithmetic in §3 predicts.

The same study is the warning label: dropping cover from 99.4% to
94.0% (bigger mandrel, same yarn count) cost the triaxial laminate
10.7% of modulus and 28.9% of strength, both highly significant,
while the biaxial laminate's strength change was not significant
[3]. Axial yarn content is theoretically independent of mandrel
diameter at fixed angle [3], so the loss is architectural —
misalignment and nesting of axial yarns where gaps open [3]. For a
body programme braiding over non-cylindrical cores, where cover
varies around the section, this is the number to remember: axial
performance is only as good as axial straightness.

### 2.2 Dry tubular braid (our regime)

Ghamkhar et al. (2022) braided dry tubular hybrids on a 16-carrier
vertical machine at θ = 40°: 16 polyester bias yarns (256 tex) with
8 axial yarns of basalt (778 tex) or glass (600 tex), against
biaxial controls mixing polyester and basalt in the bias [2]. The
triaxial-basalt sample's tensile figure (26.18, in their
force-per-linear-density units) beat every biaxial control including
the one with 12 basalt bias yarns (25.11) [2] — eight straight
basalt yarns outperformed twelve diagonal ones, with less basalt
mass in the structure *[computed: basalt is 54% of the triaxial
braid's mass per length, against 12 basalt bias yarns in the
control]*. Their laminate-style model needed two
corrections to fit: a cos²θ orientation factor on the bias term,
and a void correction (factor 0.43–0.47) on the axial term, because
axial yarns prop the two bias layers apart and create empty space
the model initially counted as material [2]. That void is real
geometry a spec must represent: triaxial braid is thicker than
biaxial at the same yarn size.

Failure is staged: geometric straightening to jamming, then rupture
— axial yarns (low elongation, high force) fail first, after which
the bias yarns carry a reduced load before final failure [2].
Boris et al.'s dry-braid work, summarised in [4], calls this the
"double peak" and found higher braid angle lowers breaking force
and stiffness in both architectures [4].

### 2.3 Flat braid with inlay cores (the tendon/ligament regime)

Jordan et al. (2026) tested 37 flat PET braid designs for
soft-tissue repair, varying strand count, take-up speed, and inlay
cores (single- and multi-strand) [4]. Strand count dominated
breaking load (R² = 0.97); multi-strand cores significantly raised
absolute strength (p < 0.001) while reducing strength efficiency
ratio from 0.89 to 0.75–0.76, with no further efficiency loss as
core count rose [4]. No-core braids had the highest efficiency
(0.89–0.97) and the highest nominal stress (>600 MPa at small
strand counts, falling to 450–550 MPa as area grew faster than
load), but the lowest absolute loads [4]. Stiffness refused to
follow a simple rule: it depends on the interaction of bias strands
and inlays, strand-core ratio, and crimp — at low take-up speed the
stiff axial cores carry nearly everything and the braid is stiffer
but weaker; at higher speed the bias aligns and shares load [4].

Two transferable lessons: (a) quote breaking load and efficiency
separately — cores buy load, not efficiency; (b) braid angle in a
triaxial structure is not the clean dial it is in biaxial, because
inlays constrain the bias yarns, alter crimp, and break the simple
take-up-speed-to-angle relation [4]. A simulator that reports a
triaxial braid angle from take-up speed alone is reporting a
fiction unless it models the constraint.

## 3. Worked arithmetic: 16 carriers + 8 axial

Reference construction: the repo's 16-carrier sleeve example
(10 mm core, centreline diameter 11 mm) with 8 axial yarns added,
same yarn throughout. All figures *[computed]* from the cited
relations.

**Axial mass content.** Heieck's relation [3]:
C_a = 1 / (1 + n_b·tex_b / (n_a·tex_a·cosθ)). Equal yarns,
n_b = 16, n_a = 8:

| θ | axial mass share | axial share of axial stiffness (cos² model [2]) | (cos⁴ laminate bound) |
|---|---|---|---|
| 30° | 30% | 40% | 47% |
| 45° | 26% | 50% | 67% |
| 60° | 20% | 67% | 89% |

The cos² column is Ghamkhar's empirically corrected orientation
factor [2]; cos⁴ is the classical laminate orientation efficiency.
Dry braid with friction and jamming will land somewhere in or near
that bracket — measuring where is experiment E2 (§7).

**Strength sketch, SK78.** With 1760 dtex SK78 (618 N break per
yarn, from the yarn shortlist): 8 axial yarns are 4,944 N of
straight fibre; 16 bias yarns at 45° contribute at most
16 × 618 × cos45° ≈ 6,990 N axially *if* they all reached break
simultaneously, which staged failure (§2.2) says they do not. The
honest reading: the axial system alone is already at the scale of
the 4,348 N knee-extensor reference peak, before any bias
contribution — and before derating for terminations, creep, and
the efficiency loss cores cause [4]. Mass is 1.41 g/m axial +
3.98 g/m bias ≈ 5.4 g/m at 45° *[computed]*. A triaxial SK78
"tendon" is not mass-limited; it is termination- and creep-limited,
same as every UHMWPE tendon in the hands and tendon-force notes.

**Cover.** Eight 0.48 mm axial yarns on an 11 mm centreline
circumference cover 8 × 0.48 / (π × 11) ≈ 11% of the surface
*[computed]* — they sit in the gaps of the bias braid rather than
competing with it, until bias cover approaches jamming, at which
point the axial yarns are what the bias yarns jam *against*. This
is why triaxial cover is measured, not calculated [3]: the three
systems' coverages overlap in ways that depend on their actual
registration, which the machine does not guarantee.

**Failure-strain matching.** Axial yarns see the full axial strain;
bias yarns see roughly ε·cos²θ of it (plus rotation). Pairing a
low-elongation axial (SK78, 3.5% break) with a high-elongation bias
(PET HT, 13–18%) guarantees the axial system fails first and the
structure drops to its second peak at a few percent strain [2][4]
— acceptable for a limiter, wrong for a tendon that must share
load to failure. Same-yarn construction, or axial yarn with
programmed slack/crimp so it engages late, are the two clean
options; the slack version is a design variable the spec should
carry (§8).

## 4. Where axial inlay earns its place in a body

- **Tendons and ligaments.** The flat-braid evidence is directly on
  point: inlay cores are a predictable strength dial for a
  tendon-like element, with a known efficiency tax [4]. A tubular
  triaxial tendon adds a braided jacket that protects the straight
  load yarns from abrasion and holds them in registration — the
  jacket is doing the job a tendon sheath does.
- **Structural tubes and spars.** Overbraiding a mandrel with axial
  yarns is how composite tubes get bending stiffness without extra
  layers [5][7]; the skeleton-materials note's carbon-tube femur is
  the same idea bought off the shelf. A braided-in-house version
  could vary axial content along the length (more at mid-span,
  less at joints) in one continuous process.
- **Dimensionally stable sleeves.** Where a sleeve must not creep
  longer or neck down — cable/hose protection, sensor skins that
  must keep taxel registration, fur/hair backing — axial yarns
  stabilise the fabric and reduce elongation [1]. For sensor skins
  specifically, straight axial runs are also the natural place to
  put conductive yarn: a wiring/sensing yarn held straight and
  registered by the bias braid, instead of helically wandering.
  (Unverified as a product; flagged as a design proposal, E5.)
- **Length limiters and safety tethers.** A slack axial system that
  engages only at maximum extension is a built-in end-stop: it
  carries nothing in normal operation and everything at the limit.
  This is the one axial role allowed near a contracting actuator
  (§6.2), and it generalises to joint range limiters in series with
  compliant elements.

## 5. Machine implications

Axial yarns do not ride carriers. They feed from a stationary creel
through hollow horn-gear axles [1], drilled horn-gear pillars /
warp-thread tubes (Herzog's rope-braider datasheets list both as
standard fittings [8]), or dedicated stationary tubes on radial
machines [7]. The recurring count ratio is one axial position per
horn gear, i.e. half the bias carrier count: 176 + 88 [3] and
16 + 8 in Ghamkhar's machine [2]. A DIY maypole therefore gains triaxial capability with guide
tubes and a creel, not a new deck — but three things must be
engineered, not assumed:

1. **Axial tension control.** Bias carriers regulate tension with
   springs [1]; axial yarns need their own equivalent, or they
   arrive wavy (misalignment, §2.1) or drum-tight (they become the
   take-up load path and distort the fell point).
2. **Registration.** Nothing in a conventional deck guarantees the
   axial yarns stay evenly spaced — hence optical cover measurement
   in the literature [3]. Guide-tube placement at the fell point,
   not just at the creel, decides spacing.
3. **Take-up load.** The take-up now pulls against axial-yarn
   tension as well as braid formation force; the carrier-schedule
   design's machine profile needs an axial-tension term before it
   can schedule a triaxial segment.

## 6. Where it hurts

### 6.1 Efficiency, thickness, and diameter freedom

Cores reduce strength efficiency (0.89 → 0.71–0.80 [4]) and nominal
stress; axial yarns add thickness and internal void [2]; and a
triaxial sleeve cannot be expanded over a larger diameter after
braiding, because expansion would have to compress the 0° yarns
[5]. Biaxial sleeve's party trick — braid loose, stretch over the
part, let it neck down and grip — is gone. Triaxial parts are
braided at final diameter, on the mandrel or core they will live
on.

### 6.2 The McKibben veto

A pneumatic muscle contracts 20–30% by braid-angle change. An
inextensible axial yarn in its sleeve fixes the length and reduces
contraction to whatever the axial yarn's slack, crimp, or buckling
allows — effectively zero for a taut inlay. No source found
describes axial yarns in a McKibben sleeve, and the geometry says
why. The two legitimate exceptions are both slack-by-design: a
length limiter that engages at full *extension* (protecting the
bladder from over-stretch), and an elastomeric axial yarn that
acts as a return spring. Both are proposals, not prior art (E4).

### 6.3 Stiffness unpredictability

Jordan et al. could not reduce triaxial stiffness to a single
parameter trend; it emerges from bias/inlay interaction and crimp
[4]. Anyone specifying a triaxial tendon by stiffness (series
elasticity, proprioception-by-deflection) must measure the actual
construction; the cos²–cos⁴ bracket in §3 is a starting estimate,
not a specification.

## 7. Bench experiments this note leaves open

- **E1 — Same-yarn A/B.** 16-carrier PET sleeve at 45°, with and
  without 8 axial PET yarns, dry, tensile to failure: breaking
  load, stiffness, staged-failure peaks, efficiency ratio. Direct
  dry-tubular counterpart to [4]'s flat-braid result.
- **E2 — Orientation bracket.** Repeat E1 at 30° and 60°; locate
  the measured axial stiffness share against the cos²/cos⁴ bracket
  in §3.
- **E3 — Slack inlay.** Axial yarns fed with 2%, 5%, 10% excess
  length: engagement strain, second-peak height, and whether slack
  restores load sharing with a high-elongation bias.
- **E4 — Limiter on a muscle.** Slack axial limiter on a McKibben
  sleeve: contraction loss vs limiter engagement point, bladder
  protection at over-pressure/over-extension.
- **E5 — Conductive axial runs.** Stainless or silver-coated axial
  yarns in a PET bias sleeve: resistance stability under flexure
  and diameter change vs helical conductive yarn.
- **E6 — Registration drift.** Photograph axial spacing along a
  long run; spacing variance vs axial tension setting. This is the
  DIY version of Heieck's cover-factor warning [3].

## 8. What `.braid` v1 should carry for triaxial

Minimum fields, following the carrier-schedule design's rule that
the format must not invent machine numbers it does not have:

- `axial: { count, yarn (same yarn object as bias), slack_ratio,
  interlace: "inlay" | "true-triaxial", tension_n (optional,
  machine-profile supplied) }`
- Derived outputs: axial mass content C_a [3], mass per length,
  axial stiffness share as a cos²–cos⁴ bracket (labelled an index,
  like v0's stiffness), contraction limit from slack_ratio,
  staged-failure warning when axial and bias break strains differ
  by more than ~2×.
- Validation: axial count ≤ horn-gear count for the named machine
  profile; cover reported as bias cover and axial cover separately
  (never summed — §3); a triaxial spec with slack_ratio = 0 and a
  contracting-actuator intent flagged, per §6.2.

## Gaps

- **G1.** No dry triaxial data at body scale (large diameter, SK78/
  Vectran-class yarns, cyclic loading). Everything dry is small
  PET/basalt/glass or flat medical braid [2][4].
- **G2.** No published axial-yarn fatigue/abrasion data where bias
  yarns cross over inlays — the contact that presumably wears first.
- **G3.** True-triaxial (interlaced axial) dry behaviour is
  essentially unmeasured; the stiffness claim is composite-only
  and preliminary [1].
- **G4.** No open DIY triaxial maypole build found with axial
  tension/registration details; industrial fittings are documented
  [8], hobbyist practice is not.
- **G5.** Conductive/sensing axial inlay (§4) is a proposal; no
  product or paper found doing it in a body-like sleeve.

## Sources

1. Branscomb, Beale & Broughton, "New Directions in Braiding",
   *Journal of Engineered Fibers and Fabrics* 8(2), 2013 —
   hollow-axle axial insertion, names, stabilise/strengthen/reduce
   elongation, true triaxial structure and preliminary stiffness
   result. https://media.getmood.io/warehouse/dynamic/452099.pdf
2. Ghamkhar et al., "An experimentally validated model for
   predicting the tensile modulus of tubular biaxial and triaxial
   hybrid braids", *Polymer Composites*, 2022 (open access) —
   16-carrier dry braids at 40°, yarn table, staged failure, cos²
   factor, void correction 0.43–0.47, modulus table.
   https://ntu-repository.worktribe.com/previewfile/1606640/1606632_Bodaghi.pdf
3. Heieck & Middendorf, "Effect of the cover factor of 2D biaxial
   and triaxial braided carbon composites on their in-plane
   mechanical properties", ECCM17, 2016 — ±45° carbon, 176 + 88
   machine, axial content formula, modulus/strength vs cover.
   https://cco.innoecos.com/Group/ECCM17.-.17th.European.Conference.on.Composite.Materials/paper/File/Download/CA02C7F341A9E340B800A932A789F976
4. Jordan, Wyatt & Evans, "Mechanical behaviour of triaxial flat
   braided soft tissue repair devices", *J. Mech. Behav. Biomed.
   Mater.* 181, 2026 (open access) — 37 flat PET designs, core
   effects on strength/efficiency/stiffness, double-peak summary,
   composite-transfer warning.
   https://orca.cardiff.ac.uk/id/eprint/187926/1/1-s2.0-S1751616126001864-main.pdf
5. Eurocarbon, "Triaxial braid" (vendor page, read 2026-12-16) —
   architecture, benefit list, diameter-expansion limit.
   https://eurocarbon.com/triaxial-braid/
6. "Stiffness determination of 2 and 3-axial flat braiding
   composites using micromechanics method" (abstract) — more crimp
   in triaxial, lower modulus, ~4× axial strength.
   https://acikerisim.uludag.edu.tr/entities/publication/fb6b80d3-af1a-47e9-ba73-f6fd4a24e06b
7. AMRC / Herzog radial triaxial braider (2018) — axial and
   off-axis fibres laid simultaneously on a radial machine.
   https://www.amrc.co.uk/news/robotic-braider-open-for-business
8. Herzog SE rope-braider datasheets — drilled horn-gear pillars
   and warp-thread tubes as standard fittings.
   https://herzog-online.com/cms/wp-content/uploads/2023/05/Datasheet-SE-1-12-266.pdf
9. US patent application 2016/0090672, "In-situ conformable
   triaxial braided structure" — QISO +60/0/−60 designation, axial
   tows locking as-manufactured geometry.
   https://patents.justia.com/patent/20160090672
10. CompositesWorld supplier listing, A&P Technology — BIMAX ±45°
    biaxial, QISO 0/±60° triaxial product lines (read 2026-12-16).
    https://www.compositesworld.com/suppliers/ap-technology
