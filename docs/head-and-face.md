# Head and face: expressive mechanisms, eyes, jaw, and ears

**Date:** 2026-12-29 (Tuesday — 3D body plan rotation)
**Backlog item:** `docs/research-queue.md` → 3D body plan → "Head & face:
expressive face mechanisms, eyes, jaw, ears — actuation options and
published builds"
**Status:** research note, sourced. Derived numbers are marked *[computed]*
with their arithmetic shown; anything not verified against a source opened
for this note is flagged **unverified** in place and collected in §10.

**Relation to the rest of the repo.** `body-plan-research-map.md` §2.10 asked
three questions — how many facial actuators recognisable expression needs,
cable-driven skin versus direct micro-actuators, and where gaze, ears, and
jaw speech motion should or should not share actuators — and named Ameca as
the commercial reference. This note answers those questions against the wider
published record, reuses the 1.8 m / 100 kg reference body from
`scaling-laws-body-size.md`, the silicone grades from
`skin-systems-survey.md`, and the proximal-mass reasoning from
`tendon-drive.md`. It does not repeat the skin survey's material tables; it
asks what happens when that skin has to move, millions of times, quietly,
at the far end of a neck.

**Counting convention.** As in `tendon-driven-hands.md` and
`spine-and-torso.md`, three numbers are kept separate: **kinematic DOF**
(freedoms that can move, including passive and coupled), **actuated DOF**
(independently driven channels), and **motors**. The face is where this
distinction bites hardest, because vendors count differently: a "27 DOF
head" may include eyes and eyelids, a "36 DOF head and neck" may include
the neck, and a research paper's "26 actuators" may include passive
linkages those actuators drive. Where a source does not decompose its
total, this note reports the total only and says so.

## Key findings (up front)

1. **The human demand signal is about 30 muscle actions, not 43 motors.**
   FACS defines 44 action units (AUs), of which 30 are anatomically tied to
   specific facial muscles — 12 upper-face, 18 lower-face — and more than
   7,000 AU combinations have been observed [1]. Popular counts of "43
   facial muscles" and scholarly counts of 24 facial muscles (17 mimetic)
   differ by counting convention, not by anatomy discovered [2][3]. A robot
   face does not need one motor per muscle; it needs enough independently
   driven deformation channels to cover the AU combinations observers
   actually read. Published expressive heads cluster at 15–36 face/head
   channels (§2), and the best-controlled recent evidence says even the
   top of that range is not enough for subtle emotions: on Ameca, anger was
   recognised by 12.5% of observers and disgust by 22.5%, against 65% and
   60% for the human originals, while surprise reached 65% on the robot
   [4]. Actuator *placement and skin coupling*, not raw count, are the
   binding constraint for the hard expressions.
2. **Every serious expressive face is a skin-deformation machine, and the
   skin is the hard part.** Ameca (27 head DOF under silicone) [5], Sophia
   (Frubber skin over servo linkages) [6][7], Affetto (16 pneumatic
   deformation units under silicone) [8], Emo (26 actuators, magnetically
   attached silicone skin) [9][10], and the Geminoid lineage (pneumatic
   actuators under cast silicone) [11][12] all pull, push, or lever a
   compliant sheet from discrete points. Measured android faces lack two
   human deformation features — curved flow lines and upstream surface
   undulation — because discrete pull points on a sheet over a rigid shell
   do not reproduce a muscle layer that inserts into the skin itself [8].
   Budget design effort accordingly: the mechanism is a means to move a
   sheet; the sheet's thickness, attachment pattern, and fold behaviour
   decide what observers see.
3. **Eyes are a speed problem disguised as a packaging problem.** Human
   saccades peak above 500°/s for 30° movements and finish in under
   100 ms, after roughly 200 ms of latency [13][14]. A common micro servo
   is rated 0.10 s per 60° — 600°/s no-load *[computed]* — so headline
   speed is attainable with hobby hardware [15]; what is not published for
   any expressive head found is achieved saccade velocity, settling, and
   acoustic noise *while carrying a camera*. Camera-in-eye is now the
   norm (Ameca 8 MP per eye [5], iCub3 cameras in the eye bulbs [16], Emo
   cameras in the pupils [9]), which couples gaze direction to vision in
   a way observers read as attention — and couples camera mass, cabling,
   and heat to the fastest-moving part of the head.
4. **Blinking is a fatigue specification.** Spontaneous blinking runs at
   roughly 15–20 per minute [17][18], each blink lasting about
   200–400 ms with roughly 100 ms of closure [19]. At 15/min over a
   16-hour day that is 5.26 million blink cycles per year *[computed,
   §3.3]* — before speech, gaze shifts, and expression. No expressive-head
   paper or vendor page found publishes eyelid actuator life, skin fatigue
   at the lid fold, or cycles-to-failure for any face channel. This is the
   single largest unpublished number in the field (§10, G1).
5. **The jaw splits into two different machines.** For expression and
   speech, one pitch DOF plus lip channels suffices — Columbia's 2026 lip
   robot spends 10 DOF on lips and jaw together (4 lip-corner, 3 upper
   lip, 2 lower lip, 1 jaw) and still struggles with lip-closure sounds
   [20][21]. For actual chewing work, human molar bite forces measure in
   the hundreds of newtons — mean maximum voluntary molar bite around
   320 N in one 400-subject study [22], chewing peaks around 310 N at the
   first molars in a modelling study [23], and up to 847 N mean maximal
   molar force for men under a different transducer geometry [24]. A jaw
   that must bite is a 300 N-class mechanism with teeth, hygiene, and
   safety consequences; a jaw that must talk is a positioning device.
   Phase 1 should build the second and say so.
6. **Ears are cheap expression for animal-form bodies and nearly free to
   actuate.** Humans have six pinna muscles and negligible ear movement;
   cats are reported at 32 ear muscles and up to 180° of independent pinna
   rotation (veterinary secondary sources) [25][26]. Kismet put ears in
   its 15 expressive face DOF in 2001 [27]; modern animatronic practice
   shows a ball-joint ear pivot with a lever arm gives convincing tilt
   from roughly 30° of lever travel [28]. Two DOF per ear (swivel +
   tilt/flatten) captures the readable signal; the mechanism is a small
   servo or tendon pull per axis, with none of the skin-coupling difficulty
   of the face because the ear is a rigid-ish shell under fur or skin.
7. **Noise is a first-class face constraint and almost nobody publishes
   it.** The honourable exceptions: a cable-driven low-noise head/neck
   measured at or below 30 dB(A) by keeping motors out of the head in a
   sound-insulated box [29], and a 2026 animatronic-face paper reporting a
   30 dB idle floor at 0.5 m against 60–65 dB conversational speech
   (**unverified** — secondary summary of a paper not opened in full)
   [30]. Pneumatic androids are repeatedly described as "smooth and quiet"
   without numbers [11]. Servo choice, gear material, and mounting
   isolation will decide whether the face can be heard thinking; §7 treats
   published dB figures as scarce evidence, not as a solved problem.
8. **Recommendation (§9):** Phase 1 head = 3-DOF neck sized for ~20 Nm
   pitch peak at reference scale *[computed, §8]*; eyes as a coupled
   3-channel gaze unit (version, vergence, tilt) with cameras in the
   eyeballs; 18 skin-deformation channels
   (brows 4, eyelids 2, cheeks/nose 2, lip corners 4, upper lip 2, lower
   lip 2, jaw 1, chin 1 — §8.3) driven by micro servos in
   the skull pulling tendons/linkages to magnetic skin anchors, following
   Emo's replaceable-skin pattern [9][20]; ears 2 DOF per side on
   animal-form heads, omitted or fixed on human-form. Defer: biting jaw,
   tongue, nostril flare, pupil actuation, DEA/SMA skin. Gate the design
   on six bench experiments (§9.4), starting with the single-expression
   coupon test the research map already proposed.

## 1. The human baseline: what a face actually does

### 1.1 Muscles and action units — three counts, one anatomy

Three numbers circulate for "how many facial muscles", and they answer
different questions:

- **44 FACS action units, 30 muscle-based.** Ekman and Friesen's Facial
  Action Coding System defines 44 AUs; 30 are anatomically related to
  contractions of specific facial muscles (12 upper face, 18 lower face),
  and over 7,000 AU combinations have been observed [1]. The remaining AUs
  cover head/eye movements, blinks, and miscellaneous actions. This is the
  count that matters for mechanism design, because an AU is a *visible
  deformation*, which is what an actuator channel must produce.
- **24 facial muscles, 17 mimetic.** A 2024 review of great-ape facial
  anatomy states humans have 24 facial muscles, 17 considered mimetic
  [3]. This counts named muscles on one side or as units, depending on the
  anatomist.
- **43 facial muscles.** The popular figure counts paired muscles
  individually and includes ear and neck-sheet muscles; one careful
  recount lands near 42–45 depending on whether ears and platysma are
  included, with a core face of about 37 (**secondary**, a clinic page,
  not an anatomy text) [2].

The design reading: the *deformation alphabet* is ~30 symbols, but they
are not independent motor channels in the human either — one muscle can
serve several AUs (frontalis medialis is AU1, frontalis lateralis AU2),
and one AU can need several muscles (AU4 brow lowerer combines corrugator,
depressor supercilii, and procerus) [1]. A robot with 18–27 well-placed
channels is not "half a face"; it is in the same regime as the anatomy,
provided the channels map to the high-value AUs. Which AUs are high-value
is an empirical question the Ameca transfer study answers partially:
surprise and fear (brow raise + lid raise + jaw drop) transfer; anger and
disgust (brow lower + nose wrinkle + lip press — small, central,
wrinkle-forming movements) do not [4]. Channels that form wrinkles and
folds in the centre of the face are worth more than their displacement
suggests.

### 1.2 Eyes: saccades, latency, blink

- **Saccade speed.** Saccades obey a main sequence: larger movements are
  faster. Peak velocity exceeds 500°/s for 30° saccades; duration is
  typically under 100 ms [13]. A clinical table gives saccade rate
  30–700°/s [14]. For mechanism sizing the useful figures are: a 20°
  gaze shift should complete in roughly 50–70 ms with peak velocity
  400–500°/s (**secondary** compilation) [31], and small corrective
  movements are far slower.
- **Latency.** Typical saccade latency is around 200 ms from target
  appearance to movement onset, with express saccades at 80–100 ms [32].
  A robot that reacts *faster* than ~100 ms to a new face in the room will
  read as twitchy, not attentive; the latency budget is a behaviour
  parameter, not a hardware limit to minimise.
- **Blink.** Spontaneous blink rate is 15–20/min in several sources
  [17][18]; one smartphone-videography study measured mean 13/min with
  wide individual variation (range 3.4–32/min) and mean closure velocity
  93 mm/s [33]. Blink duration is about 200–400 ms total, with roughly
  100 ms of full closure [19]; closing is faster than opening (closing
  ~0.10 s, opening ~0.21 s in one videonystagmography study) [34].
  Incomplete blinks are common — about half of spontaneous blinks in two
  studies [33][35] — which is good news for mechanism design: a lid that
  closes 80% most of the time is human-like, not broken.
- **Eye size.** The adult eyeball is about 24 mm in diameter (axial length
  22.0–24.8 mm), pupil 2–8 mm depending on light (**secondary**,
  encyclopaedia summary of anatomical sources) [36]. A 24 mm sphere is
  the packaging envelope for a camera-in-eye that must also rotate
  ±30°-class angles without the iris clipping the lid opening. Any camera
  module, lens, and cable must fit a ~20 mm-class cavity behind a
  ~12 mm cornea window, or the eye grows and the face proportions follow.

### 1.3 Jaw: speech forces versus bite forces

The mandible is one rigid body with, for design purposes, one dominant
DOF (pitch/open) plus small lateral and protrusive movements that FACS
codes separately (AU29 jaw thrust, AU30 jaw sideways, AU31 jaw clencher)
[8]. Speech needs jaw opening synchronised to vowels and lip closure for
bilabial consonants; it needs almost no force. Eating needs force:

- Mean maximum voluntary bite force about 122 N at the central incisors
  and 320 N at the first molar, 400 healthy subjects aged 20–40 [22].
- Modelled chewing peaks: first molars 309–311 N during chewing,
  495–496 N maximum-force biting; incisors 75 N chewing, 114 N maximum,
  in a single-subject modelling study [23].
- Mean maximal molar bite 847 N (men) and 597 N (women) with a unilateral
  transducer that the authors note registered higher values than earlier
  housings [24] — a reminder that bite-force numbers are method-sensitive
  by a factor of two or more.
- A control group in a fracture-recovery study reached 421 N right molar,
  394 N left molar, 208 N anterior [37].

Honest summary: human chewing works at roughly 100–300 N at the molars;
maximal clench reaches roughly 400–850 N depending on method and subject.
Either figure is two orders of magnitude beyond what a face servo pulling
skin produces, and it arrives with teeth that must meet accurately,
saliva, food hygiene, and a pinch/crush hazard at the mouth. §5.3 draws
the Phase 1 line.

### 1.4 Head mass and neck torque demand

Segment-parameter tables give head (with neck, in de Leva's convention) as
6.94% of body mass for males and 6.68% for females [38][39] — the same
figure `spine-and-torso.md` used. *[Computed]* at the 100 kg reference
mass: head+neck ≈ 6.9 kg, weight ≈ 68 N. That is the mass budget a
human-proportioned head must live inside if the neck and balance system
are sized like a human's; §8 works the torques.

For context, maximal voluntary human neck moments measure: flexion
24 Nm and extension 36.4 Nm mean peak torque in men (16.6 / 26.5 Nm in
women) by dynamometer [40]; a three-dimensional study resolving moments
about C7/sternal-notch axes found extension 52 ± 11 Nm, flexion 30 ± 5 Nm,
lateral bending 36 ± 8 Nm, axial rotation 15 ± 4 Nm in men [41]. These
are *maximal* efforts against resistance, not the torque needed to hold
or turn a head — §8 shows ordinary head carriage needs single-digit Nm,
so a neck actuator sized to human maximal strength would be oversized for
posture and undersized only for wrestling. The design torque should come
from head mass, CoM offset, and desired angular acceleration, with human
strength as an upper reference for what interaction forces a person might
apply to the head by hand.

### 1.5 Ears: the human exception

Human pinnae are effectively fixed: six small muscles, vestigial movement
in most people [25]. Cats, by veterinary secondary sources, have 32 ear
muscles per ear and rotate each pinna up to 180° independently [25][26];
horses similarly use ear position as a primary attentional and affective
signal, which is why animatronic horse ears exist as a research artefact
[42]. For a programme that includes animal-form bodies, ears are not
decoration: on a cat-, dog-, fox-, or horse-form head, ear swivel and
flatten carry the signal that eyebrows carry on a human face, and they do
it with a mechanism that never touches the face skin. §6 sizes this.


## 2. Published expressive heads: what is actually built

The table below keeps the three counts separate where sources allow.
"Published" means a paper, vendor specification, or lab page states it;
marketing totals are labelled as such.

| Head | Face/head channels (as published) | Actuator type | Skin | Source quality |
|---|---|---|---|---|
| Kismet (MIT, 2001) | 15 expressive face DOF + 3 gaze + 3 neck = 21 | Electric motors (21 motors per museum summary, **secondary**) | None — exposed features | Paper [27] |
| Geminoid HI-1 (ATR, 2007) | 13 actuators in face, 50 total | Pneumatic | Cast silicone over foam flesh | Paper [11] |
| CB2 (Osaka, 2007) | 56 actuators whole body; eyeballs/eyelids electric, rest pneumatic; face count not separated | Pneumatic + electric eyes | Whole-body silicone | Paper [43] |
| Affetto (Osaka, 2011–2018) | 16 facial deformation units; 22 DOF upper body | Pneumatic linear cylinders + rotary vane | Silicone sheet over skull shell | Papers [8][44] |
| iCub / iCub3 (IIT) | Eyes 3 (version, vergence, tilt) + eyelids 1 (coupled) + neck 3; LED brows/mouth on early iCub | DC micromotors, harmonic/belt drives | Hard shell, LED expression | Papers [16][45] |
| Sophia (Hanson, 2016–) | 36 DOF head+neck in one spec summary; 60+ expressions claimed; servo inventory varies by source | Servos (Dynamixel + hobby-class in secondary inventories) | Frubber (proprietary porous elastomer) | Vendor/secondary [6][7] |
| Ameca (Engineered Arts, 2021–) | 27 head DOF + 5 neck; 61 total; 50+ expressions claimed | Not published by vendor | Grey silicone face | Vendor spec [5] |
| Emo (Columbia, 2024) | 26 actuators | Servo/linkage, magnetic skin anchors | Replaceable silicone, magnetic attach | Paper [9][10] |
| Columbia lip robot (2026) | 10 lip/jaw DOF within a 26-motor face | Servo + linkage, magnetic connectors | Soft silicone lips/skin | Paper [20][21] |
| Disney gaze bust (2020) | 19 DOF total; 9 used for gaze (neck 3, eyes 2, eyelids 2, brows 2); rest jaw/lips | Audio-Animatronics mechanism, type not stated | Skinless in published work | Paper [46] |
| InMoov head (open, 2012–) | Jaw, eye pan/tilt, neck rotation/tilt — a handful of servos in a ~28-servo whole robot | Hobby servos | Printed shell, no skin | Project/secondary [47] |

### 2.1 Kismet — the minimal expressive set, demonstrated early

Kismet (Breazeal et al., 2001) allocated 3 DOF to gaze, 3 to neck, and 15
to expressive face components including ears and eyelids [27]. The eyes
panned independently but tilted together; two narrow-field cameras rotated
with the eyes and two wide-field cameras were fixed to the head [27]. Two
lessons survive: (a) 15 face channels, chosen as *features* (brows, lids,
ears, lips, jaw) rather than skin pull-points, already produced readable
social signalling; (b) splitting vision between eye-fixed foveal cameras
and head-fixed wide cameras is a 25-year-old answer to the
camera-in-eye packaging problem that current heads have mostly abandoned
in favour of eye cameras alone — worth revisiting if eye-camera mass or
cabling bites (§3.2).

### 2.2 The Osaka lineage — pneumatics, silicone, and honest measurement

Ishiguro's androids and Asada's child robots are the pneumatic branch.
Geminoid HI-1 used 50 pneumatic actuators, 13 in the face, under silicone
skin moulded from the original person, chosen for "smooth and quiet
movements" [11]. CB2 (130 cm, 33 kg) used 56 actuators total — 51
pneumatic for the body, electric motors for eyeballs and eyelids because
"quick movements are required for these parts" — under whole-body
silicone skin with ~197 tactile sensors [43]. That actuator split is a
design rule worth copying: pneumatics where compliance and quiet matter,
electric where speed matters, and the boundary falls exactly at the eyes.

Affetto is the best-measured face in the literature. Its 16 pneumatic
deformation units (DUs) are listed individually — upper eyelid, eye pit,
lower eyelid, brow raise/centre, cheek raise/pull, mouth-corner
lower/pull/raise, lip centre upper/lower, jaw open, nose lower, lower-lip
lower [8] — each a pneumatic linear cylinder or rotary vane actuator,
only three with potentiometer feedback, the rest open-loop for space
reasons [8][44]. Ishihara et al. measured 116 facial surface points
against each actuator's input and modelled the response with hysteretic
sigmoid functions, because skin thickness, curvature, and elasticity vary
across the sheet and between fabrications [44]. The follow-up comparison
against human AUs found android faces lack curved flow lines and upstream
undulation in the upper face [8]. For Xynthetix this is the key
engineering inheritance: *calibrate the assembled face, per unit, because
the skin makes the transfer function* — a lesson Emo's group reached
independently with mirror self-modelling [9].

### 2.3 iCub — gaze without a face

iCub takes the opposite bet: no deformable face at all. The original iCub
head has 6 DOF — azimuth and vergence (2), coupled eye tilt (1), neck (3)
— with mechanised eyelids and LED mouth/brow displays [45]. iCub3 keeps
4 head joints controlling eyelids and eyes plus 3 neck joints, DC motors
with 1/100 harmonic reduction for eyes/lids/neck, cameras inside the eye
bulbs controllable in vergence, version, and tilt, and both eyelids driven
jointly by a single motor [16]. Expression is carried by gaze, lids,
head posture, and LEDs. For a programme whose face must also be a social
surface, iCub is not a template; but its eye mechanism — three channels,
coupled tilt, coupled lids, cameras in the bulbs — is the most
engineering-documented gaze unit in the open literature, and §9 adopts
its channel allocation.

### 2.4 Hanson / Sophia — servo linkages under a proprietary skin

Hanson Robotics' faces use servomotor-driven mechanisms under Frubber, a
patented porous elastomer claimed to need far less force to deform than
rubber (**vendor claim via secondary summary; the often-quoted "23 times
less force" figure is unverified against a primary datasheet**) [6].
Secondary inventories of Sophia list 36 DOF in head and neck and a servo
mix of Dynamixel XM430 and hobby-class units in the head/face, Hitec
servos for the eyes, and three XM430 in the neck [7]; other summaries
give different totals (62 facial motors, 74 total DOF) [6]. The spread
itself is the finding: Hanson's published numbers are marketing-grade and
mutually inconsistent across sources, so Sophia can be cited for
architecture (many small servos, linkage pull-points, soft skin, 60+
programmed expressions claimed [6]) but not for a trustworthy channel
count. The architecture lesson — that a porous, low-modulus skin reduces
actuator force enough for centimetre-class gearmotors — is corroborated
independently by Tadesse's dissertation work on porosity lowering skin
deformation force [48], and connects directly to the Ecoflex/Dragon Skin
choice in `skin-systems-survey.md`.

### 2.5 Ameca — the commercial reference, and its measured limits

Engineered Arts publishes Ameca (generation 2.6, 2024) at 61 actuated
DOF: head 27, neck 5, shoulders 8, arms 10, hands 8, torso 3; 8 MP camera
in each eye; microphone in each ear; silicone among listed materials;
400 W mains power [5]. Actuator type, skin thickness, noise, and life are
not published. The desktop variant keeps the same 27 facial DOF plus 5
neck in an 8.5 kg head-and-shoulders unit (**vendor page via search
summary**) [49] — evidence that the 27-channel face is a self-contained
module, not dependent on the full body.

What Ameca cannot do is now measured. Schwarz et al. (2026) transferred
human expressions to Ameca (13 controllable facial actuators in their
programming interface — note the discrepancy with the vendor's 27 head
DOF, which presumably includes eyes/lids/neck-adjacent channels the
expression interface does not expose) and measured recognition by 40
observers: surprise 65% and fear 57.5% on the robot, but anger 12.5% and
disgust 22.5%, against human baselines of 87.5/45/65/60% respectively;
dynamic expressions with speech recognised significantly better than
static ones [4]. Two readings: (a) the expressions that fail are the
wrinkle-and-press ones (§1.1); (b) speech and motion rescue recognition,
so a talking, moving head needs fewer perfect static poses than a
photograph suggests. Both readings argue for spending channels on brow
lowering, nose/cheek, and lip press/closure, and for evaluating any
Xynthetix face dynamically with speech, not from stills.

### 2.6 Emo and the Columbia lip robot — magnetic skin, learned control

Columbia's Emo (Hu et al., *Science Robotics* 2024) has 26 actuators,
asymmetric expression capability, direct-attached magnets deforming a
replaceable silicone skin (replacing Eva's Bowden-cable drive), cameras
in the pupils, and a mouth module of nine kinematic chains, six with
passive joints shaping the lips [9][10]. The 2026 successor paper spends
10 DOF on lips and jaw alone — lip corners as two stacked-motor 2D units
(4), upper lip (3), lower lip (2), jaw (1) — with servo motors, linkage
mechanisms, and magnetic connectors glued to the skin [20][21]. Even so,
lip-closure and puckering sounds remained difficult, and human lip
shaping anticipates sound by 80–300 ms (**secondary summary of the
paper's discussion**) [50].

Emo contributes three transferable decisions: magnetic skin attachment
(skin as a replaceable, swappable part — maintenance and morphology
changes without rebuilding the mechanism); passive lip linkages (kinematic
DOF the skin flexes over, bought without motors); and self-modelling
calibration (the robot learns its own motor-to-appearance map from a
mirror, the same conclusion Affetto's sigmoid identification reached by
measurement [44]). The lip robot contributes a channel budget: credible
speech lips cost ~10 channels. Any Phase 1 face that claims speech must
either pay that or accept jaw-flap lip sync and say so.

### 2.7 Disney — gaze as animation, skin as optimisation

Disney Research's gaze bust (Pan et al., IROS 2020) is a 19-DOF
Audio-Animatronics head/torso using 9 DOF for gaze behaviour — neck 3,
eyes 2, eyelids 2, eyebrows 2 — with the remainder for jaw and lips [46].
Its contribution is behavioural: a state architecture (read, glance,
engage) deciding *where* to look, treating gaze as character animation
rather than pure sensor pointing [46][51]. Earlier Disney Research work
on physical face cloning optimised synthetic-skin geometry and actuation
parameters jointly against captured human expressions, fabricating
silicone skins for an articulated head [52] — the computational version
of what android builders do by trial and error, and a reminder that skin
*shape at rest* (where folds are pre-formed) is a design variable, not
just skin material.

### 2.8 Open-source heads — InMoov and the licence line

InMoov is the widely built open head: life-size printed skull, jaw servo
moving with speech, camera eyes with pan/tilt, neck rotation/tilt, within
a ~28-servo whole robot [47]. Its parts are CC BY-NC — non-commercial —
so for an MIT programme it is prior art to learn from, not material to
vendor, exactly as `tendon-driven-hands.md` treated non-commercial hand
CAD. No open-source expressive *skin* face with a permissive licence was
found in this pass (**unverified** as a negative — search was not
exhaustive); the open landscape is shells, jaws, and eye mechanisms, not
deformable faces. That gap is itself an opportunity consistent with the
repo's open-source stance, provided the design is original.

## 3. Eyes: gaze, lids, pupils, cameras

### 3.1 Channel allocation

Two allocations dominate. The iCub allocation — version (conjugate pan),
vergence (differential pan), coupled tilt — uses 3 channels for two eyes
and matches how human gaze actually couples [16][45]. Kismet used the
same structure (independent pan, coupled tilt) [27]. The alternative,
2 DOF per eye (4 channels), buys independent vertical movement humans do
not use and costs a motor, mass, and wiring in the most crowded volume of
the head. Disney's bust used 2 eye DOF total [46], presumably conjugate
pan/tilt without vergence — acceptable for a character that looks *at*
people from metres away, weaker for near interaction where vergence is a
visible attention cue. Recommendation stands with iCub: 3 gaze channels.

Eyelids: one coupled channel (iCub3 [16]) blinks both eyes and cannot
wink; one channel per side (Affetto lists upper-lid lowering as a DU,
with lower-lid raising separate [8]) buys wink, asymmetric squint, and
AU7 lid-tightener approximations at the cost of one motor. Given blink
cycle counts (§3.3), lid channels are also the highest-cycle actuators in
the body; coupling both lids to one motor halves the parts that can fail
but makes one failure blinkless. §9 specifies one per side, with the
mechanism designed so a failed lid rests open, not closed.

### 3.2 Camera placement

Camera-in-eye (Ameca [5], iCub3 [16], Emo [9], CB2 [43], Kismet's foveal
pair [27]) makes gaze direction and visual attention the same signal,
which observers read effortlessly. Costs: camera mass at the eyeball
(raising saccade inertia), flexing cables across the eye joint (a fatigue
item at saccade rates — roughly 3 saccades/second in scene viewing
(**secondary**) [31], i.e. ~170,000/day at 16 h *[computed: 3 × 3600 ×
16]*), heat in a sealed 24 mm sphere, and a lens that must sit behind a
pupil-sized aperture or break the iris illusion. Camera-elsewhere
(forehead, chest, Kismet's wide pair) decouples vision from gaze
mechanics and allows larger sensors, at the cost of parallax between
where the robot looks and where it sees — a calibration problem, not an
impossibility. Ameca hedges with ear microphones and a chest array [5];
the pattern to copy is redundancy, not any single placement. Phase 1:
cameras in the eyes for the social signal, plus a fixed wide camera in
the head shell for navigation-grade vision that does not saccade.

### 3.3 Blink duty and what it demands of the mechanism

*[Computed]* blink cycles: 15/min × 60 min × 16 h = 14,400/day;
× 365 = 5.26 million/year. At 20/min, 7.0 million/year. Each blink is a
~9 mm vertical lid excursion (mean spontaneous amplitude 9.1 mm [34])
closing in ~0.10 s [34]. A lid mechanism therefore needs: 5–7 million
cycles/year rated life to survive one year without service, or a
designed-for-replacement lid module; closing speed ~90 mm/s at the lid
margin [33][34]; and a rest-open failure mode. Hobby servo gear trains
and potentiometer wipers are not rated in published datasheets for this
duty (§7, G1) — the bench experiment in §9.4 exists to measure it rather
than assume it.

### 3.4 Pupil and iris

Human pupil diameter ranges roughly 2–8 mm with light level [36]. A
fixed printed iris with a ~4 mm pupil reads correctly at conversational
distance in indoor light; actuated pupil (mechanical iris or display) is
a refinement no published expressive head found implements as a driven
channel (**unverified** negative). Display eyes (LED/LCD) trade the
physical eyeball for rendered gaze — iCub's LED brows/mouth show the
family resemblance [45] — but lose the parallax and specular cues that
make a physical eye read as looking *at* someone. Phase 1: physical
eyeball, fixed iris, camera behind a pupil aperture; defer pupil
actuation until a study or a user asks for it by name.


## 4. Skin over mechanism

### 4.1 Thickness and material

The skin survey established the material bracket — Ecoflex 00-30 at the
soft end, Dragon Skin 10–20 at the durable end — for body skin. Face skin
adds a constraint body skin does not have: it must transmit small,
localised deformations (a brow lowering by millimetres, a nose wrinkle)
without either (a) being so stiff that actuators cannot form the fold, or
(b) so soft that every pull point dimples instead of moving a region.
Published face-specific numbers are scarce. A 2026 patent application
asserts that existing bionic faces use single-layer silicone or
polyurethane skin 3–8 mm thick over a rigid skull, pulled from discrete
anchor points (**patent assertion, unverified** — a patent background
section is advocacy, not measurement) [53]. Affetto's identification work
shows surface displacement depends on spatially uneven skin thickness,
curvature, and elasticity that vary with fabrication [44], without
publishing a thickness map. Hanson's Frubber claims rest on porosity
reducing deformation force [6][48]. No source found publishes a
thickness-versus-expression-amplitude curve for a face. That curve is
measurable on a bench coupon (§9.4, experiment 1) and should be measured
before a full head is cast, because it sizes every face actuator.

### 4.2 Attachment: how skin couples to mechanism

Four coupling patterns appear in the published record:

1. **Bonded/anchored pull points.** Tendons or linkages attach to the
   skin's inner surface at discrete points; the sheet between points is
   passive. This is the android pattern (Affetto's rods connect via
   tendon, linkage, or gear transmissions to movable parts attached on
   the inner side of the silicone sheet [44]) and the Hanson pattern.
   Failure mode: stress concentration and tearing at anchors; dimpling
   between anchors.
2. **Magnetic quick-release anchors.** Emo and the Columbia lip robot glue
   magnetic connectors to the skin that clip onto mechanism holders [9]
   [20]. Skin becomes replaceable and swappable; anchor force is capped by
   magnet strength, which is also a safety fuse against tearing. Failure
   mode: anchor pop-off under large deformation — arguably a feature if
   it protects the skin.
3. **Formed shell with skin as cover.** iCub/InMoov pattern: expression
   from rigid features (lids, LED brows, jaw) under or instead of skin.
   No coupling problem, no deformable expression.
4. **Pre-formed folds.** Disney's face-cloning optimisation shapes the
   skin geometry itself so target expressions match with given actuation
   [52] — folds are cast in, actuators deepen or relax them. This is the
   pattern that addresses the Ameca anger/disgust failure [4]: a brow
   that must *form* a glabellar fold from flat skin needs far more local
   force than a brow that deepens a cast fold.

Wrinkling behaviour follows from these choices. Human wrinkles form
perpendicular to muscle pull and deepen existing furrows [1]; a uniform
sheet pulled at points forms radial dimples instead. The measured
android deficit — no curved flow lines, no upstream undulation [8] — is
what a sheet-over-shell with point pulls predicts. Mitigations available
to Phase 1, in order of cost: cast-in fold lines at brow, nasolabial,
and mouth corners; anchor *lines* (a glued fabric or silicone strip)
instead of points, spreading load along the intended fold; a two-layer
skin (soft outer, stiffer inner with cut patterns that guide folding) —
the patent literature proposes multilayer constructions [53], but no
measured comparison was found (**unverified**).

### 4.3 Durability

No published cycle-life data for face skin was found: no fold-line
fatigue curves, no anchor tear-out cycles, no silicone replacement
interval from any vendor (Ameca's published maintenance is a 6-monthly
service recommendation without skin specifics [5]). The blink arithmetic
(§3.3) implies the lid fold alone sees millions of cycles per year; mouth
corners cycle with every utterance. Until measured, plan skin as a
consumable with a replacement interval, magnetic attachment to make
replacement a minutes-long job [9], and spare skins cast from the same
mould. This is a maintenance-design decision masquerading as a materials
question.

## 5. Jaw, mouth, and lips

### 5.1 What speech actually needs

Lip-sync standards converge on about 15 visemes (the MPEG-4/Oculus set:
silence, PP, FF, TH, DD, kk, CH, SS, nn, RR, aa, E, ih, oh, ou) as the
mouth-shape alphabet for speech [54][55]. Mapping 15 visemes onto
mechanism channels: jaw pitch sets opening; lip corners set spread versus
rounding; upper/lower lip channels set closure and teeth contact. The
hard shapes are closure (PP — lips pressed), labiodental contact (FF),
and rounding/pucker (ou, RR) — exactly the shapes Columbia's 10-DOF lip
mechanism still found difficult [20][50]. A jaw-only mouth (InMoov
pattern [47]) produces amplitude-matched flapping that reads as talking
at a distance and as wrong in close conversation, because closure never
happens. Minimum credible speech mouth: jaw 1 + lip corners 2 (one per
side, horizontal) + lip closure 1–2 (upper/lower) = 4–5 channels, with
rounding sacrificed; full viseme set: the Columbia 10 [20]. §9 budgets
the middle: corners as 2D units (4) + upper 2 + lower 2 + jaw 1 = 9,
close to Columbia's allocation, because speech is the face's day job.

Timing matters as much as shape: human lip shaping anticipates the sound
by 80–300 ms (**secondary**) [50], so the speech pipeline must deliver
viseme targets ahead of audio, not react to it. That is a software
interface requirement to state now, while the head is still a drawing.

### 5.2 Lip mechanisms

Three mechanism families: (a) **linkage levers** pushing/pulling skin
anchors (Emo/Columbia, with passive joints letting skin flex into complex
shapes [9][20]); (b) **tendon pull** from remote motors (Eva's Bowden
cables, replaced by magnets in Emo for precision [9]; Affetto's mixed
transmissions [44]); (c) **deformable lip body** — the lip itself is a
soft silicone form whose shape is set by internal structure, as in
Columbia's soft silicone lips [20]. Linkages give push as well as pull
(needed for pucker/protrusion); tendons only pull and need return springs
or antagonists; deformable lips give the best surface but the least
predictable map, hence learned control [20]. For a first build, linkage
levers with magnetic anchors are the published, repairable choice.

### 5.3 The biting jaw — explicitly deferred

§1.3's numbers (chewing ~310 N at molars [23], maximal bite 320–847 N
depending on method [22][24]) size a mechanism that shares nothing with
the speech jaw except the hinge: 300 N at a molar ~40 mm from the jaw
joint is 12 Nm of jaw torque *[computed: 300 × 0.04]*, reacted through
teeth, skull, and neck, with food hygiene and a crush hazard at the
mouth. No expressive head in §2 bites. If a future programme phase wants
eating as social behaviour, it is a separate mechanism study (teeth,
occlusion, washable mouth, force limiting) — not an upgrade to the speech
jaw. Phase 1 jaw torque need is positioning only: jaw mass ~0.3 kg
(**assumption, stated**) at 60 mm CoM offset needs ~0.18 Nm to hold
against gravity *[computed: 0.3 × 9.81 × 0.06]* — micro-servo territory,
with a back-drivable or force-limited drive so a finger in the mouth is
an annoyance, not an injury.

## 6. Ears: mechanism for animal-form heads

### 6.1 Signal and DOF

On animal-form heads, ear posture is a primary channel: forward
(attention), rotated out (uncertainty), flattened back (fear/aggression
in cats; submission in dogs and horses) [25][26][42]. The readable
vocabulary needs two motions per ear: **swivel** (rotation about the
ear's long axis / yaw of the pinna opening) and **tilt-flatten**
(pitch of the pinna against the skull). Kismet included ears among its
15 face DOF without separating the count in the paper [27]; animatronic
horse ears implement forward/back/outward positions with random flicks
[42]; a documented animatronic build achieves convincing tilt from a
ball-joint pivot inside the skull with a lever arm, ~30° of lever travel,
and warns that a single pivot point cannot resist torque about its own
axis — the ear slowly rotates under its own weight and works fasteners
loose unless bonded or given a second attachment [28]. That failure mode
is the ear mechanism's main lesson: constrain the unwanted DOF
mechanically, do not rely on motor holding torque.

### 6.2 Actuation and sensing bonus

Ear loads are trivial (a fur-covered shell of tens of grams); one micro
servo or tendon pull per axis, motors in the skull, linkage to the ear
base. Mobile pinnae also improve sound localisation: active soft pinnae
research showed two movable cat-like ears can localise sound in azimuth
and elevation without a large microphone array (**secondary summary of
IROS work**) [56]. If microphones live in the ears (Ameca puts one in
each ear [5]; CB2 likewise [43]), ear swivel becomes an active-sensing
motion as well as an expressive one — but then ear position must be
known to the audio pipeline, i.e. encoders or at least commanded-position
logging. Phase 1: 2 DOF/ear on animal-form heads, servo-driven, position
reported; human-form heads get fixed ears with microphones, no motors.

## 7. Actuator options at face scale

### 7.1 Micro servos (the default)

Representative published figures: TowerPro MG90S-class micro servo —
13.4 g, stall torque 1.8 kgf·cm (0.18 Nm) at 4.8 V, speed 0.10 s/60° at
4.8 V (600°/s *[computed]*), metal gears, 22.8 × 12.2 × 28.5 mm [15].
Dynamixel XM430-W210 — 82 g, stall torque 3.0 Nm at 12 V, no-load speed
77 rpm (462°/s *[computed]*), standby current 40 mA [57]. The contrast
sizes the design space: a face of 24 MG90S-class servos masses
24 × 13.4 g ≈ 0.32 kg *[computed]* in motors; 24 XM430-class units mass
≈ 2.0 kg *[computed]* and draw 24 × 0.04 A × 12 V ≈ 11.5 W *[computed]*
just standing by [57]. Smart servos buy position/current feedback and
bus wiring; they cost mass, standby power, and money. Face channels need
feedback less than limbs do if the skin is calibrated as a system
(§2.2, §2.6) — but lid and jaw channels benefit from current sensing as
obstruction detection.

Noise: one secondary comparison measured an MG90S at 42 dBA (method and
distance not stated in the summary — **unverified** as a specification)
[58]; a marketplace listing claims "below 40 dB" for a clone servo
(**unverified** marketing) [59]. No servo datasheet found publishes
acoustic noise. Gear material, mounting isolation, and drive profile
(smooth acceleration versus step commands) will dominate; measure on the
bench (§9.4) at 0.5 m and 1 m, the conversational distances.

Life: no datasheet found rates micro-servo cycle life. One secondary
comparison reports an MG90S "still functional at 10,000 cycles" in a
durability test (**unverified**, test definition unclear) [58] — three
orders of magnitude below the blink duty in §3.3, which says more about
the test than the servo. Treat face actuator life as unmeasured until
§9.4 experiment 2 runs.

### 7.2 Tendon drive from neck/torso (proximal mass)

Moving face motors into the neck or chest and pulling tendons up through
the neck keeps head mass and inertia low — the proximal-mass strategy
`tendon-drive.md` argues for limbs. Costs: tendon friction and stretch
in long runs, coupling between neck motion and face channels (every
tendon crossing the neck joint changes length as the head turns — the
spine note's coupling arithmetic applies at neck scale), and a bundle of
20+ tendons through the neck alongside power, data, and airway/cooling.
Eva's Bowden-cable face was replaced by direct magnetic attachment for
precision [9], which is evidence about cable drive at face scale from
the group that tried both. Verdict: keep face motors in the skull;
consider neck/chest placement only for the largest channels (jaw, neck
itself) if head mass overruns.

### 7.3 Pneumatics

The Osaka lineage proves pneumatics work beautifully for faces — smooth,
compliant, quiet in the head because valves and compressor live elsewhere
[11][43][44] — and equally proves the system cost: CB2's pneumatic system
had "difficulty in control", large dead time, and poor maintainability,
and the platform was not self-contained [60]; Geminoid HI-6 needs an
external compressor (1000 W class on the lab page) [12]. For a tethered
or torso-housed compressor with a quiet accumulator, pneumatics remain
the quietest face option; for a self-contained mobile body, the
compressor's mass, noise, and power move the problem rather than solving
it. Phase 1: no pneumatics in the head; revisit if servo noise fails the
bench test and a torso compressor is already justified for other systems.

### 7.4 SMA wire

Shape-memory alloy wire is silent, compact, and muscle-like in form
factor. A 12-DOF baby humanoid head used Biometal/Flexinol SMA actuators
embedded in the skull, connected to elastomeric skin at control points
through 35 pulleys, in a 140 × 90 × 110 mm head [61]; an SMA "robot mask"
line of work chose SMA explicitly for silence, then had to engineer
around cooling-limited speed and hysteresis with segmented hybrid control
[62]. Tadesse's characterisation concluded available artificial-muscle
technologies did not meet the full requirement set (strain, strain rate,
blocking force, response time, energy density) for embedding in skin
[48]. SMA's thermal cycle also dumps heat into the head and makes
holding a pose a continuous power draw. Verdict: attractive for a few
slow, silent channels (ear flatten, brow) in a later phase; not the
Phase 1 face prime mover.

### 7.5 DEA and other artificial muscle

Dielectric-elastomer face actuation has been demonstrated since 2004: a
face robot with seven DEA actuator module types (eye, eyebrow, eyelid,
brow, cheek, jaw, neck) generating six fundamental expressions [63]; DEA
artificial masseters drove a robotic jaw through speech-comparable
vertical displacement [64]. DEA offers silent, distributed, skin-like
actuation at kilovolt drive voltages, with force and lifetime limits the
repo's `dea-deep-dive.md` already covers for body-scale muscle. At face
scale the blockers are drive electronics per channel, electrode
durability under millions of cycles, and force density against silicone
skin stiffness. Verdict: research track, not Phase 1; the bench coupon
(§9.4) is the right place to compare a DEA strip against a servo pull on
the same silicone.

### 7.6 Noise as a system budget

Published anchors: cable-driven head with motors in a sound-insulated
box, ≤30 dB(A) measured [29]; 2026 animatronic face, 30 dB idle floor at
0.5 m vs 60–65 dB speech (**unverified** secondary) [30]; micro servo
~42 dBA (**unverified** method) [58]. Conversational speech at 60–65 dB
masks mechanism noise *while talking*; the exposed moments are listening
silence, blinking, and gaze shifts in a quiet room. Design target
(proposed, not sourced): face mechanism ≤35 dB(A) at 0.5 m during blink
and saccade, so the head is quieter than a whisper-class reference and
well under speech. Achieving it is a mounting and drive-profile problem
first, an actuator-class problem second.


## 8. Worked sizing for the reference body

Reference body: 1.8 m / 100 kg (`scaling-laws-body-size.md`). Head+neck
mass fraction 6.94% [38] → 6.94 kg *[computed]*. All results below are
*[computed]* from stated assumptions; assumptions are modelling choices,
flagged as such, not sourced anatomy.

### 8.1 Head mass budget

A human-proportioned head at reference scale budgets ~6.9 kg including
neck structure above the shoulders. A plausible Phase 1 allocation
(**assumptions**, to be replaced by CAD mass properties):

| Item | Mass (kg) | Basis |
|---|---:|---|
| Skull shell + face mechanism frame | 1.2 | Assumption |
| Face servos, 18 × ~14 g | 0.25 | MG90S-class 13.4 g [15] |
| Eye units (cameras, eyeballs, gaze motors) | 0.4 | Assumption |
| Jaw + teeth + mouth interior | 0.4 | Assumption |
| Silicone skin + anchors | 0.6 | Assumption (~3–5 mm sheet) |
| Ears (animal-form) + motors | 0.2 | Assumption |
| Compute, audio, wiring, wide camera | 0.8 | Assumption |
| Neck structure + 3 neck actuators (partially below shoulder line) | 1.5 | Assumption |
| **Total** | **≈5.35** | Under the 6.9 kg human budget |

The head is not mass-critical if micro servos are used; it becomes
mass-critical immediately if smart-servo-class actuators (82 g each [57])
or in-head pneumatics valves are chosen. The budget also shows why
camera-in-eye mass is affordable and why a chest-compressor pneumatic
face is a system decision, not a head decision.

### 8.2 Neck torque

Assumptions: head mass above neck pitch axis m = 5.0 kg (budget above
minus neck structure below the axis, rounded); CoM distance above pitch
axis d = 0.12 m; forward CoM offset in neutral posture x₀ = 0.02 m
(human-form) or 0.10 m (animal-form with muzzle — **assumption**).

Static pitch torque τ = m·g·(x₀·cos θ + d·sin θ), θ = pitch from upright:

- Human-form, upright: 5.0 × 9.81 × 0.02 = **0.98 Nm**
- Human-form, bow 45°: 5.0 × 9.81 × (0.02×0.707 + 0.12×0.707) = **4.86 Nm**
- Human-form, pitch 90° (face down): 5.0 × 9.81 × 0.12 = **5.89 Nm**
- Animal-form, upright (muzzle offset): 5.0 × 9.81 × 0.10 = **4.91 Nm**
  continuous holding torque — the muzzle, not the bow, sizes the neck
  on animal-form heads, and argues for a counterbalance spring or a
  pitch axis placed further forward.
- At full human head mass (6.94 kg, d = 0.12 m): 90° pitch torque
  6.94 × 9.81 × 0.12 = **8.17 Nm**; 45° bow ≈ 5.78 Nm (x₀ neglected).

Dynamic yaw: head moment of inertia approximated as a sphere,
I ≈ 0.4·m·r² with r = 0.11 m, m = 6.94 kg → I ≈ 0.034 kg·m². Turning
90° in 0.5 s with triangular velocity profile needs angular acceleration
α = 4θ/t² = 4 × 1.571 / 0.25 ≈ 25.1 rad/s², torque I·α ≈ **0.85 Nm**.
Head turning is dynamically cheap; static offset and disturbance
rejection size the neck.

Design figures (proposed): neck pitch peak 20 Nm, roll 12 Nm, yaw 8 Nm
at reference scale — roughly 3× the worst static case, inside human
maximal voluntary moments (flexion 24–30 Nm, extension 36–52 Nm [40]
[41]) so the head cannot overpower a person's hand. Note what this excludes:
20 Nm is far beyond micro servos and beyond one XM430-class actuator
per axis (3.0 Nm stall [57]) — neck actuators belong to the same
sizing exercise as other body joints, with gearing or a larger
actuator class. Roll and yaw axes need the same treatment with their own
offsets; lateral CoM offset is near zero by symmetry, so roll torque is
dominated by head-tilt posture (d·sin φ) and by ear/muzzle asymmetry on
animal-form heads.

### 8.3 Face channel count for a defined expression set

Defined Phase 1 expression set: neutral, happiness, sadness, surprise,
fear, anger, disgust, contempt (asymmetric), plus speech visemes (§5.1),
blink/wink, gaze. Mapping to channels (§9.1 gives the full list):
brows 4 (AU1/2/4 per side, inner/outer), eyelids 2, cheeks/nose 2
(AU6/9 approximation), lip corners 4 (2D per side: AU12/15/20 + protrude),
upper lip 2 (AU10 + closure), lower lip 2 (AU16/17-ish + closure), jaw 1
(AU26), chin 1 (AU17) = **18 skin channels**; plus gaze 3, ears 4
(animal-form) = **25 head channels**, + neck 3 = **28 actuated DOF**
above the shoulders. This sits between Affetto's 16 DUs [8] and Ameca's
27 head DOF [5], with speech lips funded at Columbia levels [20]. What it
cannot do, by the Ameca evidence [4], is guarantee anger/disgust
recognition — those need fold formation (§4.2) more than channels.

### 8.4 Power estimate

Assumptions: micro servos draw 0.1–0.3 A at 6 V while moving
(**secondary** hobby-servo guidance [65] — treat as order-of-magnitude),
near-zero holding if unloaded or detached, stall ~1 A (**unverified**
secondary) [65].

- Moving channel: 6 V × 0.2 A ≈ 1.2 W. Ten channels moving together
  (full expression change): ~12 W peak *[computed]*.
- Speech: jaw + lips, ~5 channels at partial duty: ~2–4 W average
  *[computed]*.
- Blink + saccade idle behaviour: brief 2–4 channel bursts, average
  well under 1 W *[computed]*.
- Standby: hobby servos ~0 W detached; smart servos 0.48 W each [57] —
  18 channels ≈ 8.6 W *[computed]*, which would dominate the head power
  budget and heat a sealed skull. Standby draw, not motion, is the
  argument against smart servos in the face.
- Neck: holding 5 Nm at zero speed is a stall-heating problem for any
  direct-drive axis; a counterbalance spring or worm/high-reduction
  drive that holds position unpowered is worth more than peak torque.

Head thermal note: 5–12 W inside a silicone-covered skull with no
airflow is a skin-temperature and electronics problem the thermal
workstream owns; face power must be reported into
`power-thermal-budget.md` terms, not treated as negligible.

## 9. Recommendation: Phase 1 head and face

### 9.1 Architecture

- **Neck:** 3 actuated DOF (pitch, roll, yaw), pitch peak ~20 Nm at
  reference scale (§8.2), counterbalanced pitch, back-drivable or
  force-limited so manual repositioning is safe. Actuator class shared
  with body joints, not micro servos.
- **Eyes:** coupled gaze unit, 3 channels (version, vergence, tilt)
  after iCub [16]; physical eyeballs ~24 mm [36], fixed iris, camera in
  each eyeball, plus one fixed wide camera in the shell. Saccade profile
  shaped to human main-sequence timing (§1.2), latency ~150–250 ms by
  behaviour design.
- **Eyelids:** 1 channel per side, rest-open failure, rated or
  replaceable for >5 million cycles/year duty (§3.3).
- **Face skin:** cast platinum silicone in the Ecoflex/Dragon Skin
  bracket (`skin-systems-survey.md`), thickness set by bench experiment 1
  (§9.4), cast-in fold lines at glabella, nasolabial folds, and mouth
  corners (§4.2), magnetic anchor points after Emo [9] so skin is a
  replaceable consumable.
- **Face channels (18):** brows inner/outer per side (4), cheek/nose
  per side (2), lip corners 2D per side (4), upper lip (2), lower lip
  (2), jaw pitch (1), chin (1). Micro servos in the skull, linkage
  levers to anchors; passive lip linkages where they buy shape without
  motors [9].
- **Ears:** animal-form heads 2 DOF/side (swivel + tilt-flatten),
  ball-pivot with constrained unwanted DOF [28], microphones in ears
  with position logging (§6.2); human-form fixed ears.
- **Calibration:** per-unit face identification after assembly
  (Affetto sigmoid method [44] or Emo mirror self-modelling [9]) —
  treated as part of manufacturing, not an afterthought.
- **Evaluation:** dynamic, with speech, observer recognition of the
  seven-expression set (§8.3), reporting per-emotion rates the way
  Schwarz et al. do [4] — not still photographs.

### 9.2 Defer list

Biting/chewing jaw (§5.3); tongue; nostril flare as separate channels;
pupil actuation (§3.4); DEA/SMA skin actuation (§7.4–7.5, research
track); pneumatic face (§7.3, revisit only on noise failure); hair/scalp
actuation; lower-eyelid independent channels (couple to cheek channel
initially). Each deferral is a channel, mass, and maintenance saving;
none blocks the defined expression set.

### 9.3 Risks the architecture carries

Skin fold fatigue and anchor tearing (unmeasured, §4.3); servo noise in
quiet rooms (§7.6); blink-duty actuator life (§3.3); anger/disgust
recognition ceiling (§2.5); cable fatigue across eye and neck joints
(§3.2); head heat (§8.4). All six are bench-measurable before a full
head is committed.

### 9.4 Bench experiments (cheap, in order)

1. **Single-expression coupon** (the research map's experiment): one brow
   or mouth corner driven two ways — micro servo + linkage versus tendon
   pull — through the same silicone coupon at two thicknesses. Measure
   displacement, force, noise at 0.5 m, and cycles to visible wear.
   Sizes every face actuator and sets skin thickness.
2. **Blink rig:** one eyelid mechanism + skin fold, run at accelerated
   rate toward 5 million cycles or failure, whichever first; log torque/
   current drift and fold whitening/tearing. Answers G1 for the
   highest-duty channel.
3. **Saccade rig:** eyeball + camera mass on the 3-channel gaze unit;
   measure achieved peak velocity, settling time, and noise for 10°/20°/
   30° shifts against the human main sequence (§1.2).
4. **Lip closure test:** jaw + corner + lip channels forming PP/FF/ou
   visemes against a reference shape set; measure closure gap and timing
   with 80–300 ms anticipatory targets (§5.1).
5. **Ear pivot test:** ball-pivot ear with lever drive; measure swivel/
   tilt range, unwanted rotation under gravity over 10,000 cycles, and
   fastener loosening — the documented failure mode [28].
6. **Noise survey:** full channel set executing blink, saccade, speech,
   and expression change in a quiet room; dB(A) at 0.5 m and 1 m against
   the proposed ≤35 dB(A) target (§7.6), with and without mounting
   isolation and smoothed drive profiles.

## 10. Gaps: what the literature does not publish

- **G1. Actuator life in faces.** No cycle-life rating for any face
  channel (lid, jaw, brow) from any vendor or paper found, against a
  computed blink duty of 5.3–7.0 million cycles/year (§3.3).
- **G2. Skin fatigue at fold lines.** No fold-line fatigue, anchor
  tear-out, or skin replacement-interval data for expressive faces
  (§4.3). Ameca maintenance guidance does not specify skin [5].
- **G3. Acoustic noise.** Two measured anchors (≤30 dB(A) cable head
  [29]; 30 dB idle animatronic face, **unverified** [30]) and no
  servo datasheet noise figures. "Quiet" in the android literature is
  an adjective, not a number [11].
- **G4. Skin thickness versus expression.** No thickness/displacement/
  force curve for face silicone; the 3–8 mm range in circulation is a
  patent assertion [53]. Affetto shows thickness variation matters
  without publishing the map [44].
- **G5. Achieved eye performance.** No published saccade velocity,
  settling, or gaze accuracy for camera-in-eye expressive heads against
  the human main sequence [13][14].
- **G6. Channel-count ablation.** No study found that removes face
  channels one at a time and measures recognition loss — the minimal
  expressive set (§2.10 of the research map) is inferred from builds
  (Kismet 15 [27], Affetto 16 [8], Ameca 27 [5]), not measured by
  ablation. Schwarz et al. measure the ceiling at one channel set [4],
  not the slope.
- **G7. Power and thermal.** No published face power draw or head
  temperature rise for any expressive head; Ameca's 400 W is whole-robot
  mains [5]. §8.4 is an estimate awaiting measurement.
- **G8. Ear mechanism data.** Animal-ear DOF, range, and life are
  documented in hobby/animatronic sources [28][42], not in measured
  engineering literature; cat ear muscle counts are veterinary
  secondary figures [25][26].
- **G9. Licence-clean open expressive face.** No permissively licensed
  open-source deformable face design found; InMoov is CC BY-NC [47].
  (Negative result, search not exhaustive.)
- **G10. Long-term expression drift.** Whether a calibrated face stays
  calibrated as skin creeps, anchors migrate, and servos wear — Affetto
  hysteresis [44] and Emo self-modelling [9] address day-one calibration,
  not month-twelve drift.

## Sources

1. Tian, Kanade & Cohn, recognising action units for facial expression
   analysis — FACS 44 AUs, 30 muscle-based (12 upper, 18 lower), 7,000+
   combinations. https://pmc.ncbi.nlm.nih.gov/articles/PMC4157835/
2. Facial muscle count recount (~42–45 by convention, core face ~37)
   (**secondary**). https://www.praxis-galus.de/how-many-muscles-are-in-the-human-face-counted-muscle-group-by-muscle-group/
3. Neurobiology/anatomy of facial expressions in great apes — humans 24
   facial muscles, 17 mimetic; FACS 44 AUs.
   https://www.mdpi.com/2076-2615/14/23/3414/pdf
4. Schwarz et al. 2026, automated capture/transfer of human facial
   expressions to Ameca — recognition surprise 65%, fear 57.5%, anger
   12.5%, disgust 22.5% on robot; 13 controllable facial actuators in
   interface. https://pmc.ncbi.nlm.nih.gov/articles/PMC13054010/
5. Engineered Arts, Ameca specifications — 61 DOF (head 27, neck 5),
   8 MP eye cameras, ear microphones, silicone, 400 W.
   https://www.engineeredarts.com/robots/ameca/specs
6. Hanson Robotics summary — Frubber, servo faces, 60+ expressions,
   inconsistent totals (**secondary**). https://www.edgepedia.org/hanson-robotics
7. Sophia specification summary — 36 DOF head+neck, servo inventory
   (**secondary**). https://robohuman.org/product/sophia
8. Ishihara, Iwanaga & Asada 2021, facial flow lines of androids vs
   humans — Affetto 16 DUs listed, female android 9 actuators, missing
   curved flow lines/undulation. https://pmc.ncbi.nlm.nih.gov/articles/PMC8019968/
9. Hu et al. 2024, human-robot facial coexpression (Emo) — 26 actuators,
   magnetic skin attachment, pupil cameras, passive lip linkages.
   https://par.nsf.gov/servlets/purl/10699806
10. Columbia Engineering, Emo announcement — 26 actuators, silicone skin
    magnetic attach, smile prediction ~840 ms.
    https://www.engineering.columbia.edu/about/news/robot-can-you-say-cheese
11. Nishio, Ishiguro & Hagita, Geminoid HI-1 — 50 pneumatic actuators,
    13 in face, cast silicone skin, smooth/quiet rationale.
    https://www.researchgate.net/publication/221786072_Geminoid_Teleoperated_Android_of_an_Existing_Person
12. Ishiguro Lab robot pages — Geminoid HI-6/ERICA pneumatic actuators,
    silicone skin, external compressor (pages internally inconsistent
    on counts). https://sites.google.com/irl.sys.es.osaka-u.ac.jp/home/robot
13. Supranuclear eye movement abnormalities — saccade peak velocity
    >500°/s at 30°, duration <100 ms, blink ~200 ms.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC10564043/
14. Eye-metric characteristics table — saccade 30–700°/s, blink
    12–15/min, 300 ms. https://pmc.ncbi.nlm.nih.gov/articles/PMC8271947/table/sensors-21-04289-t004/
15. MG90S micro servo figures — 13.4 g, 1.8 kgf·cm at 4.8 V, 0.10 s/60°
    (compiled from TowerPro product page). https://www.tinkered.ai/components/mg90s
16. Dafarra et al., iCub3 avatar system — 4 head joints (eyes/eyelids),
    3 neck, DC motors 1/100 harmonic, cameras in eye bulbs, coupled
    eyelids single motor. https://arxiv.org/html/2203.06972v2
17. Blink-related default-mode activation — spontaneous blink 15–20/min.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC3545766/
18. Spontaneous blinking and brain health — 15–20/min, ~110 ms blackout.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11747640/
19. Neuronal correlates of eyeblinks — blink 200–400 ms, ~100 ms closure
    phase. https://www.nature.com/articles/s41598-023-39500-z
20. Hu et al. 2026, learning realistic lip motions — 10-DOF lip/jaw
    mechanism (4 corner, 3 upper, 2 lower, 1 jaw), servo + linkage +
    magnetic connectors, soft silicone lips.
    https://generalroboticslab.com/assets/files/papers/lip.pdf
21. PubMed record for [20] — abstract, 10-DOF mechanism.
    https://pubmed.ncbi.nlm.nih.gov/41533805/
22. Maximum voluntary bite force, 400 subjects — incisor ~122 N, first
    molar ~320 N. https://pmc.ncbi.nlm.nih.gov/articles/PMC8045831/
23. Occlusal loading modelling — chewing first molars 309–311 N, maximum
    biting 495–496 N, incisors 75/114 N (single subject, abstract).
    https://boneandjoint.org.uk/Search?SearchTerm=authorNames%3A%22Ackland%20D%22&ContentType=ArticlesAndAbstracts
24. Waltimo & Könönen 1993 — mean maximal molar bite 847 N men, 597 N
    women (abstract). https://pubmed.ncbi.nlm.nih.gov/8322012/
25. Cat ear pinna veterinary summary — 32 ear muscles, rotation to 180°,
    human 6 muscles (**secondary**). https://www.catster.com/lifestyle/ear-pinna-in-cat/
26. PetMD cat ear facts — 32 vs 6 muscles, 180° rotation (**secondary**).
    https://www.petmd.com/cat/general-health/cat-ear-facts
27. Breazeal et al. 2001, active vision for sociable robots (Kismet) —
    3 gaze + 3 neck + 15 face DOF, independent pan/coupled tilt, foveal +
    wide cameras. https://web.media.mit.edu/~cynthiab/Papers/breazeal-IEEEtransSMC-01.pdf
28. Anubis animatronic ear mechanism — ball-joint pivot, lever arm, ~30°
    lever travel, single-pivot loosening failure.
    https://www.hackster.io/dionocorbel/anubis-animatronic-head-ear-mechanism-prototype-36e3a4
29. Low motion-noise humanoid neck (HKU) — cable-driven 3-DOF neck +
    1-DOF jaw, motors in sound-insulated box, ≤30 dB(A).
    https://hub.hku.hk/handle/10722/213120
30. Automated synthesis of facial mechanisms, summary — 21 facial DOF,
    30 dB idle at 0.5 m vs 60–65 dB speech (**secondary, unverified**).
    https://www.engineermaxxing.com/veanors/papers/animatronic-facial-mechanisms.html
31. Saccadic eye movements overview — main-sequence values, latency
    ranges (**secondary**). https://www.sciencetechnologyblog.com/how-saccadic-eye-movements-work-and-what-they-reveal-37d548c5d07f3f881fba
32. Scholarpedia, human saccadic eye movements — latency ~200 ms typical,
    express 80–100 ms, duration 20–100+ ms.
    http://scholarpedia.org/w/index.php?title=Human_saccadic_eye_movements&oldid=121904
33. Spontaneous eyelid blink dynamics, 240 fps smartphone — mean 13/min,
    closure velocity 93 mm/s, ~50% incomplete (abstract).
    https://www.ncbi.nlm.nih.gov/pubmed/30893187
34. Videonystagmography blinking study — closing 0.10 s, opening 0.21 s,
    amplitude 9.1 mm, 18.4/min (abstract).
    https://pubmed.ncbi.nlm.nih.gov/17598124/
35. New perspective on spontaneous blinks — 14.9/min, 58.8% incomplete
    (abstract). https://pubmed.ncbi.nlm.nih.gov/23399377/
36. Human eye dimensions — ~24 mm diameter, pupil 2–8 mm (**secondary**).
    https://en.wikipedia.org/wiki/Human_eyes
37. Bite force after mandibular fracture fixation — control 421/394 N
    molars, 208 N anterior. https://pmc.ncbi.nlm.nih.gov/articles/PMC4025422/
38. De Leva segment table — head 6.94% male body mass.
    https://pmc.ncbi.nlm.nih.gov/articles/PMC13673559/table/tbl5/
39. Body segment data compilation — de Leva head+neck 6.94/6.68%
    (**secondary**). https://exrx.net/Kinesiology/Segments
40. Isometric neck strength (Cagnie et al.) — men flexion 24 Nm,
    extension 36.4 Nm; women 16.6/26.5 Nm (abstract).
    https://pubmed.ncbi.nlm.nih.gov/17964885
41. Three-dimensional isometric neck strength — men extension 52±11,
    flexion 30±5, lateral 36±8, rotation 15±4 Nm (abstract).
    https://www.ovid.com/jnls/spinejournal/abstract/00007632-200109010-00018~three-dimensional-isometric-strength-of-neck-muscles-in
42. Umamimi robotic horse ears — programmable animatronic ears, mood
    positions, random flicks (abstract).
    https://dl.acm.org/doi/10.1145/3295598.3295606?cookieSet=1
43. CB2 child robot paper — 130 cm, 33 kg, 56 actuators, 51 pneumatic,
    electric eyeballs/eyelids, silicone skin, eye cameras, ear
    microphones. https://www.researchgate.net/publication/224401376_CB2_A_child_robot_with_biomimetic_body_for_cognitive_developmental_robotics
44. Ishihara et al. 2018, identification/evaluation of Affetto face
    system — 116 surface points, hysteretic sigmoid model, pneumatic
    actuators, transmission types, open-loop majority.
    https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00119/pdf
45. Sandini, Metta & Vernon, iCub platform — 53 DOF, head 6 (azimuth/
    vergence, coupled tilt, neck 3), LED expression, mechanised eyelids.
    https://www.readkong.com/page/the-icub-cognitive-humanoid-robot-an-open-system-research-7606355
46. Pan et al. 2020, realistic and interactive robot gaze (Disney) —
    19-DOF bust, 9 used for gaze (neck 3, eyes 2, eyelids 2, brows 2).
    https://la.disneyresearch.com/publication/realistic-and-interactive-robot-gaze/
47. InMoov summary — ~28 servos whole robot, jaw/eyes/neck servos,
    CC BY-NC parts (**secondary**). https://www.edgepedia.org/inmoov
48. Tadesse dissertation, human-like facial expressions with artificial
    muscles and skin — porosity lowers skin force; SMA baby head;
    artificial-muscle requirement shortfall (abstract).
    https://vtechworks.lib.vt.edu/items/512a04bc-60e4-47d1-91cb-c04a25a4a59f
49. Ameca Desktop vendor page — 27 facial DOF + 5 neck, 32 total
    (search summary). https://www.engineeredarts.com/robots/ameca-desktop
50. Face actuators overview — Columbia lip robot difficulty with closure/
    pucker, 80–300 ms anticipation (**secondary**).
    https://humanoid.guide/humanoid-robot-face-actuators/
51. IEEE Spectrum, Disney robotic gaze — gaze behaviour states, bust DOF
    summary (**secondary**). https://spectrum.ieee.org/disney-research-robotic-gaze
52. Bickel et al., physical face cloning (Disney Research) — optimised
    silicone skin geometry + actuation against captured expressions.
    https://thomaszewski.com/assets/pdf/physical-face-cloning.pdf
53. Biomimetic facial multilayer structure patent application — asserts
    existing face skin 3–8 mm single-layer (**patent assertion,
    unverified**). https://eureka.patsnap.com/patent/CN123231419A
54. Viseme set documentation — 15 visemes, MPEG-4/Oculus set.
    https://docs.lokutor.com/sdk/visemes
55. Lip-sync visemes documentation — 15 visemes, OpenXR/MPEG-4.
    https://docs.inworld.ai/tts/capabilities/lipsync
56. Active soft pinnae summary — movable cat-like ears localise sound
    (**secondary**). https://spectrum.ieee.org/wiggly-robotic-cat-ears-sure-why-not
57. ROBOTIS XM430-W210 specifications — 82 g, 3.0 Nm stall at 12 V,
    77 rpm no-load, 40 mA standby.
    https://docs.robotis.com/docs/systems/turtlebot3/more_info/
58. Micro servo brand comparison — MG90S 42 dBA, 10,000-cycle durability
    claim (**secondary, unverified method**).
    https://microservomotor.com/micro-servo-motors-in-robotics/comparing-micro-servo-brands-robotics.htm
59. Clone micro-servo listing — "below 40 dB" claim (**unverified
    marketing**). https://www.amazon.com/dp/B0FP2Q6X9C/ref=cm_sw_r_cso_cp_apin_dp_CW32S1GYWZM7Y1Z0NYHE
60. JST Asada project platforms — CB2 pneumatic control difficulty, dead
    time, maintainability, not self-contained.
    https://www.jst.go.jp/erato/asada/en/socio-si/research-platforms.html
61. Twelve-DOF baby humanoid head with SMA actuators — Biometal/Flexinol,
    35 pulleys, 140×90×110 mm head (abstract).
    https://experts.umn.edu/en/publications/twelve-degree-of-freedom-baby-humanoid-head-using-shape-memory-al/
62. Jayatilake & Suzuki 2010, multiple SMA hybrid actuator for facial
    expressions — silence rationale, cooling/hysteresis limits.
    https://fileadmin.cs.lth.se/ai/Proceedings/ICRA2010/MainConference/data/papers/2094.pdf
63. Choi et al. 2004, face robot actuated by dielectric-elastomer
    artificial muscle — seven module types, six expressions.
    https://koreascience.kr/article/CFKO200433239343171.pdf
64. Dielectric elastomer actuators for facial expression (Wang & Zhu) —
    DEA masseters, speech-comparable jaw displacement (index summary).
    https://www.science.gov/topicpages/d/dielectric+elastomer+artificial
65. MG90S wiring/current guidance — moving/stall current estimates
    (**secondary**). https://arduino.lk/kb/article/mg90s-servo-arduino-esp32
