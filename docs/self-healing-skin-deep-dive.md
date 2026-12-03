# Self-Healing Skin — Deep Dive

**Date:** 2026-12-03 (Thu — skin / power / thermal rotation)
**Status:** Research synthesis. No self-healing skin is a Xynthetix
dependency yet; this doc settles what the literature actually supports
and what has to be tested in-house.
**Parent doc:** `docs/skin-systems-survey.md` §5 gave self-healing
~40 lines and a "lab-only, nothing buyable" verdict. That verdict
still holds for products. The science underneath it has moved a lot
since 2017, and this doc is the update.

**Reading rule:** "healing efficiency" means different things in
different papers — % of tensile strength recovered, % of elongation,
% of toughness, or % of *functional* performance (a gripper gripping
again). Every number below says which one it is. Where a paper does
not report a number, this doc says so instead of borrowing one from a
neighbouring paper.

## Key findings (up front)

1. **Room-temperature autonomous healing at useful strength is now
   published, repeatedly — but mostly in polyurethanes, not
   silicones.** A 2025 multi-block PU heals to ~100% at room
   temperature in 12 h at 16.26 MPa tensile and 3,301% elongation
   (Mater. Horiz. 2025). A 2024 PCL polyurethane e-skin heals
   completely at room temperature at 30–34 MPa fracture strength
   (Nat. Commun. 2024). The silicone-specific frontier is thinner:
   the best quantified silicone case is a 2025 Fe³⁺/indole siloxane
   at 2.86 MPa / 487% / 99% healing at room temperature in 8 h
   (J. Mater. Chem. A 2025).
2. **Against the skin baselines, most silicone self-healers are
   weak.** Ecoflex 00-30 is 1.38 MPa tensile; Dragon Skin 10/20 is
   3.3–3.8 MPa (survey §1, from Smooth-On datasheets). Published
   self-healing silicones cluster at 0.1–0.9 MPa — a disulfide
   silicone at 0.15–0.23 MPa needs 150 °C to heal (Huang 2021), and
   an imine–boroxine PDMS heals ~100% at room temperature but at
   only 0.11 MPa (Polymers 2023). The gap is a silicone that is
   simultaneously skin-soft (Shore 00-30…10A), ≥1.4 MPa tensile, and
   >80% room-temperature healing. The 2025 siloxane is the closest
   published candidate — and its Shore hardness is unreported.
3. **Real robots have healed in service — offline.** Terryn's
   Diels–Alder gripper, hand, and pneumatic muscles (2017) survived
   9.5 mm scalpel cuts and overpressure perforations and recovered
   98–99% of function after an 80 °C bake. A DLP-printed gripper
   and crawler (Yuan 2026) recovered 94.5% / 87.5% of *functional*
   performance after 24 h at room temperature. Nobody has yet shown
   a robot healing autonomously while continuing to work.
4. **Nothing buyable is a robot skin.** Dow's SYLGARD 527 gel is
   sold and Dow calls gels self-healing — but that means a probe
   track re-closes, not that a cut panel rejoins. Heat-activated
   automotive coatings and screen-protector films heal surface
   scratches only. One small-vendor "self-healing silicone rubber"
   listing is unverified and, at Shore D 30–40, far too hard anyway.
5. **The two experiments this programme actually needs are cheap
   and unanswered in the literature:** (a) does any self-healing
   chemistry survive contact with platinum-cure silicone — zero
   published data; (b) does healing work after fatigue damage —
   zero published data. Both are bench tests, not literature
   questions. They are specified in §7.

## 0. Baselines — what a candidate has to beat

From the skin survey (Smooth-On datasheets, already verified):

| Material | Shore | Tensile | Elongation | Tear (Die B) |
|---|---|---|---|---|
| Ecoflex 00-30 | 00-30 | 1.38 MPa (200 psi) | 900% | 38 pli |
| Dragon Skin 10 FAST | 10A | 3.3 MPa (475 psi) | 1,000% | 102 pli |
| Dragon Skin 20 | 20A | 3.8 MPa (550 psi) | 620% | 120 pli |

Two evidence gaps run through the whole self-healing literature and
matter more than any single number in it: **Shore hardness is almost
never reported** for self-healing elastomers, so "skin-soft" cannot be
verified from tensile/modulus alone; and **tear strength is never
reported** — no Die B / trouser-tear number was found for any
self-healing elastomer in this pass. A skin spec needs tear; the
literature gives tensile/elongation only.

## 1. Mechanisms — what heals, how well, how fast, at what temperature

### 1.1 Hydrogen bonding / supramolecular

The founding result is Tee et al. (Bao group), *Nat. Nanotechnol.*
2012: a supramolecular polymer with nickel microparticles, conductivity
tunable to 40 S/cm, restored to ~90% conductivity after 15 s of healing
and with mechanical properties completely restored after ~10 min, at
ambient conditions, repeatably (DOI: 10.1038/nnano.2012.192).
Cordier et al., *Nature* 2008, is the founding elastomer: H-bonded
chains and cross-links, recoverable extensibility of several hundred
percent, cut samples repaired by simply pressing the faces together at
room temperature, repeatably (DOI: 10.1038/nature06669). Neither paper
reports a tensile strength — these are conductive composites and
proof-of-concept elastomers, not structural skins.

The mechanism's most Xynthetix-relevant result is Cooper et al.,
*Science* 2023: two dynamic polymers with *immiscible* backbones
(PDMS + PPG) but *identical* dynamic H-bonds give strong interlayer
adhesion and autonomous realignment of layers during healing, by
interfacial-energy minimisation. Thin-film pressure sensors,
magnetically assembled soft robots, and underwater LED circuits were
demonstrated; healing takes up to a week at room temperature, ~24 h
at 70 °C (DOI: 10.1126/science.adh0619). This is the only paper found
where a multilayer sensor stack heals with correct layer registration
— directly relevant to bonding a self-healing skin to a tactile layer
(§6).

### 1.2 Diels–Alder (thermo-reversible covalent)

Terryn et al., *Sci. Robot.* 2017, is the canonical robot demo and
was read in full (DOI: 10.1126/scirobotics.aan4268). Furan–maleimide
DA polymers, non-autonomous: healing needs heat — 80 °C (one protocol
78 °C for 2 h; another 80 °C for 40 min then slow cooling to 25 °C),
then 24 h at 25 °C for near-complete recovery. Damage healed: scalpel
cuts up to 9.5 mm in inflated cell walls and perforations from
overpressure, with 98–99% functional recovery and "no weak spots" at
the scar; healing repeated many times, with storage/loss moduli
dropping slightly after 6 cycles and glass transition unchanged. The
soft DA variant has Young's modulus 67 kPa — softer than Ecoflex
00-30's 100% modulus of ~69 kPa, genuinely skin-soft — but **no
tensile strength at break is reported in the paper**, so do not quote
one. A manufacturing bonus the paper demonstrates:
"shaping-through-folding-and-self-healing" — DA sheets folded and
bonded into 3D actuators, and parts with different mechanical
properties healed together. The companion paper (Terryn et al., *IEEE
Robot. Autom. Lett.* 2018) puts the same membrane on a pleated
pneumatic artificial muscle: relatively large cuts completely healed
by mild heat treatment, repeatably (DOI: 10.1109/LRA.2017.2724140).

The price of DA chemistry at room temperature is time: a separate
room-temperature-healing DA gripper cited in Yuan 2026 needed 14 days
at 25 °C for 97% recovery. And an oven is a service event — the robot
comes out of service to be baked. A Joule-heating variant exists
(DA elastomer + 20 wt% carbon black heater in a finger actuator, ~full
performance recovery at 90 °C in 15 min with no external oven, cited
in Yuan 2026) — the direction that would make DA healing field-usable.

### 1.3 Disulfide exchange

Rekondo et al., *Mater. Horiz.* 2014, is the founding room-temperature
disulfide elastomer: aromatic disulfide metathesis in cross-linked
poly(urea-urethane), catalyst-free, autonomous at room temperature.
Ultimate tensile 0.81–0.84 MPa, elongation at break 3,100 ± 50%;
healing 58.6% (1 h), 80.5% (2 h), 94.3% (12 h) at room temperature
(DOI: 10.1039/C3MH00061C). Enormous extensibility, weak in absolute
strength.

The silicone version is worse: Huang et al., *Polymers* 2021,
disulfide-linked silicone elastomers via thiol oxidation coupling —
best variant 0.23 MPa tensile / 218% elongation, healing >70% only at
150 °C for 2 h or UV for 30 min (DOI: 10.3390/polym13213729, PMC
full text read). At 0.15–0.23 MPa it is ~6–9× weaker than Ecoflex
00-30 and needs an oven. Worst trade-off in the silicone set.

The disulfide story changes when a second dynamic bond is added.
A 2024 *Nature Communications* PCL polyurethane combines aromatic
disulfide with UPy quadruple H-bonding: SHP-1 fracture strength
34 MPa, toughness 78.5 MJ/m³, stretch >6×; the ionic-conductor
version SHIC-1 is 30 MPa / 87.3 MJ/m³ / 850% stretch — "highest
values reported among self-healing ionic conductors to date" — and
heals completely at room temperature when the DS:UPy ratio is right
(too much UPy kills healing). Scar disappearance is shown after
room-temperature healing for 2 days; a notched 0.001 kg film lifts a
6 kg dumbbell (DOI: 10.1038/s41467-024-53957-0, read in full). This is
a polyurethane, not a silicone, and no Shore hardness is reported —
but it is the proof that the strength/healing trade-off is a design
problem, not a law of nature.

### 1.4 Boroxine / boronic ester (B–O)

Lai et al. 2018 (via the Biomimetics 2023 review; original not opened
— verify before citing the number) report a dynamic boroxine
cross-linked silicone rubber at 10 MPa tensile, Young's modulus
182 MPa, healing initiated by water or a Lewis base. Strong, very
stiff — not skin-soft; water-triggered, not autonomous-dry.

The soft end of the same chemistry is an imine–boroxine PDMS
(*Polymers* 2023): cut in two, rejoined, room temperature 10 min
withstands twisting/bending and holds 200 g at the cut; crack "almost
completely disappeared" after room temperature 2 h; tensile recovery
essentially complete at 2 h — but original tensile is only 0.1082 MPa
at 349.5% elongation (PMC10458376). A transparent variant (*Polymers*
2024, 16(9), 1262) heals 96.3% after room temperature 3 h with no
pressure or heating; tensile strength is not stated in the abstract
(DOI: 10.3390/polym16091262).

### 1.5 Metal–ligand coordination

Burnworth et al., *Nature* 2011: metallo-supramolecular polymers
(Mebip ligands, Zn²⁺/La³⁺) healed by UV light, 320–390 nm at
950 mW/cm², two 30 s exposures, restoring original toughness in
350–400 µm films cut 50–70% deep, repeatably at the same location
(DOI: 10.1038/nature09963). Light converts locally to heat (~220 °C
at the surface), dissociating the metal–ligand motifs; healing can in
principle occur under load and is localisable to the defect. Thin
films, not a bulk skin — but the only light-triggered mechanism with
hard numbers, and the film thickness is thinner than our 2–3 mm skin
target.

The best quantified silicone case in this whole pass is metal–ligand
too: a 2025 *J. Mater. Chem. A* siloxane with Fe³⁺ + indole,
synergistic complexation + cation–π interactions — tensile 2.86 MPa,
elongation 487%, adhesion 923 kPa, healing efficiency 99% (98.82%
stress, 99.30% strain after room temperature 8 h); with silver
nanowires it reaches 70.83 dB EMI shielding (DOI:
10.1039/D5TA03799A, abstract + article read). 2.86 MPa beats Ecoflex
00-30's 1.38 MPa and sits just below Dragon Skin's 3.3–3.8 MPa. No
Shore hardness is reported, so "skin-soft" is unproven for it, and
the Fe³⁺ content raises cure-compatibility questions (§6). Other
metal–ligand silicones in the Kowalewska 2024 review reach 8.8–10 MPa
tensile (Fe³⁺/Zn-coordinated PDMS) — strong, with healing conditions
varying by system.

### 1.6 Vitrimers (dioxaborolane silicone)

Menasce et al., arXiv:2311.05633 (2023) → *Adv. Mater.* 2024, 36,
2306494, read in full: dioxaborolane dynamic bonds in silicone make a
self-healing vitrimer; a conventional covalent network makes a
creep-resistant elastomer; combined as architectured (layered)
DIW-printed parts, a bilayer of 50% vitrimer / 50% elastomer recovers
~40% of initial strength in 5 min and ~90% within 24 h at room
temperature after cutting the healable layer. Creep was tested at
0.2 MPa for 90 min — the point of the architecture being that pure
vitrimers creep under sustained load. Absolute tensile strength and
Shore hardness sit in the figures and were not extracted in this pass;
pull them from *Adv. Mater.* 2024, 36, 2306494, Fig. 3 before citing
strength claims. Follow-up: Menasce et al., *ACS Appl. Mater.
Interfaces* 2024, 16(50), 69919–69928 — DIW-printed strong,
room-temperature-reprocessable silicone vitrimers (dioxaborolane +
silica filler); abstract read, headline strength numbers not in the
abstract. The authors filed a patent on this work, and co-author
A. R. Studart co-founded Spectroplast AG, which commercialises printed
silicone parts — the closest thing to a commercial path for
self-healing silicone. Menasce's ETH doctoral thesis (2023, open
access, DOI: 10.3929/ethz-b-000633092) is the full treatment.

### 1.7 Other mechanisms (brief)

- **UPy H-bonding silicone** (Ogliani et al., *RSC Adv.* 2018, 8,
  8285): thermoplastic, recyclable; healing triggered by oven heating
  or by Fe₃O₄ particles + alternating magnetic field; healing
  efficiency ηε = 56–78%, ησ = 66–70% — below the 80% bar.
  Specimens ~0.7 mm thick (thin-film relevant).
- **Ionic-bond silicone** (*Chem. Eng. J.* 2021): transparent,
  hydrolysis-resistant, thiol-ene UV cure + carboxyl/amido thermocure;
  healing efficiency 97%, repeatable many times; reprocessing recovers
  90% of virgin strength; transmittance >90% visible. Healing
  temperature/time not in the abstract — needs full text.
- **Siloxane equilibrium ("living" silicones):** anionic ring-opening
  of D4/bis-D4/tris-D4 gives dynamic restructuring; optimal
  formulations reportedly "recover from damage in up to just a few
  seconds at RT", air-stable. Secondary via the Biomimetics 2023
  review — verify before citing.
- **Hindered urea silicone:** heals cuts *and* recovers dielectric
  properties after electrical breakdown; η >95%, recycling >90%,
  healing at 90 °C (via the Biomimetics 2023 review).
- **Imine PDMS:** 80% optical transmission, ε ≈ 700%, η = 53% at
  1 min, 100% at 1 h, heals in water even below −20 °C (via the
  Biomimetics 2023 review).

### 1.8 Mechanism comparison table

| Mechanism | Best example | Tensile | Elongation | Healing | Temp / trigger | Cycles shown |
|---|---|---|---|---|---|---|
| H-bonding (supramolecular) | Tee/Bao 2012 | n/r (conductive composite) | n/r | ~90% conductivity 15 s; mechanics ~10 min | RT autonomous | Repeatable |
| H-bonding, multilayer | Cooper 2023 | n/r in abstract | n/r | Functional recovery | RT up to 1 wk; 70 °C 24 h | Lab demo |
| Diels–Alder | Terryn 2017 | n/r (E = 67 kPa) | n/r | 98–99% functional | 80 °C + 24 h RT | 6+ |
| Diels–Alder, DLP | Yuan 2026 | 3.51 MPa | 454% | 94.5% gripper / 87.5% crawler | RT 24 h (or 70 °C 1 h) | 1 cut each demo |
| Disulfide (PU) | Rekondo 2014 | 0.81–0.84 MPa | 3,100% | ~94% (12 h) | RT autonomous | Repeatable |
| Disulfide (silicone) | Huang 2021 | 0.15–0.23 MPa | 85–218% | >70% | 150 °C 2 h or UV 30 min | n/r |
| Disulfide + UPy | Nat. Commun. 2024 | 30–34 MPa | 700–850% | Complete (scar gone RT 2 d) | RT autonomous | n/r |
| Boroxine (silicone) | Lai 2018 | 10 MPa (E = 182 MPa) | n/r | Initiated by water/Lewis base | Water-triggered | n/r |
| Imine + boroxine (PDMS) | Polymers 2023 | 0.11 MPa | 350% | ~100% | RT 2 h | Multiple reprocess |
| Metal–ligand (light) | Burnworth 2011 | n/r (thin film) | n/r | Full toughness restored | UV 2×30 s | Repeatable same spot |
| Metal–ligand (siloxane) | J. Mater. Chem. A 2025 | 2.86 MPa | 487% | 99% | RT 8 h | n/r |
| Vitrimer (dioxaborolane silicone) | Menasce 2024 | in figures | in figures | ~90% | RT 24 h (40% in 5 min) | n/r |
| UPy silicone | Ogliani 2018 | in Table S2 | n/r | 66–70% stress | Oven or magnetic-field heating | Multiple reprocess |
| PU multi-bond | Mater. Horiz. 2025 | 16.26 MPa | 3,301% | ~100% | RT 12 h | n/r |
| PU 2D polyamide | Small 2025 | 54.6 MPa | 705% | 98.9% / 97.9% RT 48 h | 50 °C 9 h / RT 48 h | Recyclable |

n/r = not reported in the source as read. PU rows are included because
the trade-off analysis needs them — they are NOT silicones.

## 2. The trade-off — skin-soft AND >80% healing?

**Direct answer: yes, it exists — but the cleanest examples are
polyurethanes, and the silicone examples are either weak or
incompletely reported.**

- **Skin-soft + >80% room-temperature healing, silicone:** Terryn's
  DA material at 67 kPa Young's modulus is the softest verified case
  and heals 98–99% functionally — but it needs 80 °C, and its tensile
  strength is unreported. Cooper's PDMS/PPG multilayer is
  silicone-based and heals autonomously at room temperature (slow: up
  to a week; 24 h at 70 °C) — tensile strength unreported in the
  abstract. The 2025 Fe/indole siloxane (2.86 MPa, 487%, 99% RT 8 h)
  is the best *quantified* silicone case and beats Ecoflex on tensile
  — but no Shore hardness is reported, so "skin-soft" is unproven.
- **Skin-soft + >80% healing, any elastomer:** the 2024/25
  room-temperature polyurethane (12.9 MPa, 1,243%, 99.64% toughness
  in 30 min RT) and the 2025 Mater. Horiz. PU (16.26 MPa, 3,301%,
  ~100% RT 12 h) clear the healing bar with huge strength margins —
  but they are PUs, not silicones, and again no Shore hardness is
  published. A 16 MPa PU is almost certainly harder than Shore 10A;
  hardness is simply not the metric these papers optimise.
- **The pattern in the data:** silicone self-healers cluster at
  0.1–0.9 MPa tensile (Huang 0.15–0.23; imine–boroxine 0.11; a
  self-healing silicone sensor substrate at 0.41 MPa / 869% / 96.09%
  at 80 °C 6 h). The strong self-healers (12–55 MPa) are all PUs.
  The gap is a **silicone** that is simultaneously soft
  (Shore 00-30…10A), ≥1.4 MPa tensile, and >80% room-temperature
  healing. The 2025 siloxane (2.86 MPa) is the closest published
  candidate.
- **Best single counter-example to "healing costs strength":** Small
  2025, 2D polyamide in poly(urethane-urea): 54.6 MPa, 705%,
  116.7 MJ/m³, 98.9% healing at 50 °C 9 h, 97.9% at room temperature
  48 h (PMID: 39668450). And arXiv:1706.00501 (2017): a hybrid
  covalent + H-bond elastomer with fracture energy 13,500 J/m²
  (natural-rubber class) and recovered tensile strength 4 MPa at room
  temperature. Both are PUs, not skin-soft.

The honest reading: the field has solved "strong + self-healing" and
has solved "soft + self-healing, with heat", but has not yet published
a silicone that is soft, strong enough to be a skin, *and*
room-temperature self-healing with the Shore hardness to prove the
softness. That is the gap a Phase 1 experiment programme should aim
at — not a reason to dismiss the field.

## 3. Robot demos that healed in service (not just coupons)

1. **Terryn 2017 — the canonical demo.** Soft gripper (handles a
   rubber duck, mandarin oranges, cherry tomatoes), soft hand,
   pleated pneumatic artificial muscles — all built entirely from DA
   self-healing elastomer, all cut/perforated in testing and healed to
   98–99% function. Damage was realistic (scalpel cuts, overpressure
   perforations), not just coupon rejoins. The limitation is the oven:
   the robot must be taken out of service and baked.
2. **Yuan 2026 — DLP-printed gripper + crawler.** Vinylogous-urethane
   cross-linkers, DLP-printed soft robots with air chambers;
   elastomer 3.51 ± 0.1 MPa / 454 ± 56%. Cut in half, room temperature
   24 h → gripper 94.5% and crawler 87.5% healing efficiency,
   averaged across static + dynamic functional indicators (not just
   tensile). Also healable at 70 °C for 1 h. First 3D-printed
   self-healing soft robots with quantified *functional* (not just
   tensile) recovery (DOI: 10.1002/advs.202516901, read in full).
3. **Nat. Commun. 2024 — self-healing e-skin + soft gripper.** Fully
   self-healing multimodal sensors + a gripper that "autonomously
   recovers from mechanical damage". Scar disappears after room
   temperature 2 days.
4. **Cooper 2023 — multilayer thin-film pressure sensors +
   magnetically assembled soft robots + underwater LED circuits.**
   Functional healing of devices, with layer realignment — the only
   multilayer-device demo.
5. **Takeuchi/Kawai 2022 — living skin on a robot finger, *Matter*
   5, 2190–2208.** Collagen + human dermal fibroblasts cast around a
   3-joint finger (3-day dermis culture), keratinocyte epidermis
   (2 more weeks). A wound was repaired by grafting a collagen sheet;
   sealed and adhered after 1 week and withstood repeated joint
   motion. Water-repellent, low adhesion — but "much weaker than
   natural skin", needing constant nutrient supply/waste removal, no
   blood vessels. Proof of concept on one finger, not a body
   (DOI: 10.1016/j.matt.2022.05.019). Commentary: Rafsanjani et al.,
   *Matter* 2023, "Giving life to robotic skins"
   (arXiv:2301.02295).
6. **ETH printable polar silicone strain sensor in a soft robotic
   finger** (ETH Research Collection): nitrile-functional
   polysiloxane, heals at 75 °C for 10 min, 30× the sensitivity of
   PDMS sensors, sensor performance "nearly unaltered" after healing;
   bending angle validated by motion capture. A sensor that heals *in
   a robot finger* — small scale, but the closest to our sensor-layer
   use case.
7. **Shepherd et al. (cited in Yuan 2026 intro):** polyaramid-fibre-
   filled silicone pneumatic gripper sealing a needle puncture by
   material adhesion — early (2013-era) extrinsic-ish approach;
   original not verified in this pass.

**Honest summary:** no self-healing robot has healed *autonomously
while continuing to work* — every demo heals offline (oven,
room-temperature wait of hours–days, or a graft). The 2025 review
(Kashef Tabrizian, Terryn & Vanderborght, *Adv. Intell. Syst.* 2025,
7(8), 2400790) formalises why: damage detection, cleaning, closure,
stimulus-triggered healing, and assessment are five separate phases,
and no system does all five autonomously yet (DOI:
10.1002/aisy.202400790, PMC full text).

## 4. What changed in 2024–2026

1. **Yuan et al., *Adv. Sci.* 2026** (received Aug 2025) — first
   DLP-printed self-healing soft robots with quantified *functional*
   recovery (94.5%/87.5%), 3.51 MPa / 454%. The manufacturing story
   (printable self-healing robots) is new; the chemistry
   (vinylogous urethane) is thermally triggered.
2. **Kashef Tabrizian et al. 2025** — the five-phases review above;
   the doc's §3 structure borrows its framing.
3. **Nat. Commun. 2024 e-skin (15, 9763)** — the strength/healing
   combination (30–34 MPa + room-temperature healing) is the best in
   the e-skin class and the first to demo a self-healing soft gripper
   from the same material set.
4. **2025 PU wave:** 16.26 MPa / 3,301% / ~100% RT 12 h (Mater.
   Horiz., DOI: 10.1039/D5MH00022J); 2.86 MPa siloxane / 99% RT 8 h
   (J. Mater. Chem. A, DOI: 10.1039/D5TA03799A); 54.6 MPa / 97.9% RT
   48 h (Small, PMID: 39668450); 12.9 MPa / 99.64% toughness RT
   30 min (ScienceDirect, S2352940724004086 — see Sources). The
   room-temperature-healing strength frontier moved roughly an order
   of magnitude past the 2017 state of the art — but almost entirely
   in polyurethanes.
5. **Commun. Mater. 2025, 3D-printed self-healing multi-sensory
   e-skin** (DOI: 10.1038/s43246-025-00839-7) — deep-eutectic-solvent
   organogel, detects strain + damage + temperature + humidity
   selectively (98% classification accuracy via RNN), recovers 97%
   of Young's modulus after damage, works −20 °C to 50 °C for at
   least 2 weeks. Organogel, not silicone — but the multi-sensing +
   healing combination is the direction of travel.
6. **Menasce 2024 ACS AMI silicone vitrimers** — the
   silicone-specific 2024 advance: strong, room-temperature-
   reprocessable, DIW-printable; patent filed; Spectroplast link.
7. **2026 (Mar): polyisoprene thiol-ene, *ACS Polym. Au* 2026** —
   L-cysteine thiol-ene functionalised cis-1,4-polyisoprene;
   PI-LC-30: 100% toughness recovery at room temperature, recyclable
   by acid hydrolysis. A 2026 data point that room-temperature +
   100% healing now extends to diene rubbers.
8. **arXiv is nearly empty on this topic** (checked 2026-12-03):
   the only recent arXiv hits are Menasce 2023, the 2017
   tough-elastomer paper, and "Giving life to robotic skins" (2023).
   The field publishes in journals, not on arXiv.

## 5. Commercial availability — what is actually buyable

The survey's "nothing buyable as self-healing robot skin" still holds.
What IS buyable:

| Product | What it is | Healing claim | Why it is not a robot skin |
|---|---|---|---|
| **Dow SYLGARD 527 A&B silicone dielectric gel** | 2-part PDMS gel, 1:1, 465 cP, gel hardness 113 g, penetration 55 mm/10 | Dow's own dielectric-gels datasheet: gels "retain much of the stress relief and self-healing qualities of a liquid while providing the dimensional stability of an elastomer"; "self-healing: the gel recovers after a probe or needle passes through it" (distributor summary of Dow TDS) | A gel, not a structural elastomer; no tensile strength; it re-closes around a probe, it does not rejoin a cut skin panel. Buyable in 0.9/7.2/36.3 kg kits. |
| **Feynlab Self Heal Plus** | Automotive ceramic coating, memory polymer + ceramic, 10 µm/layer, 9H hardness, 7-year warranty | Heat-activated (~60 °C / 140 °F, sunlight): fine scratches and wash marring disappear; "original self-healing ceramic coating", 10+ years in the field | Hard coating for clear-coated car paint only; heals *surface scratches*, not cuts; not an elastomer. |
| **Screen-protector films** (Skinomi TechSkin, ArmorSuit MilitaryShield, IQ Shield LiQuidSkin, ZAGG) | TPU films with "self-healing layer" | Minor surface scratches disappear over time | Cosmetic scratch recovery in a thin film; no structural healing data; marketing claims, no datasheet numbers. |
| **CD BioSustainable "Self-healing Silicone Rubber" SHM-0003** | Small-vendor catalog listing (Shirley NY): disulfide silicone, sheet 1–10 mm | Listed: healing 82–90%, 60–100 °C, 20–50 min; tensile 8–15 MPa; elongation 300–500%; **Shore D 30–40**; −60 to 200 °C | ⚠️ **Unverified vendor**: single catalog page, no independent datasheet, no test standard named; Shore D 30–40 is far too hard for skin anyway; the 8–15 MPa tensile at Shore D 30–40 is plausible for a hard rubber but the healing numbers are uncorroborated. Do NOT cite as a product fact without a direct vendor contact + TDS. |
| **Spectroplast AG** (ETH spin-out) | Commercial printed-silicone parts | Co-founder is Menasce's co-author; company "commercialises printed silicone parts" (ACS AMI 2024 conflict statement) | No self-healing silicone product listed; a company to watch, not a supplier. |

Also surfaced and deliberately excluded: a Dow patent-family product
class ("self-lubricating silicone elastomer", US20220169856A1) — **not**
self-healing; do not confuse the two. Autonomic Materials
(microcapsule coatings) was searched for but no current product page
was verified in this pass — do not list it as buyable.

## 6. Compatibility with a Xynthetix skin stack

### 6.1 Thin casting (2–3 mm)

Positive evidence: Ogliani 2018 tested ~0.7 mm specimens; Burnworth
2011 healed 350–400 µm films; Cooper 2023 built thin-film
(micron-scale layers envisioned) sensors; Menasce/Yuan printed
thin-walled air chambers. Thin sections are the *normal* test geometry
in this literature — 2–3 mm is thick by these papers' standards, not
thin. Negative/unknown: no paper reports healing efficiency as a
function of sample thickness. Flag as an untested curve (like the
survey's G1).

### 6.2 Bonding to a tactile sensor layer

- **Positive:** Cooper 2023 — immiscible PDMS/PPG layers with
  identical H-bonds give strong interlayer adhesion *and* autonomous
  realignment; conductive/dielectric/magnetic particles stay in their
  own layers (minimal interdiffusion). The Nat. Commun. 2024 e-skin
  integrates sensors *in* the self-healing matrix (multimodal
  strain/temperature sensors + electrodes, all self-healing). A 2023
  *ACS Sustainable Chem. Eng.* sensor (DOI:
  10.1021/acssuschemeng.3c02168): self-healing silicone substrate
  (1.73 MPa, 93% healing) + CNT conductive layer, gauge factor 1198,
  129 ms response, "excellent adhesion of the conductive layer upon
  the substrate".
- **Negative (important):** a silicone/carbon-black tape strain sensor
  healed at room temperature after cutting, but the **gauge factor
  collapsed from 34.6 to 2.0** and the healed sensor **broke after
  18% strain** (vs 50% pristine), over 150 stretch-release cycles.
  Sensing *function* can survive healing while sensing *performance*
  degrades sharply. Any claim about "healing restores sensing" must
  carry this counterexample.
- **Platinum-cure silicone contact: no published data found** on
  whether any self-healing chemistry survives contact with, or bonds
  to, platinum-cure silicone (Ecoflex/Dragon Skin), or on cure
  inhibition in either direction. The self-healing silicones in the
  literature are *synthesised* silicones (thiol-ene, condensation,
  etc.), not commercial addition-cure kits. This is a first-order
  experimental gap: a patch test (self-healing silicone cast against
  cured Dragon Skin; Dragon Skin cast against cured self-healing
  silicone) is cheap and decisive. Flag as a doc action item, not a
  literature answer.
- **Adhesion as a feature:** the Langmuir 2021 silicone (DOI:
  10.1021/acs.langmuir.1c02356) heals 98.1% at room temperature 5 h
  and 96.4% in water 5 h, with "stable and high adhesion" to
  metals/non-metals in acid (pH 1), alkali (pH 12), salt water, and
  petroleum ether. Adhesion is a *designed* property in several of
  these materials (also the 2025 Fe/indole siloxane, 923 kPa adhesion)
  — bonding to a sensor layer is plausible, but must be tested per
  chemistry.

### 6.3 Repeated flexing / fatigue

- **Best direct evidence:** a fatigue-resistant + self-healing PU
  (*Colloids Surf. A*, 2024): 7.38 MPa, 1,159% elongation,
  42.91 MJ/m³; **stress retention "almost unchanged" after 1,000
  stretch–release cycles at 100% strain**; 98% healing at 80 °C for
  2 h; a CNT/PU sensor built from it "remains in operation after
  repair".
- **Modelling:** "Network alteration of cyclically loaded elastomers
  mediated by dynamic bonds" (*J. Mech. Phys. Solids*, 2023) —
  fatigue tests up to 10,000 cycles on a dynamic-bond elastomer;
  dynamic bonds let chains release strain energy and reconfigure,
  which is the mechanism *behind* fatigue resistance in these
  networks.
- **Self-recovery/anti-fatigue:** Drozdov & Christiansen 2018 —
  supramolecular elastomers show rapid stress relaxation (minutes),
  self-recovery (plastic strain decreases with time after cyclic
  loading), and *anti-fatigue* (maximum stress *increases* with cycle
  number when recovery intervals are allowed).
- **Healing after fatigue damage specifically:** no paper found that
  fatigues a sample to crack initiation and *then* measures healing
  efficiency as a function of prior cycles. The literature shows (a)
  fatigue resistance and (b) healing as separate properties of the same
  materials. The combined test is ours to run.
- **Creep warning (Menasce's whole point):** pure vitrimers creep
  under sustained load; that is why Menasce architects vitrimer +
  covalent elastomer layers. A self-healing skin under constant tension
  (e.g., over a joint) will creep unless the architecture compensates.

## 7. Xynthetix implications — what to do with this

**Do not buy a self-healing skin.** There is none. Do not plan a
Phase 1 skin around self-healing as a requirement. The survey's
recommendation stands: cast silicone (Ecoflex/Dragon Skin, zoned) +
removable fur layer, calibrated through the fur.

**Do track three materials as watch items:**

1. **2025 Fe/indole siloxane** (2.86 MPa / 487% / 99% RT 8 h) — the
   only quantified silicone that beats Ecoflex on tensile *and* heals
   at room temperature. Open questions: Shore hardness, synthesis
   difficulty (PDMS diglycidyl ether + indole derivative + FeCl₃,
   150–170 °C cure), Fe³⁺/platinum-cure interaction.
2. **Menasce dioxaborolane silicone vitrimers** — the only
   silicone-specific system with a DIW-printing story and a commercial
   path (Spectroplast). Open questions: absolute tensile/Shore numbers
   (in the figures, not extracted), creep under sustained tension.
3. **Yuan 2026 vinylogous-urethane DLP resin** (3.51 MPa / 454% /
   94.5% functional RT 24 h) — the only printable self-healing robot
   material with quantified functional recovery. Open questions: resin
   availability, DLP printability at skin scale, 24 h offline healing.

**Five cheap experiments, in order (each is a half-day bench test,
not a research project):**

- **E1 — Platinum-cure patch test.** Cast Dragon Skin 10 against a
  cured coupon of the best available self-healing silicone (or, if no
  synthesis is available yet, against a Diels–Alder coupon made to
  Terryn's published recipe) and vice versa. Measure: does either
  cure, does either bond, does the interface survive a peel test.
  Decides whether self-healing chemistry can ever touch the current
  skin stack.
- **E2 — Shore + tear on any candidate.** The literature reports
  neither. Any candidate that reaches the bench gets Shore 00/A and
  Die B tear measured the same day, against the §0 baselines.
  A candidate that cannot report both numbers does not advance.
- **E3 — Healing-vs-thickness curve.** Cut coupons at 0.7, 1.5, and
  3 mm, heal, measure tensile recovery. No paper plots this curve;
  it decides whether the 2–3 mm skin target is even in the healing
  regime.
- **E4 — Healing after fatigue.** Cycle a coupon to crack initiation
  (or 1,000 cycles at 100% strain, per the PU precedent), then cut,
  heal, and measure recovery vs a virgin control. The literature's
  biggest untested combination.
- **E5 — Sensor-layer healing check.** Bond a CNT or silver-coated
  yarn strain sensor to a healing substrate, cut through both, heal,
  and measure gauge factor before/after. The silicone/carbon-black
  counterexample (34.6 → 2.0) is the bar: report the number, do not
  assume recovery.

**Decision rule for a future skin revision:** a self-healing skin
layer earns a place in the stack only when a candidate passes E1
(platinum-cure compatible or a full-stack replacement), E2 (Shore in
the 00-30…10A band, tear within 2× of Dragon Skin 10), and E5
(sensor gauge factor within 2× after healing). Until then it is a
research watch item, revisited when a commercial product or a
replicated synthesis appears.

## 8. Gaps and unverified items

- **G1. Shore hardness almost never reported** — "skin-soft" cannot
  be verified from tensile/modulus alone for most papers. (Doc action:
  E2 measures it.)
- **G2. Tear strength never reported** for self-healing elastomers.
- **G3. Terryn 2017 reports no tensile strength at break** for the DA
  materials (modulus only). Do not quote a Terryn tensile number.
- **G4. Menasce 2024 absolute tensile/Shore numbers** sit in figures;
  not extracted. Pull from *Adv. Mater.* 2024, 36, 2306494, Fig. 3.
- **G5. Platinum-cure compatibility: zero published data** (E1).
- **G6. Healing-after-fatigue: zero direct published data** (E4).
- **G7. Healing vs thickness curve: no paper found** (E3).
- **G8. DTU graphene/PEDOT:PSS skin, *Adv. Sci.* 2025** (DOI:
  10.1002/advs.202410539) — "heals in seconds, stretches 6×, senses
  pressure/temperature/pH, regulates heat" — verified only via
  TechXplore; Wiley returned 403. Do not cite figures without a direct
  read.
- **G9. Lai 2018 boroxine 10 MPa figure** — via the Biomimetics 2023
  review only; original not opened.
- **G10. Roels FFF DA gripper + the RT DA gripper (14 days, 97%)** —
  via Yuan 2026 intro and the 2021 review only; originals not opened.
- **G11. Yuan 2026 intro's "2400% / 89.6%" and "50,000× weight /
  89%" figures** — cited prior work, originals not identified; do not
  cite.
- **G12. CD BioSustainable SHM-0003** — single-vendor listing,
  unverified; treat as a lead to check, not a fact.
- **G13. Ogliani 2018 headline tensile values** live in Table S2
  (supplementary); the main text gives efficiencies only.
- **G14. DTU paper aside, the 2024/25 PU wave numbers are from
  abstracts** (RSC/ScienceDirect) — full texts not read in this pass
  for the PU rows other than Nat. Commun. 2024.

## Sources

1. Tee et al. 2012, *Nat. Nanotechnol.* 7, 825 — https://www.nature.com/articles/nnano.2012.192
2. Cordier et al. 2008, *Nature* 451, 977 — https://www.nature.com/articles/nature06669
3. Burnworth et al. 2011, *Nature* 472, 334 — https://pubmed.ncbi.nlm.nih.gov/21512571/
4. Terryn et al. 2017, *Sci. Robot.* 2, eaan4268 — https://cris.vub.be/ws/portalfiles/portal/32778361/Science_Total_Paper_Revised.pdf
5. Terryn et al. 2018, *IEEE Robot. Autom. Lett.* 3(1), 16 — https://cris.vub.be/ws/files/73325153/2QK8r_1_.pdf
6. Yuan et al. 2026, *Adv. Sci.* — https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202516901
7. Menasce et al. 2024, *Adv. Mater.* 36, 2306494 (arXiv:2311.05633) — https://arxiv.org/abs/2311.05633
8. Menasce et al. 2024, *ACS Appl. Mater. Interfaces* 16(50), 69919 — https://pubs.acs.org/aamick/article/16/50/69919/141994/3D-Printing-of-Strong-and-Room-Temperature
9. Menasce 2023, ETH thesis — https://www.research-collection.ethz.ch/items/7220c57a-a245-412f-8cf6-b91a5f3f52c1
10. Cooper et al. 2023, *Science* 380, 935 — https://www.science.org/doi/10.1126/science.adh0619
11. Rekondo et al. 2014, *Mater. Horiz.* 1, 237 — https://pubs.rsc.org/en/content/articlelanding/2014/mh/c3mh00061c
12. Huang et al. 2021, *Polymers* 13, 3729 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8587408/
13. Ogliani et al. 2018, *RSC Adv.* 8, 8285 — https://pmc.ncbi.nlm.nih.gov/articles/PMC9078532/
14. *Nat. Commun.* 2024, 15, 9763 — https://www.nature.com/articles/s41467-024-53957-0
15. Kawai et al. 2022, *Matter* 5, 2190 — https://www.cell.com/matter/fulltext/S2590-2385(22)00301-0
16. Rafsanjani et al. 2023, *Matter* (preview) — https://arxiv.org/abs/2301.02295
17. "Self-Healing Silicone Materials: Looking Back and Moving Forward", *Biomimetics* 2023, 8, 286 — https://www.mdpi.com/2313-7673/8/3/286
18. Kowalewska & Majewska-Smolarek 2024, *Polymers* 16, 487 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10892785/
19. Kashef Tabrizian et al. 2025, *Adv. Intell. Syst.* 7(8), 2400790 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12370171/
20. Review: self-healing polymers for soft robotics, *Mater. Today* 2021 — https://www.sciencedirect.com/science/article/abs/pii/S1369702121000080
21. Mater. Horiz. 2025 PU, DOI: 10.1039/D5MH00022J — https://pubs.rsc.org/en/content/articlehtml/2025/mh/d5mh00022j
22. J. Mater. Chem. A 2025 siloxane, DOI: 10.1039/D5TA03799A — https://pubs.rsc.org/en/content/articlehtml/2025/ta/d5ta03799a
23. RT self-healing cross-linked elastomer, 12.9 MPa — https://www.sciencedirect.com/science/article/abs/pii/S2352940724004086
24. Small 2025 2D polyamide, PMID: 39668450 — https://pubmed.ncbi.nlm.nih.gov/39668450
25. *ACS Polym. Au* 2026 PI-LC — https://pubs.acs.org/apaccd/article/6/2/645/5151252/Introduction-of-Self-Healing-and-Recyclable
26. *Commun. Mater.* 2025 e-skin, DOI: 10.1038/s43246-025-00839-7 — https://preview-www.nature.com/articles/s43246-025-00839-7.pdf
27. Imine–boroxine PDMS 2023, PMC10458376 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10458376/
28. Imine–boroxine PDMS 2024, *Polymers* 16(9), 1262 — https://www.mdpi.com/2073-4360/16/9/1262
29. Transparent ionic silicone, *Chem. Eng. J.* 2021 — https://www.sciencedirect.com/science/article/abs/pii/S1385894720301339
30. Fatigue-resistant self-healing PU 2024 — https://www.sciencedirect.com/science/article/abs/pii/S0927775724001845
31. Network alteration under cyclic loading, *J. Mech. Phys. Solids* 2023 — https://www.sciencedirect.com/science/article/abs/pii/S0022509623002041
32. Drozdov & Christiansen 2018 — https://vbn.aau.dk/ws/files/295023861/RP_Journal_2245_4551_61016.pdf
33. Grande et al. 2017, *Eur. Polym. J.* 97, 120 — https://re.public.polimi.it/retrieve/handle/11311/1033813/279288/GRANA01-17.pdf
34. arXiv:1706.00501 (2017) tough self-healing elastomers — https://arxiv.org/abs/1706.00501
35. Self-healable silicone sensor 2023, *ACS Sustainable Chem. Eng.*, DOI: 10.1021/acssuschemeng.3c02168 — https://pubs.acs.org/doi/10.1021/acssuschemeng.3c02168
36. Langmuir 2021 adhesive silicone, DOI: 10.1021/acs.langmuir.1c02356 — https://pubs.acs.org/doi/abs/10.1021/acs.langmuir.1c02356
37. ETH printable polar silicone strain sensor — https://www.research-collection.ethz.ch/items/7828145c-bdba-4bb0-9123-a404964c9f8a
38. Dow SYLGARD 527 datasheet (Dow Corning) — http://www.mit.edu/afs/sipb/contrib/doc/specs/chemical/dow/10-905e-01.dielectric-gels.pdf
39. Dow gels page — https://www.dow.com/en-us/product-technology/pt-gels-encapsulants.html
40. Feynlab Self Heal Plus — https://www.feynlab.com/product/feynlab-self-heal-plus/
41. CD BioSustainable SHM-0003 (unverified vendor listing) — https://www.sustainable-bio.org/advanced-materials/pdf-datasheet.html?pd=4257
42. Silicone/carbon-black tape sensor — https://www.researchgate.net/publication/370625740_SiliconeCarbon_Black-Filled_Elastomer-Based_Self-Healing_Strain_Sensor
43. DTU graphene/PEDOT:PSS skin, *Adv. Sci.* 2025, DOI: 10.1002/advs.202410539 — secondary via https://techxplore.com/news/2025-06-electronic-material-graphene-polymer-blend.html (Wiley 403; figures unverified)
44. B–O review, *Mater. Horiz.* 2020 — https://pubs.rsc.org/en/content/getauthorversionpdf/C9MH01223K
45. Stanford TechFinder, Cooper 2023 — https://techfinder.stanford.edu/technology/multi-layer-self-healing-devices-using-immiscible-dynamic-polymers
