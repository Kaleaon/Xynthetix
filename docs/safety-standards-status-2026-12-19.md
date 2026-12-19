# Safety standards status check — 2026-12-19

**Date:** 2026-12-19 (Sat, landscape & safety rotation)
**Purpose:** a dated status check against
`docs/safety-standards-personal-robots.md` (2026-12-05), closing or
narrowing its gaps G2 (ISO 13482 edition 2), G3 (EN ISO 13482
harmonised status), G5 (UL 3300 price/limits), and G11 (ISO 12100
revision), and recording what changed in the two weeks since.
**Method:** primary sources only — ISO catalogue pages, EUR-Lex,
European Commission pages, ANSI webstore — all accessed 2026-12-19.
ISO claims rest on catalogue metadata and abstracts; no paywalled
full text was read, and nothing here is a compliance claim.

## 1. What changed in two weeks

One material change, and it is European: the harmonised-standards
list under the Machinery Regulation (EU) 2023/1230 now exists. The
Commission adopted it on 16 December 2026 and announced it on
17 December; the references are scheduled to appear in the Official
Journal on **31 December 2026**, before the Regulation replaces
Directive 2006/42/EC on **20 January 2027** [1][2]. The Dec 5 note's
§6.3 ("no harmonised standard has yet been cited under the
Regulation") is therefore superseded in substance but, as of today,
not yet in law: presumption of conformity starts at Official
Journal publication, not at adoption, so on 2026-12-19 the count of
published citations under the Regulation is still zero — with the
preliminary full list public, showing exactly what will be cited
[3].

Everything else on the map is static: ISO 13482 edition 2 is still
under publication, the humanoid draft ISO/CD 25785-1 is still a
committee draft (and, read closely, explicitly not for personal
robots), the ISO 12100 revision is at close of voting, and
UL 3300:2026 is unchanged. Details below.

## 2. EU harmonised standards: adopted, OJ pending

The Commission's announcement describes "around 800 harmonised
standards" for the Machinery Regulation, including "a new machinery
cybersecurity standard, published in November by CENELEC" that "sets
out how to protect software and data against accidental changes or
deliberate tampering that could compromise safety functions" [1].
The preliminary full list linked from the Commission's machinery
page carries the citation reference **OJ L, 2026/2813, 31.12.2026**
on every entry checked [3]. The entries that matter for this
programme:

| Entry | Standard | Notes |
|---|---|---|
| — | EN ISO 12100:2010 | A-type risk-assessment entry; the 2010 edition, not the revision in §5 below |
| 213 | EN ISO 10218-1:2011 | Withdrawal date **7 September 2028** |
| 214 | EN ISO 10218-1:2025 | With restrictions (below) |
| 215 | EN ISO 10218-2:2011 | Withdrawal date **7 September 2028** |
| 216 | EN ISO 10218-2:2025 | With restrictions (below) |
| 386 | EN ISO 13482:2014 | The **2014** edition, not edition 2 |
| 83 | EN 50742:2026 | The new CENELEC machinery-cybersecurity standard |

Two consequences deserve emphasis.

**Correction to the Dec 5 note.** Its §3.1 implied the 2011 editions
of ISO 10218 end when the Regulation starts applying. Under the
Regulation list they run to 7 September 2028 alongside the 2025
editions [3]. Anyone planning a technical file against the 2011
text has a longer runway than the Dec 5 note suggested — and a
harder deadline than "someday".

**The restrictions are the story.** EN ISO 13482:2014,
EN ISO 10218-1:2025, and EN ISO 10218-2:2025 each carry restrictions
in the preliminary list: no presumption of conformity for Annex III
**1.1.9 (protection against corruption)** and **1.2.1 second
paragraph point (f) and the self-evolving control systems third
paragraph points (a), (b) and (c)**; EN ISO 10218-1:2025 additionally
excludes 1.1.6 (ergonomics) and 2.1.1, and -2:2025 additionally
2.1.1 and 2.2.1 [3]. In plain terms: even after 31 December, citing
the robot standards does not cover the Regulation's corruption /
self-evolving-control requirements — precisely the learned-controller
territory the Dec 5 note flagged as uncovered. That warning
survives, now with clause-level precision. EN 50742:2026 is
presumably aimed at part of this hole, but only the Commission's
one-sentence description and its list entry are verified here; its
title, scope, and clauses are **unverified**.

Caveat: the preliminary list could differ from the final Official
Journal text. The decision number appears to be 2026/2813 from the
citation references, but the decision itself was not yet in EUR-Lex
on the access date. Re-check after 31 December before claiming any
presumption.

### 2.1 Gap G3 closed (Directive side)

EN ISO 13482:2014 **is** cited under Directive 2006/42/EC: entry 419
in Annex I to Commission Implementing Decision (EU) 2023/1586
(OJ L 194, 2.8.2023) [4]. EN ISO 10218-1:2025 and -2:2025 were added
under the Directive by Implementing Decision (EU) 2026/2015 of
4 September 2026 (OJ 7.9.2026), rows 223a/224a; that decision also
repeals Decision (EU) 2023/1586 with effect from 20 January 2027
(Article 2) [5]. ISO 13482 does not appear in the 2026 decision —
unchanged by it. So the Dec 5 note's unverified secondary claim was
right, and the Directive-to-Regulation handover for these standards
is now fully traceable in primary sources.

## 3. ISO 13482 edition 2: still under publication (G2 narrowed, not closed)

The ISO catalogue page today shows: *Robotics — Safety requirements
for service robots*, Edition 2, © ISO 2026, stage **60.00**
("International Standard under publication"), "Final production
steps (up to seven weeks)", "Will replace ISO 13482:2014" [6]. No
publication date is shown, and seven weeks from an unknown start
date does not yield one — do not compute it. (The FDIS voting-close
date of 2026-11-11 in the Dec 5 note comes from secondary reporting
and was not re-verified on the ISO page today.)

The abstract is the only scope evidence available, and it does say
something real. Verbatim in substance: the standard "specifies the
safety requirements for service robots used in personal and
professional/commercial applications", "considers the conditions
for physical human-robot contact", "includes additional information
on the functional safety for service robots", and "is not intended
to cover robots used in industrial applications and medical
applications" [6]. Against the 2014 edition — *Safety requirements
for personal care robots*, naming mobile servant, physical
assistant, and person carrier robots [7] — the deltas visible from
metadata are: title change (personal care → service robots), scope
widened from personal to personal plus professional/commercial, and
functional-safety information added; industrial and medical remain
out.

What the abstract does **not** settle: it names no robot types at
all, so whether **person-carrier robots survive in edition 2 is
unverified** — the single most programme-relevant question in G2
stays open until the text publishes. The content of the new
functional-safety information is likewise unverified. Note also the
interaction with §2: the Regulation list cites EN ISO 13482:**2014**.
Edition 2 publishing does not by itself create presumption of
conformity in the EU; a harmonised EN edition and a new citation
would have to follow, on a timetable no source here states. A CEN
record noting the 2014 EN as "Superseded by FprEN ISO 13482" was
found in search, but no vote dates were verified.

## 4. ISO/CD 25785-1: unchanged — and not for personal robots

Still a Committee Draft, Edition 1, stage **30.60** ("Close of
comment period") [8]. The Dec 5 note called this "the
humanoid-shaped hole"; reading the catalogue abstract closely
narrows that hope. The draft covers industrial mobile robots with
"actively controlled stability" (including bipedal, quadrupedal,
and wheeled balancing forms) in an industrial environment — a
"workplace where the public is excluded or restricted from access".
Its exclusions include ridden robots, worn robots (exoskeletons),
and **"robots when used in non-industrial environments"**, with a
note pointing non-industrial cases to other standards "(e.g.,
ISO 13482)". Part 2 (integration) is "to be developed separately"
[8].

Plainly: even when published, ISO 25785-1 will cover the industrial
humanoid, not a personal/domestic body. For this programme it is
prior art to read for stability-test thinking, not a future
compliance route. The hole the Dec 5 note identified — no published
standard covers a walking humanoid in the home — remains exactly as
shaped as it was.

## 5. ISO 12100 revision: stage verified (G11 half-closed)

**ISO/DIS 12100.3**, Edition 2, Draft International Standard, stage
**40.60** ("Close of voting"), 94 pages, CHF 67 [9]. The catalogue
abstract still describes the 2010 edition's content, so what
edition 2 changes is **unverified**. Meanwhile the version entering
the Regulation list is EN ISO 12100:2010 (§2) — the risk-assessment
method this programme should write its hazard log against remains
the 2010 text for the foreseeable future, whatever the DIS does.

## 6. UL 3300 and ISO 10218: no movement

**UL 3300 (G5 price verified, limits still open).** The ANSI
webstore lists **ANSI/CAN/UL 3300:2026**, published 14 August 2026,
"Most recent", priced at **462.00 USD**, in stock; its revision
summary matches the Dec 5 note's account (ambient-light, stability,
and obstacle-test clauses, AI-in-safety-functions V&V cases) [10].
No change since Dec 5. The numeric height/mass class speed limits
remain **unverified** — they live in the paid text.

**ISO 10218 amendments: none found.** ISO 10218-1:2025 and -2:2025
both sit at stage 60.60 (published) in the ISO/TC 299 catalogue,
and no amendment or corrigendum to the 2025 editions surfaced in
catalogue search [11][12][13]. Phrased deliberately as "none found
as of 2026-12-19", not "none exist".

## 7. EU AI Act dates (new content, not a change)

The Dec 5 note did not carry AI Act dates; for completeness, from
primary sources: Regulation (EU) 2026/1744 of 8 July 2026 (the
Digital Omnibus on AI, OJ 24.7.2026) amended the AI Act
(Regulation (EU) 2024/1689) and the Machinery Regulation [14]. The
operative high-risk dates are now **2 December 2027** for
Article 6(2)/Annex III systems and **2 August 2028** for
Article 6(1)/Annex I regulated products (machinery included), with
the Commission's machinery-related delegated acts to apply by
2 August 2028; the Commission's summary agrees and dates the
Omnibus in force from 27 July 2026 [14][15]. All of this predates
the Dec 5 note — it is added here because a learned controller in a
personal robot will eventually have to answer the classification
question, which this note does **not** assess: whether such a robot
is high-risk under Article 6(1)/Annex I or 6(2)/Annex III is
unverified and out of scope for a status check.

## 8. Corrections and updated gaps

Corrections to `docs/safety-standards-personal-robots.md`:

1. **§6.3 superseded:** the Regulation harmonised list was adopted
   16 December 2026; OJ publication scheduled 31 December 2026
   (OJ L, 2026/2813 per the preliminary list) [1][2][3].
2. **§3.1 corrected:** EN ISO 10218-1/-2:2011 run to 7 September
   2028 under the Regulation list, not to 20 January 2027 [3].
3. **§5.7 narrowed:** ISO/CD 25785-1 explicitly excludes
   non-industrial use; it will not cover a personal body [8].

Gap status after this check:

- **G2** (13482 ed.2 contents): narrowed — scope delta verified
  from the abstract; person-carrier inclusion, functional-safety
  content, and publication date still unverified.
- **G3** (EN ISO 13482 harmonised status): **closed** — cited under
  the Directive (2023/1586 entry 419) and in the preliminary
  Regulation list (entry 386, 2014 edition, with restrictions).
- **G5** (UL 3300): price verified (462 USD); numeric class limits
  still unverified.
- **G11** (ISO 12100 revision): stage verified (DIS, 40.60);
  content changes unverified.
- **New:** EN 50742:2026 scope/clauses unverified; final OJ text of
  the 31 December list unchecked (re-check early January 2027);
  AI Act classification of a personal robot unassessed; FprEN
  ISO 13482 timetable unverified.

**Next check date:** after 31 December 2026, against the Official
Journal text — and again whenever ISO 13482 edition 2 actually
publishes, at which point the person-carrier question can finally
be answered from the text rather than guessed from an abstract.

## 9. Sources (all accessed 2026-12-19)

1. European Commission, "Commission adopts list of harmonised
   standards to simplify compliance and reduce costs for machinery
   manufacturers", published 2026-12-17:
   https://single-market-economy.ec.europa.eu/news/commission-adopts-list-harmonised-standards-simplify-compliance-and-reduce-costs-machinery-2026-12-17_en
2. European Commission, harmonised standards — Machinery (MR) page:
   https://single-market-economy.ec.europa.eu/single-market/goods/european-standards/harmonised-standards/machinery-mr_en
3. Preliminary first full list of harmonised standards under the
   Machinery Regulation (PDF linked from [2]):
   https://single-market-economy.ec.europa.eu/document/download/d02869f2-2f4f-46c3-b75f-165b2af12f9d_en?filename=Preliminary%20first%20full%20list%20of%20harmonised%20standards%20under%20MR.pdf
4. Commission Implementing Decision (EU) 2023/1586 (OJ L 194,
   2.8.2023), Annex I entry 419:
   https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023D1586
5. Commission Implementing Decision (EU) 2026/2015 of 4 September
   2026 (OJ 7.9.2026), rows 223a/224a, Article 2:
   https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026D2015
6. ISO 13482 Edition 2 catalogue page (stage 60.00, abstract):
   https://www.iso.org/standard/83498.html
7. ISO 13482:2014 catalogue page:
   https://www.iso.org/standard/53820.html
8. ISO/CD 25785-1 catalogue page (stage 30.60, abstract):
   https://www.iso.org/standard/91469.html
9. ISO/DIS 12100.3 catalogue page (stage 40.60):
   https://www.iso.org/standard/12100/rev?browse=ics
10. ANSI webstore, ANSI/CAN/UL 3300:2026 (published 14 August 2026,
    462.00 USD): https://webstore.ansi.org/standards/ul/ansiul33002026
11. ISO 10218-1:2025 catalogue page:
    https://www.iso.org/standard/73933.html
12. ISO 10218-2:2025 catalogue page:
    https://www.iso.org/standard/73934.html
13. ISO/TC 299 catalogue:
    https://www.iso.org/committee/5915511/x/catalogue/
14. Regulation (EU) 2026/1744 of 8 July 2026 (OJ 24.7.2026):
    https://eur-lex.europa.eu/legal-content/EN-ES/TXT/?uri=CELEX:32026R1744
15. European Commission, Digital Omnibus on AI summary:
    https://digital-strategy.ec.europa.eu/en/node/17154/printable/pdf
