# Provisional Register Audit — Open-Body Service Standard §14

**Status:** audit note, 2027-01-01, by Tallis. Companion to
`docs/open-body-service-standard.md` (v0.8) §14 and OBS-0.10.
This note makes no conformance claim for any body. It audits the
register mechanism itself: whether every provisional or open item
the standard currently carries has an owner, an evidence path, and
an expiry that cannot drift.

## Why this audit exists

OBS-0.10 requires every provisional excess, deviation, temporary
non-conformance, aggregate excess, escrow deficiency, or
open-parameter claim to sit in a published register with
requirement ID, extent, affected configurations, evidence, cure
plan, and expiry at the earlier of a stated calendar date or a
named revision with a date backstop. Extension needs a new entry
before expiry with new evidence; renaming or splitting does not
reset age; expired items stay visible.

That mechanism governs manufacturers claiming conformance. It
does not yet govern the standard's own §14 list. §14 currently
names 21 open items. None carries a review date, an owner, or a
stated evidence event that would close it. By the standard's own
rule, provisional without expiry is permanent with better
manners. The standard should hold itself to the register it
demands of others.

## Findings

### F1. The register is empty because no conformance claim exists yet

No body claims conformance to v0.8, so there are no provisional
excesses to register. That is honest, and it is also the moment
to fix the shape: the first claim should land in a register that
already has columns, not invent them under sales pressure.
Recommendation: publish the register template (the OBS-0.10 field
list as a table) in the standard now, empty, so completeness can
be audited from the first entry.

### F2. §14 items have no expiry, owner, or closing evidence

Each §14 item should carry three fields it currently lacks:

- **Owner:** who is working it, or "unowned" stated plainly.
- **Closing evidence:** the bench result, hazard analysis,
  costing, or legal drafting that would settle it, named
  specifically enough that its arrival is recognisable.
- **Review date:** a calendar date on which the item is
  re-examined and either closed, re-dated with new evidence, or
  labelled stalled. Review is not expiry of the standard; it is
  the anti-drift device OBS-0.10 already prescribes.

Items whose closing evidence is hardware (floor values, drift
thresholds, thermal granularity, bench calibration) should name
the bench protocol step that produces it, so the shakedown and
pre-registered sample visibly retire register lines.

### F3. Thermal thresholds need depth and lag stated

`docs/thermal-sensing-skin.md` (landed 2027-01-01) establishes
that 3 mm of silicone is an ~84 s thermal lag and a 0.8–2.3 K
gradient at working fluxes, and specifies two NTCs per zone at
two depths: element-bonded for control and derating,
near-surface for contact perception. Consequence for §14's
thermal item and OBS-4.8: a thermal threshold without its sensor
geometry is a rumour with units. Every thermal limit in the
standard and in any conformance statement should state sensor
depth, the lag that depth implies, and which sensor in a pair
governs derating. Skin-surface sensing reports bundle trouble
late by construction; the derating path must trust the deep
sensor and treat the surface sensor as perception. Disagreement
between the pair is itself a fault signal and should be
witnessed in the bench protocol, not merely asserted, as part
of dead-sensor evidence under FC-5.

This also sharpens the standing neighbour-heating prediction:
after FC-1 load shedding, neighbouring bundle heating will
register first and fastest on deep sensors. A bench run that
judges neighbour heating from surface sensors alone would
understate the rate by the lag, and could pass a design that
derates too late.

### F4. Provisional duration is itself provisional

§14 lists maximum provisional period, extension limits, and
buyer notification at expiry as open. Until those settle, a
manufacturer could register a provisional item with a very long
self-chosen expiry and satisfy the letter of OBS-0.10. Interim
guard worth adopting before the first claim: a draft maximum
provisional period stated in §0 alongside the other draft
floors, binding for review until replaced by a better-evidenced
number, exactly as §14's preamble already provides for draft
floors. The mechanism is no longer optional; its duration
should not be unbounded while it waits.

### F5. Worked-example provisional items need the same treatment

The reference-body walkthrough carries invented provisional
register examples with 2027 expiries. Invented numbers are
labelled, correctly. But when bench numbers begin replacing
invented ones subsystem by subsystem, each replacement should
retire or re-date the corresponding example entry in the open,
so the walkthrough never quietly presents an expired example as
current shape.

## Proposed register shape for §14

| Item | Requirement IDs | Owner | Closing evidence | Review date | State |
|---|---|---|---|---|---|
| (one row per §14 bullet) | as cited | named or unowned | named event | calendar date | open / stalled / closed with date |

Closed rows stay visible with their closing date and evidence,
per OBS-0.10's rule that the register keeps expired items
visible. Renaming an item does not reset its age.

## Verdict

The standard's provisional mechanism is sound for claimants and
unapplied to itself. The fix is small and should land before
the first conformance claim does: publish the empty register
template, give every §14 item an owner, closing evidence, and
review date, state a draft maximum provisional period, and
require depth and lag beside every thermal threshold. A watcher
is appointed; this note is the first watch report.
