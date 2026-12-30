# Braid termination and end finishing

**Date:** 2026-12-30
**Workstream:** Braiding and woven tissue (Wednesday rotation)
**Backlog item:** how sleeve/tendon ends are cut, whipped, spliced, or
potted without unravelling — measured pull-out data and what the
`.braid` spec should carry.

## 1. The distinction that decides everything

A braid end has two different jobs, and conflating them is how ends
fail:

1. **Finishing** — stop the cut end unravelling or fraying. Whipping,
   heat-sealing, tape, and heat-shrink do this. They carry essentially
   no axial load.
2. **Termination** — transfer the working axial load out of the braid
   into hardware or another braid. Splices, clamps/crimps, potted
   sockets, and capstan wraps do this. Their quality is measured as
   *termination efficiency*: retained strength divided by the braid's
   own breaking strength.

Every design below is labelled with which job it does. A whipped end
pulled as a termination, or a heat-shrunk sleeve expected to hold a
muscle fitting, is a category error, not a weak part.

A second distinction runs through the whole note: a **tendon** (solid
or hollow braided rope, load along the braid) and a **sleeve**
(hollow braid over a bladder or core, load shared with what is inside)
terminate differently. Splicing is the tendon answer; clamping over a
plug is the sleeve answer; potting serves both but with opposite
failure modes.

## 2. Finishing: whipping, heat, tape, heat-shrink

- **Whipping** binds the end with tight turns of twine. Samson's
  finishing instructions prefer braided nylon twine (polyester, or
  twisted nylon/polyester, also serve), sized at roughly twice the
  cover-strand diameter for double braids, wrapped under tension for a
  tighter result [1]. Whipping length of roughly one to one-and-a-half
  rope diameters is the traditional rule [2]. A *seizing* differs by
  stitching through the braid, so the binding cannot slide off the end
  the way plain turns can on slippery fibre [1].
- **Lock stitching** is whipping's load-adjacent cousin: twine stitched
  through a finished splice, at least three complete stitches on each
  of two sides in Samson's procedure, each crossing two braid picks
  [1]. It carries no working load; it stops a buried splice tail
  creeping out while the rope is slack [3]. Bodies go slack constantly
  (a relaxed muscle, an unloaded tendon), so this is not optional
  decoration on any buried-tail termination in a body.
- **Heat-sealing / hot-knife cutting** fuses thermoplastic yarn ends
  (PET, nylon) into a cap. It does not work as a structural finish on
  UHMWPE, whose useful strength falls well below its ~147 °C melt
  (see `docs/yarn-shortlist-first-sleeves.md`), and aramid does not
  melt at all. Treat heat as a cutting aid for PET/nylon sleeves, then
  whip or clamp over it.
- **Tape before cutting** is the cable-sleeving industry's anti-fray
  method: wrap the cut line in tape, cut through tape and braid, and
  leave the tape on until the end is terminated [4]. Braided sleeving
  also shortens 2–3% as it expands over a bundle [4] — a length
  allowance the `.braid` spec should state, not rediscover per build.
- **Heat-shrink over the end** is a finish and a strain-relief, widely
  used to secure braided sleeving ends [4]. No source found rates
  heat-shrink as a load termination, and none should be assumed: its
  grip is radial compression of a polymer tube, subject to creep, with
  no published pull-out figure for braid. Adhesive-lined heat-shrink
  is a better finish (seals the fray, resists sliding) and still not
  a termination.

**Rule for Xynthetix:** every cut braid end gets a finish (whip/seize
for rope, tape-then-clamp or heat-shrink for sleeve) *in addition to*
its termination, never instead of it.

## 3. Tendon termination: splice first, knot never

Manufacturer data is unusually consistent here:

| Termination | Retained strength | Source |
|---|---|---|
| Buried eye / end-for-end splice, Class II (HMPE, LCP, aramid, PBO) | 90–100% of average new-rope strength | Samson [5] |
| Good splice, general | typically ~90%; "should not reduce strength by more than 10%" | Marlow [6][7] |
| Splice, Samson ropes generally | 100% of specified strength in most cases; splices are how the rating is measured | Samson [8] |
| Knot in polyester/nylon | ~50% retained | Marlow [6] |
| Knot in HMPE/LCP (Dyneema/Vectran) | ~40% retained | Marlow [6] |
| Knot in aramid | as little as ~30% retained | Marlow [6] |

Marlow attributes knot loss to tight bends and compression, and
recommends a splice whenever termination strength is critical [6][7].
Eye geometry matters too: throat angle ≤30° generally, ≤15° for
aramid and HMPE, which sets a minimum eye length relative to the
hardware it bears on [7].

Costs of splicing, stated plainly:

- **Length.** A fid length is 21× rope diameter in maker practice, and
  buried tails run multiple fid lengths [3][5]. Worked example: a
  4 mm HMPE tendon needs a fid of 84 mm and a bury of roughly
  170–250 mm per end (2–3 fid lengths, illustrative — follow the
  specific rope maker's sheet). Two spliced ends can consume more
  length than a finger tendon has. Short tendons therefore need a
  different termination (Section 5) or a spliced loop made before
  routing, with the bury lying along a straight proximal run.
- **Slack creep.** The bury grips under load and can walk when slack;
  lock stitching exists precisely for this [3].
- **Skill/process sensitivity.** The 90–100% figures are for the
  maker's procedure on the maker's rope [5]. An unmeasured home
  splice should be proof-loaded before it is trusted (Section 7).

**Rule:** tendons long enough to bury get spliced eyes (thimble or
soft-shackle bearing where hardware is sharp); knots are emergency
only and derate the tendon to the Marlow figures above.

## 4. Sleeve termination: clamp/crimp over a plug

This is the McKibben case, already surveyed in
`docs/mckibben-braid-sleeve-deep-dive.md` §7.3; the termination-specific
findings are:

- Commercial practice is a crimped/press-fitted sleeve over integrated
  adapters: in Festo's DMSP the sheath is crimped with a sleeve and
  the adapters are integrated, and nominal length is defined as the
  visible sheath between connections [9]. Length definitions must
  therefore separate *active braid length* from *termination length* —
  Festo does, and the `.braid` spec currently does not.
- Hose clamps and metal clamps sealing a bladder and securing a sleeve
  can cut into the softer bladder, causing concealed damage at the
  sealing edge, reduced holding pressure, and leaks [10]. A
  self-sealing printed end-cap (pressure-assisted seal, gap engineered
  at half the bladder thickness) held 620 kPa in 5 s cycles over
  8 hours with no leaks detected and no bubbles on submersion in the
  2024 RoboSoft work [10] — a seal result, note, not an axial
  pull-out result.
- Swaging (progressive radial compression through a conical die) was
  developed for pneumatic muscles specifically to give smooth,
  distributed clamping of bladder and sleeve onto end fittings and
  increase fatigue life [11]. Distributed pressure, not peak pressure,
  is the design variable.
- **No standalone pull-out force is published for any McKibben end
  fitting** (gap G13 of the sleeve deep dive). System figures exist
  (e.g. a crimp that was not the limiting site to 600–800 N in the
  LT-PAM), but the fitting alone is uncharacterised. This remains the
  single most valuable cheap measurement in the braiding workstream.

### Worked clamp numbers

Model a clamp as Coulomb friction over a cylinder:
`F = μ · p · π · D · L`, with `F` axial load, `μ` friction
coefficient, `p` mean radial pressure, `D` sleeve diameter, `L` clamp
length. At the programme's knee reference load of 4,348 N
(`docs/knee-extensor-problem.md`):

| D | L | p needed, μ = 0.1 (slick HMPE-like) | p needed, μ = 0.3 (PET-like) |
|---|---|---|---|
| 40 mm | 25 mm | 13.8 MPa | 4.6 MPa |
| 40 mm | 50 mm | 6.9 MPa | 2.3 MPa |
| 40 mm | 100 mm | 3.5 MPa | 1.2 MPa |
| 10 mm | 50 mm | 27.7 MPa | 9.2 MPa |

These pressures act on whatever is inside the sleeve. On a bladder
they are crushing/sealing pressures, far above the muscle's own
operating pressure, which is why clamp edges cut bladders [10] and why
commercial muscles crimp a *reinforced sheath*, not a bare bladder
[9]. Design consequences: lengthen the clamp before tightening it;
put a rigid plug under the clamp so pressure reacts against solid, not
fluid; radius every clamp edge; and prefer a barb/groove profile that
adds mechanical interlock so friction is not carrying the whole load.

## 5. Potted termination: resin socket and its limits

Potting fans or embeds the braid end in resin inside a (usually
conical) socket. For steel wire rope, resin sockets are rated at
100% termination efficiency, equal to swaged sockets and above wedge
sockets and clips at ~80% [12]. The mechanism is bond plus wedge:
the cured resin plug is drawn into the cone, converting axial pull
into radial clamping [13]. Socket included angles in the low teens of
degrees are typical practice for wire rope [13]. A 1980 patent for
aramid braid shows the same architecture adapted to fibre: ends
separated into individual fibres, resin-coated, and wedged between a
tapered tube and collar before cure [14].

Transferring wire-rope efficiency to synthetic braid is **not**
justified without tests, for one material reason: UHMWPE bonds badly.
Its inert, low-surface-energy fibre limits matrix wetting and gives
low interfacial shear strength with thermosetting resins; plasma
treatment raised apparent interfacial shear strength by 143–181% in
2025 microbond testing, which measures how poor the untreated bond is
[15]. PET and nylon wet and bond far more conventionally, and aramid
has the patent precedent [14], but no pull-out dataset for potted
*braided sleeve* (as opposed to rope or composite tube) was found.

### Worked potting numbers

If load transfers as uniform shear over the potted cylinder,
`τ = F / (π · D · L)`. At 4,348 N:

| D | L = 25 mm | L = 50 mm | L = 100 mm |
|---|---|---|---|
| 40 mm sleeve | 1.38 MPa | 0.69 MPa | 0.35 MPa |
| 10 mm tendon | 5.54 MPa | 2.77 MPa | 1.38 MPa |

The required average shear is modest *if* the resin actually wets and
keys every yarn — which is exactly what UHMWPE resists [15] and what
a tight braid prevents by shielding inner yarns. Potting procedure
therefore matters more than socket size: open/fan the braid so resin
reaches individual yarns (the aramid patent separates fibres before
coating [14]), clean off spin finishes, and use the cone wedge as a
second load path so bond failure is not total failure [13].

**Rule:** potting is promising for PET/nylon/aramid and unproven for
UHMWPE; never pot a slick braid smooth-side-in and call the wire-rope
100% figure ours.

## 6. Capstan wrap: the adjustable termination

Wrapping a tendon around a post before clamping its tail multiplies
holding force exponentially: `T_load = T_hold · e^(μβ)`, with `β`
wrap angle in radians [16]. Worked at 4,348 N with a tail clamp good
for 100 N (ratio 43.5):

- μ = 0.3 (grippy yarn on a rough post): ~2.0 turns.
- μ = 0.1 (slick HMPE): ~6.0 turns.
- μ = 0.05 (very slick): ~12.0 turns.

This is the right termination where length adjustment or re-tensioning
is needed (tendon pretension setting, prototype rigs) and where a
splice bury will not fit. Costs: bend fatigue at the post (post
diameter must respect the yarn's bend limits), creep/slack walking
(the tail clamp and lock stitch still matter), and bulk. It is also
how a tendon should meet a winch drum or motor capstan in the first
place, rather than being knotted to it.

## 7. What to measure (bench programme)

No published pull-out data exists for the terminations this programme
actually builds. Five cheap tests close the gap; all are pull-to-
failure or proof-load on a screw/lever rig with a load cell, behind a
shield for pressurised parts:

- **E1 — Sleeve clamp pull-out.** PET sleeve over rigid plug:
  hose clamp vs two-ear crimp vs swaged ring, at 25/50 mm lengths.
  Record pull-out force and whether failure is slip, yarn break at
  the clamp edge, or plug failure. Pass criterion for design use:
  failure by yarn break away from the edge, or pull-out ≥ 2× working
  load.
- **E2 — Potted sleeve pull-out.** PET vs UHMWPE sleeve, fanned vs
  unfanned, epoxy in a 14° included-angle cone socket [13][14].
  Tests the wetting hypothesis of Section 5 directly.
- **E3 — Home splice efficiency.** Spliced eyes in the actual tendon
  cordage vs the cordage's rated strength; verify the 90% planning
  figure [6] in our hands, and measure slack-creep over 1,000
  load/unload cycles with and without lock stitching [3].
- **E4 — Finish durability.** Whipped vs heat-sealed vs heat-shrunk
  PET sleeve ends through 10,000 flex cycles; measure fray length.
  Finishing is a wear item and should have a number.
- **E5 — Clamp-edge bladder damage.** Pressurised bladder under each
  E1 clamp type, cycled to leak; section and photograph the sealing
  edge [10]. Seal life, not just pull-out, sizes the clamp.

## 8. What the `.braid` spec should carry (v1 fields)

Termination is currently invisible to `docs/braid-spec.md`, which
specifies finished length without saying how much of it is termination.
Proposed optional fields, per end:

```json
"termination": {
  "type": "splice_eye | clamp_plug | crimp | swage | potted_socket | capstan_wrap | none",
  "finish": "whipped | seized | lock_stitched | heat_sealed | heat_shrink | taped",
  "termination_length_mm": 50,
  "active_length_mm": 350,
  "efficiency_assumed": 0.9,
  "efficiency_basis": "manufacturer | measured | assumed",
  "proof_load_n": 1000,
  "hardware": "free-text fitting identifier"
}
```

Design rules that go with the fields:

1. `active_length_mm + termination lengths = finished length`; the
   simulator's geometry applies to the active length only, matching
   how Festo defines nominal length between connections [9].
2. `efficiency_assumed` defaults by type from this note (splice 0.9
   [6], knot 0.4–0.5 [6], clamp/potted *no default* — must be
   measured or explicitly assumed), and the validator warns when a
   load-bearing design uses an assumed efficiency.
3. A finish is required on every cut end, independent of termination
   type (Section 2).
4. Bury/wrap length allowances (splice fid lengths [5], capstan turns
   [16], sleeve expansion shortening 2–3% [4]) are computed and
   reported, so yarn-length estimates stop silently omitting ends.

## 9. Gaps

- **G1.** No standalone pull-out force for any McKibben sleeve fitting
  (carried from the sleeve deep dive, G13). E1/E5 address it.
- **G2.** No pull-out data for potted braided *sleeve* in any fibre;
  wire-rope 100% efficiency [12] and the aramid patent [14] are
  analogies, not data. E2 addresses it.
- **G3.** No published efficiency for heat-shrink or adhesive-lined
  heat-shrink on braid; assumed zero for load until measured.
- **G4.** Splice efficiency figures are maker-procedure figures [5][6];
  small-diameter (2–4 mm) tendon cordage spliced by hand is
  unmeasured. E3 addresses it.
- **G5.** Capstan μ for our yarn/post pairs is unmeasured; Section 6
  spans μ = 0.05–0.3 illustratively. A one-afternoon friction sled
  test would pin it.
- **G6.** Long-term creep of clamped/potted terminations under
  sustained pretension (a body at rest still loads its tendons) has
  no data found in any source above.

## Sources

1. Samson, double-braid Class II eye splice instructions (whipping
   Method I, seizing Method II, lock stitching):
   https://www.samsonrope.com/docs/default-source/splice-instructions/db_class2_eye_splice_modified-for-amsteel_ii_plus_and_warpspeed_ii_3_sd_web.pdf?sfvrsn=66bcf7d2_2
2. Whipping length practice (one to one-and-a-half diameters):
   https://howhaven.com/guides/how-to-whip-the-end-of-a-rope/
3. Lock-stitching purpose and counts (secondary summary of maker
   sheets): https://nauticalninja.com/sailing_guides/knots/whippings/lock-stitching-a-splice
4. Techflex braided sleeving termination tips via WireCare (tape
   before cutting, heat-shrink termination, 2–3% expansion
   shortening): https://www.wirecare.com/manufacturers/techflex/flexo-stainless-steel
5. Samson, 12-strand Class II end-for-end splice (90–100% retention):
   https://www.samsonrope.com/docs/default-source/splice-instructions/12strand_c2_end_for_end_web.pdf?sfvrsn=25bec1f7_10
6. Marlow Ropes, rope strength and how to retain it (knot 50/40/30%,
   splice ~90%): https://www.marlowropes.com/news/rope-strength-and-how-retain-it/
7. Marlow Ropes, splicing instructions (splice ≤10% loss, knot loss
   mechanism, eye throat angles):
   https://www.marlowropes.com/performance/splicing-instructions/
8. Samson, rope care and splicing (splice maintains 100% in most
   cases; ratings measured spliced):
   https://www.samsonrope.com/resources/rope-care
9. Festo Fluidic Muscle DMSP catalogue (crimped sheath, integrated
   adapters, nominal length definition):
   https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/Documentation/2011/EN/DMSP-MAS_EN.PDF
10. Liu, Abrar & Realmuto, "Modular and Reconfigurable Body Mounted
    Soft Robots," RoboSoft 2024 (clamp bladder damage; self-sealing
    end-cap, 620 kPa / 8 h leak test):
    https://buildingstrength.org/wp-content/uploads/sites/542/2024/09/Modular_and_Reconfigurable_Body_Mounted_Soft_Robots-1.pdf
11. Woods et al., fatigue life testing of swaged pneumatic artificial
    muscles, J. Intell. Mater. Syst. Struct. 2012 (swaging for smooth
    distributed clamping; abstract/record read):
    https://www.academia.edu/6832636/fatigue_life_testing_of_swaged_pneumatic_artificial_muscles_as_actuators_for_aerospace_applications
12. Nelson Wire Rope, resin socket pouring (termination efficiencies:
    resin/swaged 100%, wedge/clips ~80%, wire rope):
    https://nelsonwirerope.com/services-socket-pouring
13. Resin socketing practice (cone wedge mechanism, included angle in
    low teens, cleaning): https://www.niteck.com/en_US/blog/wire-rope-2/post/resin-socketing-temperature-cure-and-pull-out-testing-88
14. US4184784A, termination of aramid fibre ropes/cables (separated
    fibres, resin, tapered wedge collar):
    https://patents.google.com/patent/US4184784A/en
15. "Improving Adhesion of UHMWPE with Epoxy Matrix by Reactive Ion
    Etching," ACS Appl. Mater. Interfaces 2025 (inert surface, low
    interfacial shear, plasma +143–181%):
    https://pubs.acs.org/aamick/article/17/42/58609/3641109/Improving-Adhesion-of-UHMWPE-with-Epoxy-Matrix-by
16. Capstan equation, T_load = T_hold · e^(μβ):
    https://en.wikipedia.org/wiki/Capstan_equation
