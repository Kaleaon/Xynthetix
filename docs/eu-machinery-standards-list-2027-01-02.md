# EU Machinery Regulation standards list — OJ verification, 2027-01-02

**Date:** 2027-01-02 (Saturday, landscape & safety rotation)
**Status:** dated verification note, not legal advice and not a
compliance claim. It closes the open item left by
[`safety-standards-status-2026-12-19.md`](safety-standards-status-2026-12-19.md):
"final OJ text … unverified." The paywalled standards themselves were
not read; what was checked is the published list, its restrictions,
and the catalogue status of ISO 13482 edition 2.

## 1. What changed since 19 December

On 19 December the position was: a harmonised-standards list under
Regulation (EU) 2023/1230 had been adopted on 16 December, with
Official Journal publication expected 31 December, and only a
preliminary list to read. That publication has now happened:

- **Commission Implementing Decision (EU) 2026/2813**, adopted
  16 December 2026, was published in the Official Journal on
  **31 December 2026**. It entered into force on publication and
  **applies from 20 January 2027**, the day Regulation (EU) 2023/1230
  replaces Directive 2006/42/EC [1][2].
- The European Commission's own announcement said the list would
  appear in the OJ on 31 December 2026, before the Regulation
  replaces the Directive on 20 January 2027, and that machinery
  meeting a listed standard "will be presumed to comply with the
  health and safety requirements it covers" [3]. Article 20(1) is the
  mechanism: presumption attaches only to requirements the cited
  standard actually covers [2].
- A citation under the Directive-era list (Implementing Decision
  (EU) 2023/1586) does **not** carry over; that list is repealed on
  20 January 2027, and every reference must be re-checked in the new
  annex — edition, amendments, restrictions, withdrawal date [2].
  Until 19 January 2027 the Directive list still governs machinery
  placed on the market under the Directive [2].

**Verification limit, stated plainly:** a direct fetch of the EUR-Lex
OJ text failed in this session (empty response body), so the annex
counts and row details below come from two independent secondary
readings of the published annex [1][2], cross-checked against the
Commission announcement [3] — not from a primary read of the OJ PDF.
Re-verify against EUR-Lex before relying on any single row.

## 2. Shape of the published list

Counts are the secondary readers' counts of the annex; the Decision
itself states none [2]:

| Part | Content | References |
|---|---|---:|
| Type A | General principles: EN ISO 12100:2010 alone | 1 |
| Type B | One safety aspect/device (controls, guards, distances…) | 93 |
| Type C | One machinery family | 699 |
| **Total** | | **793** |

The Commission speaks of "around 800" [3], consistent with 793.

The restrictions are the operative fact:

- **553 of 793 references carry a restriction** — a statement that
  the standard gives no presumption for named Annex III points [2].
  A restriction does not remove or ban the standard; it means the
  technical file must show conformity with the excluded points by
  other means [2].
- **388 references exclude Annex III 1.1.9** (protection against
  corruption: connecting another device must not create a hazard;
  safety-critical software/data identified and protected; evidence of
  interventions collected) [2].
- **354 references exclude parts of 1.2.1** (safety/reliability of
  control systems), specifically the tracing-log requirement and the
  rules for self-evolving control systems [2].
- **236 references exclude 1.2.6** (failure of power supply or
  communication network) [2].
- **59 references already carry a withdrawal date**, between
  13 September 2027 and 7 September 2028 [2].

## 3. The rows that matter for a synthetic body

| Reference | Restriction (no presumption for) | Note |
|---|---|---|
| EN ISO 12100:2010 (type A) | none | But applied alone it "does not give a full presumption of conformity" [2] |
| EN 50742:2026, protection against corruption (type B, row 83) | none | New CENELEC standard, published November 2026 [3]; type-B presumption still needs a type-C standard or the risk assessment to show the solution is adequate for the machine [2] |
| EN ISO 13482:2014, personal care robots (type C, row 386) | 1.1.9; parts of 1.2.1 (tracing log, self-evolving control) | The **2014** edition is what is cited — see §4 [1][4] |
| EN ISO 10218-1:2025, industrial robots | 1.1.6; 1.1.9; parts of 1.2.1; 2.1.1 | Industrial scope; useful by analogy, not a personal-robot route [2] |
| EN ISO 10218-2:2025, robot applications/cells | 1.1.9; parts of 1.2.1; 2.1.1; 2.2.1 | As above [2] |
| EN ISO 10218-1/-2:2011 | (longer restriction lists) | Withdrawn from the Regulation list **7 September 2028** [2] |
| EN ISO 13849-1:2023, safety-related control parts | two general principles (self-evolving behaviour; assemblies); 1.1.2; parts of 1.2.1; 1.2.6; 3.3; 3.3.5 | Only the 2023 edition is listed; the 2015 edition gives no presumption under the Regulation [2] |
| EN IEC 62061:2021 + A1:2024, functional safety | 1.1.2; 1.1.9; parts of 1.2.1; 1.2.6 | Unamended 2021 edition withdrawn 7 March 2028 [2] |
| EN 60204-1:2018, electrical equipment | 1.1.9; parts of 1.2.1; 1.2.6 | [2] |
| EN ISO 13850:2015, emergency stop | 1.1.2 | [2] |

Two absences, confirmed in the published list rather than the
preliminary one:

- **No humanoid entry.** The word "humanoid" (and "legged") does not
  appear in the list; the closest entry for a home humanoid remains
  EN ISO 13482:2014 [1]. A missing entry is neither a ban nor a free
  pass: a humanoid that counts as machinery must meet the Regulation,
  with the technical file showing how each applicable requirement is
  met [1].
- **ISO/TS 15066 is not listed**, so it gives no presumption under
  the Regulation (its collaborative-operation content was absorbed
  into ISO 10218:2025 — see the safety landscape note).

One classification question stays open and is prior to all of the
above: whether a home humanoid counts as machinery or as a household
appliance under EU law. The Regulation excludes most domestic
appliances covered by low-voltage/radio-equipment law and does not
mention humanoids; no official ruling was found [1]. Do not assume
either answer in design documents.

## 4. ISO 13482 edition 2: still not published, still not cited

Checked live on 2027-01-02: the ISO catalogue page for edition 2
("Robotics — Safety requirements for service robots", © ISO 2027)
still shows stage **60.00, under publication**, "final production
steps (up to seven weeks)", "will replace ISO 13482:2014" [5]. Its
abstract covers service robots in personal and
professional/commercial applications, considers physical human-robot
contact, adds functional-safety information, and excludes industrial
and medical applications [5].

Consequences, unchanged from 19 December but now against a published
list instead of a preliminary one:

1. The EU presumption route for a personal/service robot on
   20 January 2027 runs through **EN ISO 13482:2014 with its
   1.1.9 / 1.2.1 restrictions**, not through edition 2 [1][4].
2. When edition 2 publishes, it will need its own EN adoption and a
   new OJ citation before following it confers presumption in the EU
   [1]. Publication alone changes nothing legally in the EU.
3. The restriction pattern means the corruption/self-evolving gap
   must be closed by other means regardless of which 13482 edition
   is eventually cited — EN 50742:2026 (unrestricted, type B) is the
   cited route for 1.1.9, paired with the risk assessment [2][3].
   See [`cybersecurity-protection-against-corruption.md`](cybersecurity-protection-against-corruption.md).

## 5. What this means for the programme (design-in-now)

1. **Technical-file structure:** organise the safety case by Annex III
   point, not by standard. For each point, record which cited
   standard gives presumption and which points (predictably 1.1.9,
   the 1.2.1 tracing-log/self-evolving parts, 1.2.6) are evidenced
   directly. That is the shape the published list forces [2].
2. **Tracing log is now a dated legal requirement, not good
   practice:** interventions and safety-software versions logged,
   enabled for five years after each upload — and no robot standard
   on the list gives presumption for it [2]. Build the log before
   the first EU-facing unit, not after.
3. **Self-evolving control is excluded everywhere it matters:**
   13482:2014, both 10218:2025 parts, and 13849-1:2023 all withhold
   presumption for self-evolving behaviour [2]. A learned controller
   that changes safety-relevant behaviour after deployment has no
   harmonised route; the safety envelope must stay outside the
   learned part, as the safety landscape note already recommends.
4. **Power/communication failure (1.2.6)** is excluded from the
   control standards a body would naturally cite (13849-1, 62061,
   60204-1) [2] — for a dynamically stable body, loss-of-power
   behaviour needs its own evidenced argument.
5. **Edition discipline:** cite editions exactly as listed
   (13849-1:2023 not :2015; 62061 with A1:2024; 10218:2025 over
   :2011) and diary the withdrawal dates [2].
6. **Watch items:** ISO 13482 edition 2 publication + EN adoption +
   OJ citation; any official position on home-humanoid
   classification; the first amendment to Decision (EU) 2026/2813.

## 6. Gaps

- **G-A:** OJ annex not primary-read this session (EUR-Lex fetch
  failed); counts/rows are two agreeing secondary readings [1][2].
  Close by reading the EUR-Lex text directly.
- **G-B:** EN 50742:2026 Annex ZZ coverage (which sub-points of 1.1.9
  and 1.2.1 it claims) still unverified against the standard itself.
- **G-C:** Home-humanoid machinery-vs-appliance classification
  unresolved; no official ruling found [1].
- **G-D:** ISO 13482 edition 2 contents (person-carrier scope,
  contact-force values) remain unverified until publication [5].

## Sources

1. Robots for Real, "The EU's new machine safety list covers
   tortellini makers and never mentions humanoids", 31 Dec 2026 —
   https://www.robotsforreal.com/stories/2026-12-31-eu-machinery-standards-list-published-no-humanoid/
2. Spilma, "Machinery Regulation: first standards list, with
   limits", updated 31 Dec 2026 (counts/rows checked against the
   published OJ annex; counts are the author's) —
   https://www.spilma.com/en/actualites/machinery-regulation-first-standards-list
3. European Commission, "Commission adopts list of harmonised
   standards to simplify compliance and reduce costs for machinery
   manufacturers", 17 Dec 2026 —
   https://single-market-economy.ec.europa.eu/news/commission-adopts-list-harmonised-standards-simplify-compliance-and-reduce-costs-machinery-2026-12-17_en
4. Robotics News Global, "EU announces Machinery Regulation
   standards" (preliminary-list row numbers/restrictions, incl.
   EN ISO 13482:2014 row 386) —
   https://roboticsnewsglobal.com/news/2026/12/eu-announces-machinery-regulation-standards-list/
5. ISO catalogue, ISO 13482 edition 2 (stage 60.00, abstract),
   read 2027-01-02 — https://www.iso.org/standard/83498.html
