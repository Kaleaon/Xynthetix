# Contact Force Limits — Executable Model

**Status:** model note, 2026-12-20 (Sunday build & verify, serving the
landscape & safety workstream — the rotation the 2026-12-13 log entry
pointed to). Companion to
[safety-standards-personal-robots.md](safety-standards-personal-robots.md):
that note is the research; this page and `safety/` are its §4 — the
ISO/TS 15066 Annex A force/pressure table and the body model that
turns force limits into speed limits — made runnable, plus four
consequences the note states in words (or not at all) and this model
puts numbers on.

**Provenance warning, unchanged from the note.** The 29-location
table in the code is a secondary-source reproduction of ISO/TS 15066
Annex A, Table A.2 (DGUV FB HM-080 and a Fraunhofer IGCV template as
compiled by Physical AI Lab, cross-checked against Pilz's HRC
poster). The authoritative values are in the paid standard
(ISO/TS 15066:2016 Annex A, retained in ISO 10218-2:2025 Annex M),
secondary sources disagree on some rows, and the limits are
pain-onset thresholds, not injury thresholds and not design
targets. Nothing here is a compliance claim. The note's Sources
section carries the citations; no new external sources were opened
for this model.

**What was built.** A standard-library-only Python package,
`safety/`, with `tests/test_safety.py` pinning every number. Run it:

```
python -m safety                       # speed tables + derived findings
python -m unittest discover -s tests   # 115 tests: 21 braid + 32 thermal
                                       # + 29 sensing + 33 safety
```

**What it computes.** `safety/contact.py` — one function per formula
in the note's §4, with the section cited in each docstring:

| Function | Note section | What it does |
|---|---|---|
| `BODY_LOCATIONS` / `location` | §4.2 | The 29-row table; transient = 2× quasi-static, except the 3 head/face rows at 1× |
| `pressure_n_per_cm2` / `min_contact_area_cm2` | §4.1 | Mean pressure and the patch a force needs |
| `check_contact` | §4.1 | Force and pressure limits checked together; names the binding one |
| `crossover_area_cm2` | §4.2 (derived) | Patch area where force and pressure limits bind equally |
| `weight_equivalent_kg` / `fraction_of_body_weight` | §4.2 (derived) | A force limit read as a resting load |
| `BODY_REGIONS` / `region` | §4.3 | The 9-row body model: transient force, spring, effective body mass |
| `reduced_mass_kg` / `effective_robot_mass_kg` | §4.3 | μ = 1/(1/m_H + 1/m_R); m_R = M/2 + payload |
| `max_relative_speed_m_s` / `impact_force_n` | §4.3 (+ derived inverse) | v = F/√(μk) and its inverse |
| `energy_limit_j` | §4.3 | E = F²/(2k) |
| `deflection_at_limit_mm` | §4.3 (derived) | Body-spring compression at the limit, x = F/k |
| `speed_floor_m_s` | §4.3 (derived) | Allowed speed as robot mass → ∞ |
| `series_spring_n_per_mm` + padding argument | §4.3 (derived) | Robot-side padding in series with the body spring |

**Validation — doc number vs model output.** Every row is covered by
a test that recomputes the expected value from the formula in the
note, independently of the model code:

| Check (note §) | Doc number | Model output |
|---|---|---|
| Pressure example (§4.1) | 140 N over 1 cm² = 140, over 10 cm² = 14 N/cm² | match |
| Binding quasi-static forces (§4.2) | face 65, chest 140, abdomen 110, shin/calf 130 N | match |
| Transient multiplier (§4.2) | 2× everywhere except head/face | match, all 29 rows |
| Effective robot mass (§4.3) | 20 kg moving + 2 kg payload → m_R = 12 kg | 12 kg |
| Reduced masses at m_R = 12 (§4.3) | 0.57 / 1.71 / 2.40 / 9.23 / 10.34 kg | match to 0.01 |
| Energy limits, 9 regions (§4.3) | 0.52 … 2.59 J | match to 0.01 J |
| Max speeds at m_R = 12, 9 regions (§4.3) | 1.35 / 1.22 / 1.12 / 0.74 / 0.58 / 0.72 / 0.75 / 0.61 / 0.33 m/s | match to 0.01 m/s |
| Energy identity (§4.3) | E = F²/(2k) | ½μv² at the speed limit equals it, all 9 regions |

Nothing in the note's §4 arithmetic failed; the whole speed table
reproduces at the note's own rounding.

**Four derived findings.** Computations from the note's own table
and formulas — no new measurements, and they inherit the table's
secondary-source caveat:

1. **Padding past ~1.3 cm² buys nothing under this table; a point
   contact is pressure-bound everywhere.** The crossover patch area
   F_limit/p_limit — where the force and pressure ceilings bind at
   the same load — spans only 0.47 cm² (dominant forefinger pad,
   140/300) to 1.31 cm² (shoulder joint, 210/160) across all 29
   locations, and it is the same area for quasi-static and
   transient contact because both limits scale together. So any
   contact patch wider than ~1.3 cm² (a 13 × 10 mm patch) is
   governed purely by the force limit at every location, and any
   patch narrower than ~0.47 cm² is governed purely by pressure.
   Edge radii and padding earn their keep by getting a contact out
   of the sub-cm² regime; beyond that, only reducing force helps.
   (Mean pressure only — a real patch has pressure peaks the table
   model does not see.)
2. **Robot mass costs speed only where the person is heavy, and
   every region has a floor.** The note warns that a 100 kg body
   "drives the allowable speed down further" than its 20 kg-arm
   example; the model says by how much, and where it stops. At
   m_R = 50 kg (a 100 kg body's M/2, no payload) the chest limit
   falls 0.58 → 0.38 m/s and lower legs 0.33 → 0.19 m/s, but hands
   barely move, 1.35 → 1.33 m/s, because the hand's 0.6 kg
   effective mass caps μ no matter what the robot weighs. As
   m_R → ∞ each region approaches a floor F/√(m_H·k) — chest
   0.28 m/s, abdomen 0.35, lower legs 0.12, hands 1.32 — so mass
   past a point stops costing speed: the penalty saturates, it
   does not run away. The energy ceiling E = F²/(2k) never
   contained robot mass in the first place; a heavier body must
   arrive slower to deliver the same capped energy.
3. **Resting weight busts the quasi-static limits on its own —
   speed limiting does not cover leaning.** Read as resting loads,
   the sternum's 140 N is 14.3 kg (14% of a 100 kg body's weight),
   the abdomen's 110 N is 11.2 kg, the shin/calf 130 N is 13.3 kg,
   and the face's 65 N is 6.6 kg. A body that leans, rests a limb,
   or slumps onto a person can exceed clamping limits at zero
   speed, with no impact for the §4.3 model to bound. The design
   consequence is active unloading — contact-force ceilings
   enforced by sensing and control (the tendon/tactile work in
   [tendon-force-sensing.md](tendon-force-sensing.md) and its
   model), plus a power-loss state that does not leave dead weight
   on whoever is underneath — not a speed cap.
4. **Soft padding is a real speed lever, priced in travel.** The
   standard's model has one spring (the person's); a compliant
   layer on the robot side compresses in series with it, so
   k_eff = 1/(1/k_body + 1/k_pad) and the allowed speed rises by
   √(k_body/k_eff). Chest padding as soft as the chest spring
   itself (25 N/mm) raises the m_R = 12 limit ×1.41 (0.58 →
   0.82 m/s) — but total compression at the 280 N limit doubles,
   11.2 → 22.4 mm, and the gain exists only while the padding has
   travel left: bottomed-out padding is a hard contact at the
   higher speed. For scale, the bare body-spring deflections at
   the limit run 3.7 mm (hands) to 22.0 mm (abdomen) — the model
   already assumes centimetres of give in the person. Padding
   thickness is therefore a safety dimension with a number on it,
   not upholstery; whether a certification body would credit the
   series-spring argument is unverified, and the standard's model
   as reproduced contains no padding term.

**Limitations.** The table is a secondary-source reproduction
(note gap G1) — if a row is wrong in the reproduction, it is wrong
here, identically. The body model is a single undamped spring per
region: no damping, no contact duration, no distinction between a
limb that can recoil and one backed by furniture (that is the
quasi-static case, which needs measurement on the real robot, as
the note says). Mean pressure ignores patch shape and peaks. The
padding extension is elementary series-spring physics applied to a
model that does not contain it — design exploration, not a
compliance route. Head contact remains excluded-by-layout, not
limited; the model will happily compute a face number, and using
it as a design allowance would contradict the guidance the table
comes from.

**Next steps this sets up.** When a first limb or torso segment
exists, `check_contact` and `impact_force_n` are the bench
arithmetic for the PFMD-style measurements the note's §5.2
describes: measured force + measured patch in, utilisation and
binding limit out. Finding 3 sets a requirement the control work
should carry explicitly — a quasi-static contact ceiling with
active unloading, separate from any transient speed limit.
