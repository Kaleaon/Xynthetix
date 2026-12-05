# Safety standards landscape for personal robots

**Date:** 2026-12-05 (Saturday — landscape & safety rotation)
**Status:** research note, not a compliance claim. Nothing in this document
certifies any Xynthetix design against any standard. It maps the standards
that exist, what they actually require in testable terms, how compliance is
demonstrated, and which of their rules a human-scale soft body should design
in from the start.

**How to read this document.** Most ISO and IEC robot-safety standards are
paywalled: the full normative text costs hundreds of dollars per document and
may not be quoted here. Where this note states a clause number, a limit, or a
requirement, the source is either the standard's own public catalogue page
(ISO Online Browsing Platform / IEC Webstore), a freely published preview, or
a secondary reproduction that is named as such. **Numbers taken from
secondary sources are flagged in the text and in §10** — the two independent
public reproductions of the ISO/TS 15066 body-region table agree with each
other row for row, which is why that table is reproduced here, but the
authoritative values live in the paid standard and should be checked against
it before any design decision depends on them. Anything this run could not
confirm is marked **UNVERIFIED** and collected in §11.

**Scope of the note.** Personal robots that work in direct contact with
untrained people — which is where a synthetic body lives — and the standards
that surround them: ISO 13482 (personal care / service robots) at the centre,
the industrial-robot family that supplies the only published contact-force
numbers, the test-method documents, the North American SCIEE route, and the
EU conformity law that decides what any of it is worth in practice. Medical
devices, industrial cells behind fences, toys, and military robots are out of
scope except where a boundary needs stating.

---

## 1. The map at a glance

| Document | What it is | Robot types / scope | Status, Dec 2026 |
|---|---|---|---|
| ISO 13482:2014 | Type-C safety standard for personal care robots | Mobile servant, physical assistant, person carrier; earthbound, ≤ 20 km/h | Published Feb 2014; reviewed/confirmed 2020; stage 90.92 (to be revised) |
| ISO 13482, ed. 2 | Same standard, widened to service robots (personal + professional/commercial) | Service robots incl. physical contact; industrial and medical still excluded | Stage 60.00, under publication; FDIS voting closed 2026-11-11; not yet published |
| ISO 10218-1:2025 | Type-C safety standard, industrial robots (the robot) | Industrial robots; adds Class I/II, cybersecurity, PL/SIL table | Published 5 Feb 2025, ed. 3 |
| ISO 10218-2:2025 | Type-C safety standard, robot applications and cells | Industrial robot applications/cells; absorbs ISO/TS 15066 collaborative content | Published 5 Feb 2025, ed. 2 |
| ISO/TS 15066:2016 | Technical specification, collaborative robots | Collaborative industrial applications; Annex A body-region force/pressure limits | Published 2016; stage 90.92 (to be revised); content now in ISO 10218-2:2025 Annex M |
| ISO/TR 20218-1:2018 | Technical report, end-effector safety design | Industrial robot end-effectors (grippers, EOAT) | Published Aug 2018; guidance only, not certifiable |
| ISO/TR 23482-1:2020 | Technical report, safety-related test methods for ISO 13482 | Personal care robots, same targets as ISO 13482 | Published Feb 2020 |
| ISO/TR 23482-2:2019 | Technical report, application guidance for ISO 13482 | Personal care robots; risk-assessment worked examples | Published 2019 |
| ISO/PAS 5672:2023 | Publicly available specification, force/pressure measurement methods | Collaborative applications, industrial or professional service use | Published Nov 2023; PAS, max 6-year life |
| ISO 18646-1…5 | Performance criteria + test methods for service robots | Wheeled locomotion (2016), navigation (2019, rev. 2024), manipulation (2021), lower-back support (2021), legged locomotion (Jul 2026) | Published; parts 1 and 3 under review |
| ISO 22166-1:2021 | Modularity for service robots, general requirements | Service-robot modules; explicitly **not** a safety standard | Published 2021, stage 90.92; ed. 2 at committee-draft stage 30.60 |
| IEC 63327:2021 | Safety of automatic floor treatment machines, commercial indoor use | Floor machines only; **explicitly excludes ISO 13482 robots** | Published 4 May 2021, ed. 1 |
| UL 3300 (ANSI/CAN/UL 3300) | Safety standard for SCIEE robots (service, communication, information, education, entertainment) | Commercial SCIEE robots used by/near the general consumer; supplements UL 62368-1 / UL 60335-1 | 1st ed. 14 May 2024; revision ANSI/CAN/UL 3300:2026 dated 14 Aug 2026 |
| ISO/CD 25785-1 | Safety requirements for dynamically stable industrial mobile robots (legged, wheeled, other) | Robots needing active control to stay balanced | Committee draft, stage 30.60; **not a standard, not certifiable** |
| ISO 12100:2010 | Type-A standard: risk assessment and risk reduction, general principles | All machinery | Published 2010; ISO/DIS 12100.3 draft in progress (Oct 2026) |
| ISO 13849-1:2023 | Safety-related parts of control systems, general principles for design | All machinery incl. robots | Published 27 Apr 2023, ed. 3; replaces 2015 |
| Regulation (EU) 2023/1230 | EU Machinery Regulation (law, not a standard) | All machinery placed on the EU market | Applies 20 Jan 2027; repeals Directive 2006/42/EC |

The single most important structural fact in the table: **as of December 2026
there is no published safety standard that covers a walking, human-scale,
AI-driven body as a complete system.** ISO 13482:2014 covers the personal-care
categories a body resembles, but it predates modern humanoids, admits it has
no exhaustive impact-injury data, and is being replaced. ISO 10218:2025 is
the current industrial baseline but is written for arms and cells, not
bipeds. ISO 25785-1, the draft that would cover a machine that falls over
when power or control is lost, is still a committee draft. A body programme
therefore has to assemble its safety case from ISO 13482's hazard framework,
the ISO 10218 family's contact limits, and its own fall/thermal/electrical
analysis — and say so plainly, rather than claiming any one standard covers
it.

---

## 2. ISO 13482:2014 — the centre of the map

### 2.1 What it is and what it covers

ISO 13482:2014, *Robots and robotic devices — Safety requirements for
personal care robots*, published February 2014, is the international
type-C safety standard for robots that work close to people outside
factories [1]. It "specifies requirements and guidelines for the inherently
safe design, protective measures, and information for use of personal care
robots" [1], and it "covers human-robot physical contact applications" —
the sentence that makes it the closest existing standard to a synthetic
body [1]. It was last reviewed and confirmed in 2020 [5].

A *personal care robot* is a service robot that "performs actions
contributing directly towards improvement in the quality of life of humans,
excluding medical applications" [4]. The standard organises them into
three types [1, 4]:

- **Mobile servant robots** — capable of travelling to perform serving
  tasks in interaction with humans, such as handling objects or exchanging
  information [4].
- **Physical assistant robots** — physically assist a user to perform
  required tasks by providing supplementation or augmentation of personal
  capabilities [4]. These may be fastened to a human during use
  (restraint-type) or not (restraint-free) [4]. Wearable exoskeletons sit
  here [5].
- **Person carrier robots** — transport humans to an intended destination
  [4].

The standard also covers robotic devices used in personal care
applications, which are treated as personal care robots [1]. Its scope is
limited primarily to human-care-related hazards, but where appropriate it
includes domestic animals and property (defined as safety-related objects),
when the robot is properly installed and maintained and used for its
intended purpose or under reasonably foreseeable conditions [1].

### 2.2 What it does not cover

ISO 13482:2014 does not apply to [1]:

- robots travelling faster than **20 km/h**;
- robot toys;
- water-borne robots and flying robots;
- industrial robots, which are covered in ISO 10218;
- robots as medical devices;
- military or public-force application robots.

It is limited to earthbound robots, and it is not applicable to robots
manufactured before its publication date [1]. The exclusion list matters
for a body programme in two directions: a body that is also a medical
device, or one that moves faster than 20 km/h, steps outside the standard
entirely; and a body that is neither industrial nor medical has no other
type-C standard to fall back on, which is why 13482 is the centre even
though it was not written for humanoids.

### 2.3 The hazard list — the minimum set

ISO 13482 "presents significant hazards and describes how to deal with
them for each personal care robot type" [1], and deals with "all
significant hazards, hazardous situations or hazardous events as described
in Annex A" [1]. The hazard list in the standard is the **minimum set** a
hazard-identification methodology should cover; hazards arising from a
particular design, intended use, or reasonably foreseeable misuse must be
added [4]. The 22 items, as summarised from the standard text [4]:

1. battery-charging hazards; 2. energy storage and supply hazards;
3. hazards due to robot startup; 4. hazards due to robot shape;
5. hazards due to noise; 6. hazards due to lack of awareness;
7. hazardous vibration; 8. hazardous substances and fluids;
9. hazardous environmental conditions; 10. extreme temperatures;
11. hazardous nonionizing radiation; 12. hazardous ionizing radiation;
13. electromagnetic interference (EMI) / electromagnetic compatibility
(EMC) hazards; 14. stress, posture, and usage hazards;
15. hazards due to robot motion; 16. collision with objects, obstacles,
or ground conditions that can cause harm; 17. hazardous physical contact
during human-robot interaction; 18. insufficient durability;
19. hazardous autonomous action; 20. hazardous contact with moving
parts; 21. hazards due to localization and navigation errors;
22. other hazard items.

Two features of that list deserve attention. First, **hazardous autonomous
action (19)** is a first-class hazard in a 2014 standard — the standard
requires the robot to be designed so that an incorrect autonomous decision
or action does not cause unacceptable risk of harm, which is directly
relevant to any learned or model-based controller [4]. Second, the
standard is candid about its own limits: "for hazards related to impact
(e.g. due to a collision) no exhaustive and internationally recognized
data (e.g. pain or injury limits) exist at the time of publication" [1].
That admission is why ISO 13482:2014 contains no body-region force table
of its own — the numbers had to come later, from the collaborative-robot
work described in §4.

### 2.4 Risk assessment: ISO 12100 as the method

Clause 4 of ISO 13482 is risk assessment, and the method is ISO 12100
[29]. ISO 12100:2010 is the type-A parent standard for all machinery
safety: it sets out the iterative loop — determine the limits of the
machine (intended use, life-cycle phases, foreseeable misuse, users,
environment), identify hazards, estimate risk (severity of harm ×
probability of harm, with probability broken into frequency/duration of
exposure, probability of the hazardous event, and possibility of
avoidance), evaluate whether the risk is acceptable, reduce it, and go
round again [25]. A draft revision, ISO/DIS 12100.3, was in progress as
of October 2026 [10].

Risk reduction follows the **three-step method in a fixed order** [25]:

1. **Inherently safe design** — eliminate the hazard or reduce the risk by
   design (lower force, lower speed, remove pinch points, round edges).
2. **Safeguarding and complementary protective measures** — guards,
   interlocks, safety functions, emergency stops, energy isolation.
3. **Information for use** — warnings, markings, manuals, training.

The order is load-bearing: "safeguarding measures can fail, and
information for use may be ignored. Therefore, having an inherently safe
robot should be the preferred option for risk reduction" [4]. For each
hazard, ISO 13482's safety-requirement clauses are structured in five
sections: (1) general, (2) inherently safe design, (3) safeguarding and
complementary protective measures, (4) information for use, and
(5) verification and validation [4].

The standard also recognises that not all users can read a handbook or
notice a warning sign — children, elderly people, people with mental
impairments, animals, guests, third parties in public areas — and
requires that where information for use will foreseeably not be
available to certain groups, "this shall not lead to additional risks"
[4]. For a body meeting untrained people, that clause rules out "the
user should have read the manual" as a safety argument.

### 2.5 Safety-related control system: PL / SIL for seven functions

Where protective measures are implemented through a control system,
ISO 13482 requires defined performance levels (PL, per ISO 13849-1) or
safety integrity levels (SIL, per IEC 61508) for the control-system
functions, depending on the type of personal care robot [4]. A PL or SIL
must be defined for each of the following functions when used [4]:

(a) emergency stop; (b) protective stop; (c) limits to workspace;
(d) safety-related speed control; (e) safety-related force control;
(f) hazardous collision avoidance; (g) stability control (including
overload protection).

The underlying reliability language comes from ISO 13849-1, whose current
edition is ISO 13849-1:2023 (published 27 April 2023, replacing the 2015
edition) [26, 27]. It expresses the reliability a safety function must
achieve as a required performance level, PLr, from PL a (lowest) to
PL e (highest), derived from a risk graph over three parameters —
severity of injury (S1 slight/reversible, S2 serious/irreversible or
death), frequency/duration of exposure (F1 seldom/short, F2 frequent/
long), and possibility of avoiding the hazard (P1 possible under some
conditions, P2 scarcely possible) [25]. The 2023 edition adds that the
probability of the dangerous event occurring is considered separately
from the P parameter, and that if it is demonstrably low the PLr may be
reduced by one level, but not below PL a, with justification and
documentation [26]. The 2023 edition also folds the validation
requirements previously in ISO 13849-2:2012 into part 1 [27]. For
collaborative applications the commonly cited target is PL d, Category 3
(Pilz's HRC guidance starts its risk assessment at PLr d, Cat. 3 for
power-and-force-limiting systems) [8] — **secondary source; the PL a
robot standard itself assigns PLr per function from the risk assessment,
not by blanket rule.**

ISO 13482 foresees four operational modes — autonomous, semiautonomous,
manual, and maintenance — distinguished by who initiates action, how
often a human intervenes, and how much supervision the human provides
[4]. A body programme needs all four defined and separated: maintenance
mode in particular must be a distinct, deliberately entered state with
its own speed/force envelope, not "autonomous mode with a person nearby".

### 2.6 Verification and validation

Recommended verification and validation methods in ISO 13482 include
(1) inspection; (2) practical tests; (3) measurement; (4) observation
during operation; (5) examination of circuit diagrams; (6) examination
of software; (7) review of task-based risk assessment; and (8)
examination of layout drawings and relevant documents [4]. Note what is
absent: the standard "does not explicitly require or recommend the
involvement of end users in these verification and validation methods"
[4] — a gap a body programme should close voluntarily, since its end
users are the people being touched.

### 2.7 Status: the second edition is at the door

As of this writing, ISO lists ISO 13482 edition 2 — retitled *Robotics —
Safety requirements for service robots* — as **under publication, stage
60.00**, with FDIS voting closed on 2026-11-11, and states it "will
replace ISO 13482:2014" [2]. The abstract says it covers service robots
in personal **and** professional/commercial applications, considers
conditions for physical human-robot contact, and adds information on
functional safety; industrial and medical robots remain excluded [2, 5].
The European parallel vote on FprEN ISO 13482 started 17 September 2026
under CEN/TC 310 [30, 33]. Edition 1 remains the published version until
edition 2 is actually published [5].

What is known about the revision's direction, from secondary reporting:
it was undertaken so the standard would reflect robot types actually on
the market, and person carrier robots were initially dropped from the
scope on the grounds that most are human-piloted [30]. **UNVERIFIED:**
whether person carriers survive in the final text, what functional-
safety additions it makes, and its publication date. Practical rule:
design to the 2014 framework, track edition 2, do not claim it.


## 3. The industrial neighbours: ISO 10218 and the collaborative turn

### 3.1 ISO 10218-1/-2:2025

ISO 10218 is the type-C safety standard for industrial robots, in two
parts: part 1 covers the robot itself (manufacturers), part 2 the robot
application and cell (integrators) [9, 10]. Both were republished
5 February 2025 — ISO 10218-1:2025 (ed. 3, 95 pages) and
ISO 10218-2:2025 (ed. 2, 223 pages) — replacing the 2011 editions [9].

Four changes in the 2025 editions matter for a body programme [9, 10]:

- **Collaborative content absorbed.** The requirements for collaborative
  applications formerly in ISO/TS 15066 are now in the standard itself,
  mostly in part 2 — the biomechanical limits in informative Annex M, the
  speed-and-separation-monitoring distance in Annex L, power-and-force-
  limiting requirements in clause 5.14.6, biomechanical limits in clause
  6.3.3, and PFL validation in Annex N [6, 9]. The foreword of
  ISO 10218-2:2025 lists "incorporating safety requirements for
  collaborative applications (formerly, the content of ISO/TS 15066)" [6].
- **Class I / Class II.** Part 1 divides robots into two risk classes for
  the functional-safety requirements. Class I covers lower-risk platforms
  — typically payload ≤ 10 kg and end-effector speed ≤ 250 mm/s — which
  can use PL b to c safety functions; Class II covers everything else
  (heavy payloads, high speeds, operation in shared human spaces) [9].
  A 100 kg human-scale body is Class II by any reading.
- **Cybersecurity requirements.** The 2025 editions add cybersecurity
  requirements, including a transmission-category framework for safety-
  related communication [9, 10]. An attacker who can change a safety
  setting is a safety problem, not just an IT problem.
- **Normative PL/SIL table.** Part 1 adds a normative table of required
  PL or SIL per safety function [9].

The 2025 editions also changed vocabulary in a way that corrects a
common misunderstanding: they no longer use the terms "collaborative
robot" or "collaborative operation" — **only the application can be
collaborative** [10]. A robot sold as a "cobot" is not a collaborative
application; the application, with its task, tool, workpiece, and
environment, is what gets assessed. That distinction applies directly to
a body: the body is not safe or unsafe in the abstract; each deployment
— who it touches, where, at what speed — is the unit of assessment.

Europe adopted the 2025 editions as EN ISO 10218-1/-2:2025, and the US
adopted them as ANSI/A3 R15.06-2025 (published October 2025), which adds
a Part 3 for users [6, 10]. The 2025 editions were cited in the EU
Official Journal under the Machinery Directive by Decision (EU)
2026/2015, published 7 September 2026; the 2011 editions remain cited
until 20 January 2027 [9].

### 3.2 ISO/TS 15066:2016 — where the numbers live

ISO/TS 15066:2016, *Robots and robotic devices — Collaborative robots*,
is a Technical Specification (not a full standard) published in February
2016 that defined the safety requirements for collaborative industrial
robot systems [9]. It is still listed by ISO as published, at stage 90.92
("to be revised"), last reviewed and confirmed in 2022 [6]. Its successor
project is ISO/AWI 15066-1, *Robotics, physical contact with robots,
Part 1: Biomechanical thresholds and data* (stage 20.00 since 23 June
2025) [9]. New projects should design to ISO 10218-2:2025 and treat
TS 15066 as the source of the same numbers [6].

TS 15066 describes four ways a robot and a person can share space
(retained in ISO 10218-2:2025 clause 5.14) [6]:

1. **Safety-rated monitored stop** — the robot stops while a person is
   inside the shared space and resumes when the person leaves.
2. **Hand guiding** — a person moves the robot directly with a guiding
   device near the end effector.
3. **Speed and separation monitoring (SSM)** — sensors track the person
   and the robot slows or stops to keep a minimum distance.
4. **Power and force limiting (PFL)** — contact can happen, but the robot
   is designed and set up so forces and pressures stay below body-region
   limits.

The force and pressure tables matter only for PFL; the other three
methods aim to prevent contact altogether [6]. For a body that is *meant*
to touch people — hugging, holding, assisting — PFL is the only one of
the four that describes the intended interaction at all, which is why §4
is the most load-bearing section of this note.

### 3.3 ISO/TR 20218-1:2018 — end-effectors

ISO/TR 20218-1:2018, *Robotics — Safety design for industrial robot
systems — Part 1: End-effectors*, is a published Technical Report giving
guidance on safety measures for the design and integration of end-
effectors (grippers, suction cups, magnetic holders, welding torches,
cutting tools) [23]. It covers hazard finding for end-effectors, safe
design principles, managing risk on loss of power/vacuum/energy, safety-
related control functions for end-effectors, end-effectors in
collaborative applications, and the safety information manufacturers must
provide [23]. It is a Technical Report, not an International Standard:
it gives guidance, not rules, and is not a basis for certification [23].
It also gives no force limits, numeric thresholds, or PL values of its
own — for those it points back to ISO 10218 and ISO/TS 15066 [23].
Part 2 (ISO/TR 20218-2:2017) covers manual load/unload stations [23].
Note the dating problem: TR 20218-1 was written against ISO 10218-2:2011,
which the 2025 edition has replaced, so it should be read alongside the
current 10218 editions rather than the edition it cites [23].

For a body programme the transferable lesson is about **hands**: a hand
is an end-effector, and the hazards TR 20218-1 names — a held part
dropping on loss of energy, crushing or pinching from gripper jaws,
loss of vacuum/magnetic force causing part release, sharp edges or hot
surfaces on tools — map directly onto tendon-driven fingers, including
the specific failure "tendon goes slack on power loss, fingers open, held
object drops" and its inverse "tendon locks, fingers cannot release".

---

## 4. The numbers: force and pressure limits (ISO/TS 15066 Annex A)

### 4.1 What the table is

ISO/TS 15066 Annex A, Table A.2, sets maximum permissible force and
pressure values for 29 body locations grouped into 12 body regions,
based on pain-onset research [6]. The same limits are retained in
ISO 10218-2:2025 Annex M [6]. Two contact types are distinguished:

- **Quasi-static contact** (clamping): a body part is trapped between the
  robot and something else, so force is sustained. These are the lower
  limits.
- **Transient contact** (impact): a short impact where the body part can
  move away. These limits are twice the quasi-static values for every row
  except the head and face rows (see below) [6].

Both a force limit **and** a pressure limit apply at once: exceeding
either one means the requirement is not fulfilled [7]. Pressure is what
makes padding and edge radii safety measures rather than cosmetics — the
same 140 N spread over 1 cm² is 140 N/cm² and over 10 cm² is 14 N/cm².

**Provenance warning.** The table below is reproduced from two public
sources that agree for every row shown: DGUV information sheet
FB HM-080 (whose limits were taken over into TS 15066) and a Fraunhofer
IGCV measurement template, as compiled by Physical AI Lab [6], and
confirmed against Pilz's published HRC poster, which prints the same
values [8]. The authoritative values are in the paid standard.
**Secondary sources disagree on some rows** — one widely read guide
prints roughly half these values for several regions [38] — so treat
this table as the best public reproduction, not the standard itself, and
verify against ISO 10218-2:2025 Annex M before any certification-
relevant decision. Researchers also describe the limits as preliminary,
because they came from a literature survey (Behrens et al.) rather than
a single definitive study [6].

### 4.2 The table (secondary-source reproduction of Annex A, Table A.2)

| Body location | Quasi-static pressure (N/cm²) | Transient pressure (N/cm²) | Quasi-static force (N) | Transient force (N) |
|---|---|---|---|---|
| Forehead (skull/forehead) | 130 | 130 — no multiplier | 130 | 130 — no multiplier |
| Temple (skull/forehead) | 110 | 110 — no multiplier | 130 | 130 — no multiplier |
| Masticatory muscle (face) | 110 | 110 — no multiplier | 65 | 65 — no multiplier |
| Neck muscle | 140 | 280 | 150 | 300 |
| 7th neck vertebra | 210 | 420 | 150 | 300 |
| Shoulder joint | 160 | 320 | 210 | 420 |
| 5th lumbar vertebra | 210 | 420 | 210 | 420 |
| Sternum (chest) | 120 | 240 | 140 | 280 |
| Pectoral muscle (chest) | 170 | 340 | 140 | 280 |
| Abdominal muscle | 140 | 280 | 110 | 220 |
| Pelvic bone | 210 | 420 | 180 | 360 |
| Deltoid muscle | 190 | 380 | 150 | 300 |
| Humerus (upper arm) | 220 | 440 | 150 | 300 |
| Radial bone (forearm) | 190 | 380 | 160 | 320 |
| Forearm muscle | 180 | 360 | 160 | 320 |
| Arm nerve | 180 | 360 | 160 | 320 |
| Forefinger pad, dominant hand | 300 | 600 | 140 | 280 |
| Forefinger pad, non-dominant hand | 270 | 540 | 140 | 280 |
| Forefinger end joint, dominant | 280 | 560 | 140 | 280 |
| Forefinger end joint, non-dominant | 220 | 440 | 140 | 280 |
| Thenar eminence | 200 | 400 | 140 | 280 |
| Palm, dominant hand | 260 | 520 | 140 | 280 |
| Palm, non-dominant hand | 260 | 520 | 140 | 280 |
| Back of hand, dominant | 200 | 400 | 140 | 280 |
| Back of hand, non-dominant | 190 | 380 | 140 | 280 |
| Thigh muscle | 250 | 500 | 220 | 440 |
| Kneecap | 220 | 440 | 220 | 440 |
| Middle of shin | 220 | 440 | 130 | 260 |
| Calf muscle | 210 | 420 | 130 | 260 |

Head and face are handled differently: DGUV lists the forehead at
130 N/cm² and 130 N, the temple at 110 N/cm² and 130 N, and the
masticatory muscle at 110 N/cm² and 65 N, with no transient multiplier,
and states that **any contact with the head has to be excluded by the
system layout** — design the cell so the robot cannot reach head height
where people work [6]. The binding numbers for a body that touches
people are the small ones: **the face tolerates 65 N quasi-static, the
chest 140 N, the abdomen 110 N, the shin and calf 130 N** [6]. A hand
squeezing at 140 N quasi-static is at the limit for a palm; a forearm
pressing a chest at 140 N is at the limit for the sternum. These are
pain-onset thresholds, not injury thresholds — they are the floor of a
risk assessment, not a target to design up to.

### 4.3 From force limits to speed limits

TS 15066 links the transient force limit to robot speed through a simple
body model (Table A.3, reproduced in arXiv:2311.13814) [6]. Each body
region has an effective mass and a spring constant; the maximum relative
speed is v = F ÷ √(μ × k), where F is the transient force limit, k is
the spring constant, and μ is the reduced mass of the person and robot,
μ = 1 ÷ (1/m_H + 1/m_R); the effective robot mass is m_R = M/2 + m_L,
half the moving mass of the arm plus the payload; the energy at the
limit is E = F² ÷ (2k) [6]. For an example robot with 20 kg of moving
mass and a 2 kg payload (m_R = 12 kg), the model gives [6]:

| Body region | Transient force F (N) | k (N/mm) | Body mass m_H (kg) | Energy limit (J) | Max relative speed (m/s) |
|---|---|---|---|---|---|
| Hands and fingers | 280 | 75 | 0.6 | 0.52 | 1.35 |
| Lower arms and wrists | 320 | 40 | 2 | 1.28 | 1.22 |
| Upper arms and elbows | 300 | 30 | 3 | 1.50 | 1.12 |
| Back and shoulders | 420 | 35 | 40 | 2.52 | 0.74 |
| Chest | 280 | 25 | 40 | 1.57 | 0.58 |
| Abdomen | 220 | 10 | 40 | 2.42 | 0.72 |
| Pelvis | 360 | 25 | 40 | 2.59 | 0.75 |
| Thighs and knees | 440 | 50 | 75 | 1.94 | 0.61 |
| Lower legs | 260 | 60 | 75 | 0.56 | 0.33 |

Three patterns stand out [6]: hands tolerate the highest speed
(~1.35 m/s) because the hand is light and moves away on impact; the
chest, abdomen and back, with 40 kg of effective body mass, limit the
robot to roughly 0.6–0.75 m/s; the lower leg is tightest at ~0.33 m/s,
a stiff region with a low force limit. These are model values for
transient contact only. Clamping (quasi-static) contact cannot be
argued from the model at all — it needs force and pressure measurement
on the real robot with a calibrated device [6]. Note also what the model
implies for a heavy body: the example uses a 20 kg arm; a 100 kg body
with a whole-body moving mass has a much larger m_R, which drives the
allowable speed down further, and the model says nothing about a
100 kg body falling onto a person — that hazard has no table at all
(see §8).

### 4.4 Speed and separation monitoring

Where contact is to be prevented rather than limited, ISO 10218-2:2025
Annex L gives the speed-and-separation-monitoring distance — the
minimum protective separation distance as a function of human approach
speed, robot speed, system reaction time, robot stopping distance, and
an intrusion allowance [6, 9]. The structure follows the ISO 13855
approach (S = K × T + C), but **UNVERIFIED:** the exact formula and
constants in Annex L were not checked against the standard text in this
run — do not cite a formula from this note. In practice SSM is a
sensor-and-stopping problem: the separation distance is only as good as
the worst-case stopping distance of the actual body, measured, not
simulated.


## 5. Test methods and performance standards

### 5.1 ISO/TR 23482-1:2020 and -2:2019 — applying ISO 13482

Two Technical Reports support ISO 13482:2014. ISO/TR 23482-1:2020,
*Robotics — Application of ISO 13482 — Part 1: Safety-related test
methods*, "describes methods that can be used to test personal care
robots in terms of safety requirements defined in ISO 13482", with the
same target robots as ISO 13482 [11]. The manufacturer determines the
required tests and appropriate testing parameters based on a risk
assessment of the robot's design and usage, and that risk assessment can
determine that tests and parameters other than those in the document are
acceptable [11]. Not all test methods apply to all robot types: some are
labelled universal, others state the robot type in the heading (e.g. "for
wearable robot", "for mobile robot"), and some methods can be replaced by
other applicable standards [11]. The methods cover physical hazard
characteristics, endurance characteristics, static stability, and
reliability of autonomous decisions and actions, and the report gives
guidance on test conditions, selection of test samples, and test reports
[43]. The EU-Robotics newsletter describing the work in progress lists
stability tests for different travel patterns (ramps, accelerating,
stopping) and impact tests with crash test dummies among the methods
[3]. ISO lists the report at CHF 204 [11].

ISO/TR 23482-2:2019, *Part 2: Application guidelines*, "provides
guidance on the use of ISO 13482 and is intended to facilitate the
design of personal care robots in conformity with ISO 13482", including
guidance for users with limited experience of risk assessment and worked
risk-assessment examples for close human-robot interaction and contact
[11]. The two reports have different roles: part 1 describes test
methods, part 2 is an application guide.

### 5.2 ISO/PAS 5672:2023 — measuring the contact itself

ISO/PAS 5672:2023, *Robotics — Collaborative applications — Test methods
for measuring forces and pressures in human-robot contacts*, "specifies
methods of measuring forces and pressures in physical human-robot
contacts", methods for analysing the measured forces and pressures, and
the characteristics of pressure-force measurement devices (PFMD) [12].
It applies to collaborative applications in an industrial or service
environment for professional use; it does not apply to non-professional
(consumer) robots or medical robots, "although the measurement methods
presented can be applied in these areas, if deemed appropriate" [12].
It does not set requirements for a specific PFMD design, does not cover
friction/shearing assessment, falling, electrical or chemical hazards,
or organisational aspects of performing contact measurements [12]. As a
Publicly Available Specification it has a maximum life of six years,
after which it is transformed into or included in an International
Standard or withdrawn [35].

The document's structure is a practical recipe: measuring instrument
(design parameters, calibration, sensor characteristics for force and
pressure sensors), measurement methods (pinch and crush, impact — with
a moveable measuring unit or a fixed PFMD with conversion technique —
and PFMD position), measurement procedure (preparation, execution,
analysis, test report), with annexes on rigid support structures,
pressure-image resolution reduction, and two worked examples
(pick-and-place application; mobile picker) plus reporting templates
[36]. It was written to facilitate ISO 10218-2 Annex N and ISO/TS 15066
[36]. The underlying measurement idea, from the DGUV work that fed the
standard: replicate a body region's biomechanical properties with
springs and rubber (or a combination), so a collision with the device
produces the force and pressure a human body region would experience —
29 body locations were mapped to 12 body regions, each with a defined
damping material, thickness, and spring constant [7]. Later DGUV
research found that the spring-plus-rubber replication is "not optimal
for some body regions" and that tissue properties were not sufficiently
replicated, so the measurement concept itself is still being refined
[7] — a reason to treat any single PFMD reading as an estimate with an
error bar, and to calibrate.

A 2026 systematic review of biofidelic instrumentation adds that
conventional sensors induce nonlinear shock filtering and parasitic
oscillations, rigid test-stand fixation generates unrealistic pressure
spikes, and commercial flat films fail through saturation and added
stiffness — the field is moving to flexible/pendulum rigs, conformable
e-skins, and multimodal manikins [34]. A load cell bolted to a wall is
not a PFMD, and a pressure film taped to a hard surface is not a body
region.

### 5.3 ISO 18646 — performance, not safety

The ISO 18646 series, *Robotics — Performance criteria and related test
methods for service robots*, measures how well a service robot performs
its functions; it is explicitly not for verification or validation of
safety requirements (stated in part 3) [13]. The parts:

- **Part 1:2016** — locomotion for wheeled robots (rated speed, stopping
  characteristics, maximum slope angle, speed on slope, mobility over a
  sill, turning width) [13, 14].
- **Part 2:2019, revised 2024** — navigation: pose accuracy and
  repeatability, obstacle detection and avoidance, path deviation,
  narrow-passage traversal, mapping accuracy [14].
- **Part 3:2021** — manipulation: grasp size, grasp strength, grasp slip
  resistance, opening a hinged door, opening a sliding door; indoor
  environment only [13].
- **Part 4:2021** — lower-back (waist-support) robots [14].
- **Part 5:2026** — locomotion for legged robots, published July 2026,
  the first international performance-evaluation standard for legged
  robots; nine test items including rated speed, stopping distance,
  maximum climbing height, stair negotiation, maximum incline angle, and
  towing/dragging [14].

Parts 1 and 3 are under review (stage 90.60) [13]. For a body programme
the series is useful as a **performance test battery** — a legged body
can be scored against part 5's nine items, a hand against part 3's grasp
tests — but passing a performance test says nothing about safety, and
the series must never be cited as a safety argument.

### 5.4 ISO 22166 — modularity (not safety)

ISO 22166-1:2021, *Robotics — Modularity for service robots — Part 1:
General requirements*, presents requirements and guidelines on modular
frameworks, open modular design, and module integration for service
robots, and states plainly: "This document is not a safety standard"
[3]. It includes guidelines on how to apply existing safety and security
standards to service-robot modules [3]. Further parts cover information
models: part 201 (common information model for modules, 2024), part 202
(information model for software modules, 2025), with part 203 (hardware
information model), part 302 (mobility module), and part 303 (perception
modules) in development [3]. A second edition of part 1 is at committee
draft stage 30.60 [3]. For Xynthetix, whose architecture is modular by
design (replaceable muscle cartridges, swappable modules), 22166 is the
place to look for how module boundaries should be specified — but it
does not certify that a module is safe.

### 5.5 IEC 63327:2021 — a correction

IEC 63327:2021, *Automatic floor treatment machines for commercial use —
Particular requirements*, deals with the safety of powered automatic
floor treatment machines for commercial indoor use: sweeping, scrubbing,
wet or dry pick-up, polishing, wax and sealing application, powder-based
detergents, and shampooing [18]. It is sometimes listed alongside
personal-care robot standards, but its scope **explicitly excludes**
"robots and robotic devices: Safety requirements of personal care robots
(ISO 13482)" [18]. It builds on IEC 60335-2-72 (commercial floor
treatment machines). It is relevant only if Xynthetix ever builds a
floor-cleaning robot; for a synthetic body it is a neighbour to note and
set aside, not a requirement to meet. (The first commercial cleaning robot certified to it, the Nexaro
NR 1500, was tested by TÜV SÜD and awarded the GS mark [18].)

### 5.6 UL 3300 — the North American SCIEE route

UL 3300 is the Standard for Safety for Service, Communication,
Information, Education and Entertainment Robots — SCIEE robots [15].
These are robots for commercial applications where ongoing operation
does not require instructed or skilled human intervention, intended to
assist, inform, communicate, educate, or entertain users in public and
commercial spaces such as restaurants, grocery stores, and banks [15].
The standard requires a SCIEE robot to be constructed so that in normal
use and foreseeable misuse it causes no danger to persons or
surroundings, with safeguards across mobility, external manipulation,
user classes and use surroundings, and fire and shock hazards [15]:

- **Mobility** — robots are classified by height and mass, with speed
  limits and object-detection and avoidance requirements per class [15].
- **External manipulation** — jointed or sliding manipulators designed to
  grasp or slide objects must not entrap a person [15].
- **Vulnerable persons** — the standard requires design consideration
  for people at greater risk by age or physical or mental condition, and
  audible and visual indicators of the robot's presence and path [15].
- **Fire and shock** — no electric-shock or fire risk while mobile or
  stationary, including when charging batteries [15].

The requirements supplement the safety requirements for the intended
non-robotic product function under UL 62368-1 or UL 60335-1 (including
applicable Part 2 standards) [16, 17]. Exclusions include on-/off-road
transport of persons, industrial use, hazardous locations, agriculture,
food preparation, treating or moving individuals in hospitals, care
facilities or homes, medical devices, and robots whose safety is covered
by a relevant end-product standard [16, 17]. The first edition was
published 14 May 2024; the revision ANSI/CAN/UL 3300:2026, dated
14 August 2026, clarifies ambient-light test conditions, modifies the
stability test and obstacle test (aligning with the latest ISO 18646-2),
and adds manufacturer verification and validation test cases for varied
obstacle shapes and colours, travelling around humans, and robots
employing AI in safety functions [16]. **UNVERIFIED:** the numeric
speed limits per height/mass class and the UL 3300 price — neither was
confirmed from a citable source in this run; do not quote class limits
from this note.

### 5.7 ISO/CD 25785-1 — the humanoid-shaped hole

ISO/CD 25785-1, *Robotics — Safety requirements for dynamically stable
industrial mobile robots (legged, wheeled, or other forms of locomotion)
— Part 1: Robots*, is at committee draft stage 30.60 in the ISO/TC 299
catalogue [3]. It applies to robots with "actively controlled
stability" — a robot that "requires an active control in order to remain
balanced and could become unstable in the absence of power" [32].
Exclusions include ridden robots and worn robots such as exoskeletons
[32]. Part 2 (integration) is to be developed separately [32]. As of
15 September 2026, no published safety standard covers a legged
humanoid, and the one that would is still a committee draft [31]. A
committee draft is a document under negotiation inside a technical
committee, not a standard anyone can be certified against, and it
confers no presumption of conformity anywhere [31]. The draft's
existence is still the most useful signal in this note: the standards
community has identified the fall hazard — a machine that becomes
unstable and falls when power or control is lost — as the gap, and is
writing the standard for it now. Until it is published, a body programme
must document the fall hazard explicitly, because no standard will do it
for you [31].

---

## 6. How compliance is actually demonstrated

### 6.1 The evidence chain

A conformity claim is a chain, not a certificate: hazard identification
(ISO 12100 method, ISO 13482 Annex A as the minimum set) → risk
estimation and evaluation → risk reduction in the three-step order →
safety functions with assigned PL/SIL (ISO 13849-1 / IEC 62061) →
verification and validation by the methods in §2.6 and the test methods
in ISO/TR 23482-1 → a technical file holding the risk assessment, design
calculations, test reports, and information for use. For PFL
applications specifically, the chain adds: identify every contact point
and its body region, classify each contact as transient or quasi-static
(any spot where a hand can be trapped against a fixture is
quasi-static), set speed/payload/tool geometry from the model, round
edges and add padding to cut pressure, then **measure** force and
pressure at each contact point with a calibrated device and record the
results, and document the risk assessment against ISO 10218-2:2025 citing
Annex M for the limits [6].

### 6.2 Self-declaration vs third-party

Whether a product needs an outside body depends on the market and the
route. In the EU, machinery that is not in the Regulation's high-risk
Annex I categories can generally be self-declared by the manufacturer
with a technical file and an EU Declaration of Conformity; Annex I
Part A (six categories) always requires a notified body, and Part B
(19 categories) allows self-certification only if the harmonised
standards or common specifications for that category are applied in
full [20]. A personal-care robot is not in Annex I Part A as written —
**UNVERIFIED:** the classification of a human-scale body under Annex I
has not been checked against the Regulation text in this run, and the
Regulation's AI-related provisions (safety functions that learn or
evolve, protection against corruption of safety-related software and
data, Annex III section 1.1.9) may change the route for a learned
controller [20]. In the US there is no OSHA standard specific to robotics at all —
OSHA's robotics page states "there are currently no specific OSHA
standards for the robotics industry" and points to consensus standards
(ISO 10218, ISO/TS 15066, ISO/TR 20218-1, ISO 12100, ISO 13849-1/-2,
and the RIA technical reports) plus general-industry rules [24]. US
market access for a SCIEE robot in practice runs through NRTL listing
(UL/ETL/CSA) to UL 3300 and the applicable end-product standard.
Third-party certification (e.g. TÜV SÜD testing a cleaning robot to
IEC 63327 and awarding the GS mark) is a voluntary market signal, not a
legal requirement in itself [18].

### 6.3 The EU harmonised-standards gap — the live problem

Harmonised standards are voluntary; the essential health and safety
requirements (EHSRs) in Annex III of the Machinery Regulation are not
[20]. Applying a cited harmonised standard gives a presumption of
conformity with the EHSRs it covers; without one, the technical file
must show, requirement by requirement, how the design meets Annex III
[20]. As of late November / early December 2026, **no harmonised
standard has yet been cited in the Official Journal under Regulation
(EU) 2023/1230** [20, 22]. The Regulation applies from 20 January 2027
and Directive 2006/42/EC is repealed the same day; Implementing Decision
(EU) 2026/2015 (7 September 2026) repeals the Directive's citation list
with effect from that date [20, 22]. The Commission has said a first list
under the Regulation is expected before the end of 2026 and will carry
over the vast majority of the currently cited Directive standards [20].
Directive citations do not carry over [20].

Where does that leave ISO 13482? One secondary source, checking the
position on 8 September 2026, states that EN ISO 13482 is "the only
standard in this list that is genuinely harmonised" under Directive
2006/42/EC, but that the 2025 editions of ISO 10218-1 and -2 are cited
under neither text [21]. A second source confirms the 2025 editions were
cited under the Directive by Decision (EU) 2026/2015 [9] — so the
September position was already moving when stated; re-check the
Official Journal rather than trusting any secondary page, including this
one. Either way, **until a list under the Regulation appears, no robot
standard confers presumption of conformity in the EU, and the technical
file has to do the work.** The Regulation also adds requirements with no
old standard at all — protection against corruption of safety-related
software and data, and safety functions that learn or evolve [20] —
which is where a learned body controller will be judged.


## 7. What this means for a Xynthetix body

A Xynthetix body, as described in this repo's own research docs, is a
human-scale (~100 kg) soft body: DEA and tendon-driven muscles, braided
muscle sleeves, warm skin, batteries inside an insulated soft envelope,
and a learned or model-based controller. No standard covers it as a
system (§1). The hazards that apply most, mapped to ISO 13482's list
(§2.3) and the PFL numbers (§4):

- **Hazardous physical contact (17) and robot motion (15).** The binding
  numbers are the face (65 N quasi-static), chest (140 N), abdomen
  (110 N), shin/calf (130 N). A body that hugs presses a chest at the
  sternum limit with 140 N; a hand that grips presses a palm at the
  140 N limit. Any sustained contact must be designed under the
  quasi-static column, not the transient one — a hug is a clamping
  contact, not an impact. Whole-body moving mass drives allowable speed
  down (§4.3); a 100 kg body has no published speed model at all.
- **Hazardous contact with moving parts (20) and pinch points.** Braided
  sleeves sliding over joints, tendon routing through guides, and
  muscle-sleeve/joint interfaces create shear and pinch points that
  rigid robots do not have: the sleeve itself moves relative to the skin
  and to fingers caught in it. ISO 13482's shape hazard (4) and the
  TR 20218-1 end-effector lesson (§3.3) both point the same way —
  eliminate the gap or guard it; a soft body cannot rely on "it is soft,
  so it cannot pinch".
- **Falling (no standard yet).** A 100 kg body that loses power or
  balance control falls onto whoever is nearest, with an energy no
  PFL table addresses. ISO/CD 25785-1 is the draft that will cover
  this (§5.7); until it publishes, the fall hazard needs its own
  analysis: fall direction control, controlled collapse, and a
  power-loss posture.
- **High-voltage drive.** DEA drive runs at kilovolt levels with stored
  charge (see `docs/dea-deep-dive.md` in this repo). ISO 13482's energy
  storage and supply hazard (2) and the UL 3300 fire-and-shock rule
  (§5.6) require isolation, discharge on emergency stop, and a
  defined safe state — a DEA stack must not hold charge against a
  person after an e-stop.
- **Thermal.** A body heated to 35–37 °C (see `docs/power-thermal-budget.md`)
  sits near hot-surface territory: ISO 13482's extreme-temperatures
  hazard (10) covers both the skin temperature a person touches and
  actuator/electronics heat inside an insulated envelope. **UNVERIFIED:**
  the applicable hot-surface limits (ISO 13732-1) were not checked in
  this run.
- **Battery and charging (1, 2).** Lithium packs inside a soft, insulated,
  human-contact body combine the worst of both worlds: thermal runaway
  with nowhere to vent and no rigid case. Placement, segregation,
  charge control, and transport testing (UN 38.3) belong in the hazard
  log from the first pack, not at product stage.
- **EMC (13).** Kilovolt DEA switching next to capacitive tactile sensing
  and safety-rated electronics is an EMC hazard in both directions:
  drive noise into the safety chain, and external interference into
  force sensing. ISO 13482 lists it; the repo's own sensor work
  (`docs/sensor-readout-electronics.md`) already flags unmeasured
  DEA–CDC coupling.
- **Hazardous autonomous action (19).** A learned controller that can
  change its behaviour is exactly the case the Machinery Regulation's
  new provisions on learning safety functions and corruption protection
  target (§6.3). Version-lock the safety envelope separately from the
  learned policy: the policy proposes, a safety-rated layer disposes,
  and the safety layer's software is not updated by the learning loop.
- **Stress, posture, and usage (14).** A body that physically assists or
  carries a person inherits the physical-assistant robot's ergonomic
  hazards: wrong support forces injure the person being helped, not
  just bystanders.

### 7.1 Design in now — prioritised

1. **Start the hazard log.** One row per ISO 13482 Annex A hazard,
   plus fall, HV, and learned-controller rows. ISO 12100 method, three-
   step order, re-run after every design change. This log is the single
   most valuable safety artefact an open-source project can produce.
2. **Adopt the PFL table as hard design ceilings.** Face 65 N, abdomen
   110 N, chest 140 N quasi-static; no sustained contact above them,
   ever, in any mode. Derive speed caps from the §4.3 model with the
   body's real moving mass, and treat the result as a ceiling to verify
   by measurement, not a target.
3. **Separate the safety envelope from the learned controller.**
   E-stop, protective stop, workspace limits, safety-rated speed and
   force control, collision avoidance, stability control — the seven
   ISO 13482 functions (§2.5) — on a safety-rated path with a target
   of PL d, independent of the policy that generates motion.
4. **Design the power-loss state first.** What does the body do when
   power dies mid-step, mid-hug, mid-lift? Controlled collapse, tendon
   release or hold, DEA discharge. If there is no good answer yet, that
   is the top open safety question, not a detail.
5. **Kill the pinch points by geometry.** Minimum gaps or full guarding
   at every sleeve/joint/tendon interface; no gap a finger can enter
   and be trapped in. Test with a finger-sized probe, not by inspection.
6. **HV interlock and discharge.** E-stop discharges DEA stacks; no
   stored charge accessible to a person after a stop; isolation
   verified by measurement.
7. **Thermal budget with limits, not just averages.** Skin temperature
   ceiling, actuator hotspot ceiling, and a fault case (heater stuck
   on) with a hardware cut-out.
8. **Battery segregation and charge control.** Pack placement away from
   the torso contact zone, charge monitoring independent of the main
   controller, transport-tested cells.
9. **Write the four operational modes down.** Autonomous,
   semiautonomous, manual, maintenance — with a distinct maintenance
   envelope and a deliberate entry procedure. Never test in autonomous
   mode with a person in the loop.

---

## 8. What a small open-source project can realistically do

- **Keep a hazard log and a test plan in the repo.** Both are text,
  both are free, and both are the core of the conformity evidence chain
  (§6.1). A hazard log that names the hazard, the body region, the
  contact type, the limit, the design measure, and the test that would
  prove it is worth more than a claim of compliance.
- **Use the published numbers as ceilings, and say where they came
  from.** The §4 table is a secondary-source reproduction; cite it as
  such, and budget for the real standard text before any
  certification-relevant decision.
- **Build a cheap PFMD.** A calibrated load cell plus a spring-and-
  foam stack matched to a body region's published spring constant
  (§4.3: hands 75, lower arms 40, upper arms 30, back/shoulders 35,
  chest 25, abdomen 10, pelvis 25, thighs 50, lower legs 60 N/mm) is
  the DGUV method in miniature [6, 7]. Calibrate it, record the error,
  and do not mistake it for a certified device — DGUV's own research
  says the spring-plus-rubber replication is imperfect [7].
- **Test the things the standards test, at bench scale.** Stability on
  ramps and during acceleration/stopping, impact against a dummy or
  instrumented target, endurance cycling, and autonomous-decision
  reliability are all in ISO/TR 23482-1 [11, 43] and can be run on a
  single joint or a single limb long before a whole body exists.
- **Score performance against ISO 18646 part 5 (legged locomotion) and
  part 3 (manipulation)** where they apply, and never cite a performance
  score as a safety result (§5.3).
- **Do not claim compliance.** "Designed with reference to ISO 13482"
  is honest; "compliant with ISO 13482" is a claim that requires the
  full text, a complete risk assessment, a technical file, and testing
  against the standard's own verification methods. The same applies to
  CE marking, which is a legal declaration under the Machinery
  Regulation, not a sticker.
- **Track the moving pieces.** ISO 13482 edition 2 (stage 60.00),
  ISO/CD 25785-1 (stage 30.60), the first harmonised-standards list
  under Regulation (EU) 2023/1230, and ISO/AWI 15066-1. All four could
  change the rules a body is judged by within a year or two of this
  note.

---

## 9. Comparison table — the standards side by side

| Standard | Scope in one line | Robot types covered | Key numeric limits | Status / date | Cost & availability |
|---|---|---|---|---|---|
| ISO 13482:2014 | Safety requirements for personal care robots | Mobile servant, physical assistant, person carrier | None of its own for contact force (admits no exhaustive impact data); scope cap 20 km/h | Published Feb 2014; confirmed 2020; to be revised | Paywalled; ANSI PDF $335 / member $268 [28] |
| ISO 13482 ed. 2 | Safety requirements for service robots | Personal + professional/commercial service robots | Not yet published — limits unknown | Stage 60.00, under publication; FDIS vote closed 2026-11-11 | Not yet available [2] |
| ISO 10218-1:2025 | Safety requirements, industrial robots | Industrial robots; Class I (≤10 kg, ≤250 mm/s) vs Class II | Class thresholds; normative PL/SIL table per safety function | Published 5 Feb 2025 | Paywalled [9] |
| ISO 10218-2:2025 | Safety requirements, robot applications and cells | Industrial applications/cells; collaborative applications | Annex M body-region limits; Annex L SSM distance; Annex N PFL validation | Published 5 Feb 2025 | Paywalled [9] |
| ISO/TS 15066:2016 | Collaborative robots | Collaborative industrial applications | Annex A: 29 body locations; quasi-static 65–220 N force, 110–300 N/cm² pressure; transient = 2× (except head/face) | Published 2016; to be revised; content in 10218-2:2025 | Paywalled; limits reproduced in §4 [6, 7, 8] |
| ISO/TR 20218-1:2018 | Safety design for end-effectors | Industrial robot end-effectors | None (guidance only) | Published Aug 2018 | Paywalled [23] |
| ISO/TR 23482-1:2020 | Safety-related test methods for ISO 13482 | Personal care robots | None (methods, not limits) | Published Feb 2020 | Paywalled; ISO lists CHF 204 [11] |
| ISO/TR 23482-2:2019 | Application guidance for ISO 13482 | Personal care robots | None | Published 2019 | Paywalled |
| ISO/PAS 5672:2023 | Force/pressure measurement methods | Collaborative applications, professional use | None (measurement, not limits); PFMD characteristics | Published Nov 2023; PAS, ≤6-year life | Paywalled [12] |
| ISO 18646-1…5 | Performance criteria + test methods | Wheeled, navigation, manipulation, lower-back support, legged service robots | Performance criteria, not safety limits | 2016–2026 (part 5 Jul 2026) | Paywalled [13, 14] |
| ISO 22166-1:2021 | Modularity for service robots | Service-robot modules | None — explicitly not a safety standard | Published 2021; ed. 2 in committee draft | Paywalled [3] |
| IEC 63327:2021 | Automatic floor treatment machines, commercial indoor | Floor machines only; excludes ISO 13482 robots | Product-specific | Published 4 May 2021 | Paywalled [18] |
| UL 3300 | SCIEE robots | Commercial service/communication/information/education/entertainment robots | Speed limits per height/mass class — numeric values UNVERIFIED (§5.6) | 1st ed. 14 May 2024; rev. 14 Aug 2026 | Paywalled (UL/ANSI) [15, 16] |
| ISO/CD 25785-1 | Dynamically stable industrial mobile robots | Legged/wheeled/other actively stabilised robots | None published (draft) | Committee draft, stage 30.60 | Draft only [31, 32] |
| ISO 12100:2010 | Risk assessment and risk reduction, general principles | All machinery | None (method, not limits) | Published 2010; revision in draft | Paywalled [25] |
| ISO 13849-1:2023 | Safety-related parts of control systems | All machinery | PL a–e; PLr from S/F/P risk graph | Published 27 Apr 2023 | Paywalled [26, 27] |
| Regulation (EU) 2023/1230 | EU machinery law | All machinery on the EU market | Legal requirements, not numeric limits | Applies 20 Jan 2027 | Free (EUR-Lex) [19, 20] |

---

## 10. Sources

All sources accessed 2026-12-05. ISO/IEC/UL standards themselves are
paywalled; where the full text was not available, the source is the
standard's public catalogue page, a free preview, or a named secondary
reproduction.

1. ISO — ISO 13482:2014 catalogue page. https://www.iso.org/standard/53820.html
2. ISO — ISO 13482 (ed. 2) catalogue page, stage 60.00. https://www.iso.org/standard/83498.html
3. ISO — ISO/TC 299 Robotics catalogue (13482, 22166, 25785-1, 18646-5 status). https://www.iso.org/committee/5915511/x/catalogue/
4. ebrary — "Safety of Service Robots", from *Robotic Assistive Technologies: Principles and Practice* (ISO 13482 hazard list, PL/SIL functions, operational modes, V&V methods). https://ebrary.net/64436/computer_science/safety_service_robots
5. Robot Embodiment — "ISO 13482 Explained" (3 Dec 2026; ed. 2 status, scope). https://robotembodiment.com/articles/robot-iso-13482-service-robot-safety-explained.html
6. Physical AI Lab — "ISO/TS 15066 (2026): Force Limits by Body Region, ISO 10218-2" (Annex A table, speed model, Annex L/M/N mapping, DGUV + Fraunhofer cross-check). https://physicalailab.io/en/iso-ts-15066-force-pressure-limits-iso-10218-2-2025/
7. DGUV — FB HM-080, "Collaborative robot systems — Design of systems with 'Power and Force Limiting' function" (English, 08/2017), incl. Annex A biomechanical limit values and PFMD spring/damping method. https://www.dguv-vorsorge.de/medien/fb-holzundmetall/publikationen-dokumente/infoblaetter/infobl_englisch/080_collaborativerobotsystems.pdf
8. Pilz — HRC poster, "Methods of human-robot collaboration in accordance with EN ISO 10218-2 and ISO/TS 15066" (biomechanical limit values table, PLr d Cat. 3). https://pilz.com.cn/mam/pilz/content/uploads/poster_mrk_en_2017_11_low.pdf
9. Spilma — "ISO 10218:2025 robot safety and what absorbed ISO/TS 15066" (2025 editions, Class I/II, cybersecurity, EU citations, ISO/AWI 15066-1). https://www.spilma.com/en/guides/industrial-robotics-iso-10218-15066
10. Treehouse in the Forest — "Robot Safety and Standards" (10218-1/-2:2025, collaborative vocabulary change, ISO/DIS 12100.3). https://treehouseintheforest.nl/fundamentals/robotics/robot-safety-and-standards.html
11. ISO — ISO/TR 23482-1:2020 catalogue page (CHF 204, abstract). https://www.iso.org/standard/71564.html
12. ISO — ISO/PAS 5672:2023 catalogue page (abstract, scope exclusions). https://www.iso.org/standard/82488.html
13. ISO — ISO 18646-3:2021 catalogue page (abstract; "not applicable for the verification or validation of safety requirements"). http://iso.org/standard/73591.html
14. Embodied AI Frontier — "The First Global Benchmark for Legged Robots" (ISO 18646-5:2026, Jul 2026; parts 1–5 status table). https://embodiedaifrontier.com/articles/c5ra08.html
15. UL Standards & Engagement — "How Standards Are Making Robots Safe for Public and Commercial Spaces" (UL 3300 scope, mobility/manipulation/vulnerable-persons/fire-and-shock requirements). https://ulse.org/news/ul-standards-engagement-standards-matter-how-standards-are-making-robots-safe-public-and-commercial/
16. ANSI Webstore — ANSI/CAN/UL 3300:2026 (14 Aug 2026 revision summary; scope and exclusions). https://webstore.ansi.org/standards/ul/ansiul33002026
17. GlobalSpec — UL 3300 listing (14 May 2024, active; scope). https://standards.globalspec.com/std/14808994/ul-3300
18. IEC Webstore — IEC 63327:2021 (scope; explicit exclusion of ISO 13482 robots; 4 May 2021). https://webstore.iec.ch/en/publication/62787
19. European Commission — Machinery page (Regulation (EU) 2023/1230 applies 20 Jan 2027; guide under development). https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en
20. Regulatory Decoded — "Machinery Regulation 2027: Standards, Notified Bodies and Your Route" (no harmonised standards cited under the Regulation as of Oct 2026; Annex I categories; Art. 20 presumption). https://regulatorydecoded.com/machinery-regulation-2027-harmonised-standards/
21. RoboSelect360 — "Humanoid Robot EU Regulation 2026" (EN ISO 13482 harmonised under the Directive; no standard cited under the Regulation as of 8 Sep 2026). https://roboselect360.com/en/ressources/humanoid-robot-regulation-eu.html
22. StandardsDrift — "EU harmonised standards December 2026" (Decision (EU) 2026/2015; no Regulation list as of 2 Dec 2026). https://standardsdrift.com/record/2026-12/
23. ISO — ISO/TR 20218-1:2018 catalogue page (abstract). https://www.iso.org/standard/69488.html
24. OSHA — Robotics standards page ("no specific OSHA standards for the robotics industry"; consensus standards listed). https://www.osha.gov/robotics/standards
25. PLC Code — "Risk assessment for machinery" (ISO 12100 loop, three-step method, ISO 13849-1 risk graph S/F/P). https://plccode.ai/risk-assessment-for-machinery
26. Neertex — "Calculate Performance Level: EN ISO 13849-1 & SISTEMA" (2023 edition changes; OJ citation 15 May 2024; no Regulation list as of 25 Nov 2026). https://neertex.com/en/performance-level-berechnung/
27. NewTec — "ISO 13849: Functional Safety of Machinery" (13849-1:2023 published 27 Apr 2023; validation folded into part 1). https://www.newtec.de/en/news/iso-13849-funktionale-sicherheit-von-maschinen
28. ANSI Webstore — ISO 13482:2014 product page (PDF price $335.00, member $268.00). https://webstore.ansi.org/standards/iso/iso134822014
29. ANSI Webstore — ISO 13482:2014 free preview (front matter and contents: clause 4 risk assessment; clause 5 safety requirements). https://webstore.ansi.org/preview-pages/ISO/preview_ISO+13482-2014.pdf
30. Narrative Goldmine — "Robot Standard" (13482 revision history, person-carrier scope question, ISO 25785-1, ISO 22166). https://narrativegoldmine.com/notes/pages/Robot-Standard
31. GAGE Physical AI Governance Atlas — Record PAG-2026-0028 (ISO/CD 25785-1 stage 30.60; "no published safety standard covers a legged humanoid"). https://www.gage.academy/tools/physical-ai-governance-atlas/records/PAG-2026-0028-global-iso-cd-25785-dynamically-stable
32. Pheonix Research — "The Safety File Is the Product: ISO 25785-1 Is Still a Draft" (CD status, "actively controlled stability" definition, exclusions). https://www.pheonixresearch.com/semiconductor-electronics/robotics-intelligent-automation/article/the-safety-file-is-the-product-iso-25785-1-is-still-a-draft-and-that-is-the-humanoid-markets-real-gate/
33. CEN/CENELEC — CEN/TC 310 work programme (FprEN ISO 13482 under approval; European vote from 17 Sep 2026). https://standards.cencenelec.eu/ords/f?p=205:22:::::FSP_ORG_ID:6291&cs=1CEA03F5841F13E3A50DAA06A7FEFF0CE
34. MDPI Sensors — "Design, Validation, and Metrological Limits of Biofidelic Instrumentation in PFL Collaborative Robotics" (23 Jun 2026; PFMD limitations, flexible/pendulum rigs, e-skins). https://www.mdpi.com/1424-8220/26/13/3984
35. Sirris — "Testing pressure and force in collaborative robot applications" (ISO/PAS 5672 background; 6-year PAS life; DGUV measurement concept). https://www.sirris.be/en/print/pdf/node/12682
36. iTeh — ISO/PAS 5672:2023 preview (contents: instrument, methods, procedure, annexes A–E; purpose re ISO 10218-2 Annex N). https://standards.iteh.ai/catalog/standards/iso/e4b174bb-e4e5-4e4d-8783-93774022df02/iso-pas-5672-2023
37. MM Science Journal — "Power and Force Limiting Technique at Collaborative Workplace" (Jun 2021; ISO/TS 15066 Table 1 reproduction). https://www.mmscience.eu/journal/issues/june-2021/articles/power-and-force-limiting-technique-at-collaborative-workplace/download
38. Robolist — "ISO/TS 15066 in Practice" (Annex A table as printed there — values roughly half of the DGUV/Pilz reproduction for several regions; cited here only to document the discrepancy). https://www.robolist.ai/industry-knowledge/cobot/force-limited-safety-iso-ts-15066
39. AOMAN Future — "Service Robot Safety Standards" (ISO 13482 / Machinery Regulation / UL 3300 checklist; Regulation mandatory 20 Jan 2027). https://aomanbot.com/blog/service-robot-safety-standards-compliance-guide-2026/
40. Physical AI Guide — "Robot Safety Standards for Working Near People" (ISO 13482 transition, ISO/TR 23482-2 role). https://physicalaiguide.com/guides/robot-safety-standards-working-near-people/
41. UMA Technology — "Humanoid Robot Safety: A Practical Evaluation Checklist" (Nov 2026; "no single published product standard covers a walking, AI-enabled humanoid"). http://umatechnology.org/how-to-check-a-humanoid-robots-safety-before-people-work-nearby/
42. NIST — Standards related to exoskeletons (ISO/TC 299 WG2: ISO 13482, ISO/TR 23482-1/-2). https://www.nist.gov/el/intelligent-systems-division-73500/exoskeletons-and-exosuits-research-and-standard-test-10
43. BSI Knowledge — PD ISO/TR 23482-1:2020 (test-method coverage: physical hazard, endurance, static stability, autonomous-decision reliability; test conditions/samples/reports). https://knowledge.bsigroup.com/products/robotics-application-of-iso-13482-safety-related-test-methods
44. Daptic — "EU Machinery Regulation: what changes in January 2027" (corrigendum date shift; Annex I Part A/B; no standards list yet). https://www.daptic.com/resource/eu-machinery-regulation/
45. Ghanbarzadeh & Najafi — arXiv:2311.13814 (TS 15066 Table A.3 body-model reproduction, via [6]) — cited as the source of the speed-model table in §4.3. https://arxiv.org/abs/2311.13814

Internal cross-references in this repo (not external sources):
`docs/dea-deep-dive.md` (DEA drive voltages, failure modes),
`docs/power-thermal-budget.md` (warm-body power, battery, cooling),
`docs/sensor-readout-electronics.md` (DEA–CDC coupling gap),
`docs/knee-extensor-problem.md` (100 kg joint loads),
`docs/joint-design-survey.md` (bearing vs ligament joints).

---

## 11. Gaps / unverified

- **G1 — Annex A values.** The §4 table is a secondary-source reproduction (DGUV FB HM-080 + Fraunhofer IGCV, cross-checked against Pilz). The paid text of ISO/TS 15066:2016 Annex A / ISO 10218-2:2025 Annex M was not read. Secondary sources disagree on some rows (see [38]). Verify before any certification-relevant use.
- **G2 — ISO 13482 edition 2 contents.** Only the catalogue abstract and secondary reporting were available. Whether person carrier robots survive in the final scope, what functional-safety additions it makes, and its publication date are all UNVERIFIED. Check https://www.iso.org/standard/83498.html.
- **G3 — EN ISO 13482 harmonised status.** One secondary source says EN ISO 13482:2014 is harmonised under Directive 2006/42/EC [21]; the claim was not verified against the Official Journal citation list, and a second source's account of the 2025 ISO 10218 citations already conflicts with the first source's September position [9, 21]. Re-check in the Official Journal.
- **G4 — ISO 10218-2:2025 Annex L formula.** The SSM distance formula and constants were not checked against the standard text. Do not cite a formula from this note.
- **G5 — UL 3300 numeric class limits.** The height/mass classes and their speed limits are described qualitatively in UL's own article [15] but no numeric limits were confirmed from a citable source. UL 3300 price also UNVERIFIED.
- **G6 — ISO 13482 PL/SIL values per function.** The standard requires PL/SIL to be defined per function and per robot type [4], but the actual required levels per function were not verified from the standard text. The PL d / Category 3 target cited for PFL comes from Pilz guidance [8], not from ISO 13482 itself.
- **G7 — Hot-surface limits.** The applicable limits for a 35–37 °C skin and for actuator hotspots (presumably ISO 13732-1) were not checked. The thermal hazard is named in §7; its numeric ceiling is open.
- **G8 — Annex I classification of a human-scale body.** Whether a body falls in any Machinery Regulation Annex I category, and how the Regulation's learning-safety-function provisions apply to a learned controller, were not checked against the Regulation text.
- **G9 — Prices.** ISO 13482:2014 ($335 ANSI) and ISO/TR 23482-1 (CHF 204) are list prices from the sellers' pages on the access date; prices change. Other standards' prices were not collected.
- **G10 — ISO 18646-2:2024 and -5:2026 details.** Part 2's 2024 revision and part 5's nine test items are reported from secondary sources [14]; the standards' own texts were not read.
- **G11 — ISO 12100 revision.** ISO/DIS 12100.3 was reported as in progress in October 2026 [10]; its stage and content were not verified.
- **G12 — Source PDFs.** Direct PDF downloads of the DGUV sheet and the ISO 13482 preview were attempted from this VM and returned HTML error pages, not the documents; the research rests on the browser-read pages cited above. The DGUV PDF and the ANSI preview remain worth fetching from a machine with direct web access and filing with this note's research material.
