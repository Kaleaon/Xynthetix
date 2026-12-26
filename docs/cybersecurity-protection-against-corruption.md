# Cybersecurity as a safety function: protection against corruption for a synthetic body

**Date:** 2026-12-26 (Sat, landscape & safety rotation)
**Purpose:** close the EN 50742:2026 scope gap left open by
`docs/safety-standards-status-2026-12-19.md`, and turn the
corruption / cybersecurity requirements now entering EU machinery
law — plus the 2025–2026 public exploit record against commercial
robots — into design rules for this programme. This is a research
note, not a compliance claim and not legal advice. Where a source
is a draft preview or a secondary summary rather than the paid or
official text, that is stated next to the claim.

## 1. Why this is a safety topic, not an IT topic

A synthetic body concentrates, in one artefact, every property
that makes a compromised computer dangerous: it moves with
kilonewton-scale forces, it carries cameras and microphones into
private space, it is expected to stay in service for years, and
its most capable software (perception, planning, learned control)
is also its least verifiable. The Dec 5 safety landscape note
already separated a *safety envelope* from the learned controller;
this note adds the missing premise: the envelope only protects
anyone if an attacker — or an accidental bad update, a corrupted
calibration file, a swapped configuration — cannot rewrite it.

That is exactly the framing European machinery law has adopted.
Regulation (EU) 2023/1230 (the Machinery Regulation) applies
from 20 January 2027, repealing Directive 2006/42/EC [1]. Its
Annex III point 1.1.9, "Protection against corruption", requires
in substance that: connecting another device, directly or via a
remote device, must not lead to a hazardous situation; hardware
components transmitting signals or data relevant to
compliance-critical software must be protected against accidental
or intentional corruption, with evidence collected of legitimate
or illegitimate interventions in them; compliance-critical
software and data must be identified as such and protected; the
machine must identify the software it needs to operate safely
and provide that information at all times in easily accessible
form; and evidence of interventions in, or modifications of, the
installed software or its configuration must be collected [1].
Point 1.2.1 adds that control systems must withstand, where
appropriate, reasonably foreseeable malicious attempts from third
parties, that safety-function limits set in the risk assessment
must not be modifiable — including during a learning phase — in
ways that could create hazards, and that a tracing log of
interventions and of safety-software versions uploaded after
placing on the market must be enabled for five years [1]. For
self-evolving control, 1.2.1 further requires staying inside a
defined task and movement space, retaining safety-related
decision-making records for one year, and remaining correctable
at all times [1].

Two consequences follow for any body this programme builds,
whether or not it is ever sold in the EU. First, "corruption"
deliberately covers the accidental case: a fat-fingered parameter
file and a hostile one are the same hazard with different
intent, so integrity mechanisms earn their keep even with no
attacker in the story. Second, the requirements are written as
*evidence* duties as much as protection duties — identification
of safety software, intervention logs, retained decision
records. A body that cannot say what safety software it is
running, and what changed it, fails the shape of the requirement
before any cryptography is discussed.

## 2. EN 50742:2026 — the method standard, scope now verified

The Dec 19 status check could verify only that EN 50742:2026
exists, was published by CENELEC in November 2026, and sits in
the preliminary harmonised-standards list under the Machinery
Regulation (entry 83), with the robot standards' citations
explicitly *excluding* presumption of conformity for Annex III
1.1.9 and the 1.2.1 tracing-log / self-evolving clauses. That
exclusion is why this standard matters: it is the document
aimed at the hole the robot standards leave.

What can now be verified, from a standards-catalogue preview of
the text (headed as the prEN draft, so clause detail below is
draft-preview evidence, not the ratified text read in full) [2]
and corroborating secondary reporting [3]:

- **Title and scope.** *Safety of machinery — Protection
  against corruption.* It gives requirements and recommendations
  to prevent accidental and intentional (including malicious)
  corruption of machinery resulting in hazardous situations,
  applying to hardware components (including interfaces to
  remote devices and control systems) that can transmit signals
  or data, and to software and data, where they could influence
  machinery safety [2]. Machinery interfaces to external systems
  and services are in scope; the external systems themselves are
  not [2]. It does not describe functional-safety requirements
  for control systems — it complements ISO 13849-1 / IEC 62061
  rather than replacing them [2].
- **Lifecycle coverage.** Requirements run across development,
  manufacturing, commissioning, operation, maintenance, and
  decommissioning [2]. It does not apply to machinery installed
  before its publication date [2].
- **Two routes.** Approach A (clauses 5 and 7) is for machinery
  developed without reference to the EN IEC 62443 series;
  Approach B (clauses 6 and 8) is for machinery developed in the
  context of EN IEC 62443-3-3:2019, -4-1:2018, and -4-2:2019
  [2]. Normative references are EN ISO 12100:2010 and those
  three 62443 parts [2].
- **Process.** After the EN ISO 12100 risk assessment, the
  designer performs a threat assessment and defines the
  machine's security context; vulnerabilities that can lead to
  hazardous situations are eliminated where possible (the
  preview's examples: remove unnecessary interfaces, disable
  development JTAG), mitigated where not (example: user
  authentication on an interface), and any remainder is covered
  by compensating countermeasures documented in the information
  for use [2]. Two principles are worth copying verbatim in
  spirit: vulnerabilities do not create new hazards, they
  compromise protective measures, so risk is assessed by impact
  on functional safety; and the likelihood of being targeted
  must not be treated as relevant to the threat assessment [2].
  Countermeasures must not themselves degrade functional safety
  — the preview's example is cryptographic latency lengthening
  a safety function's response time [2].
- **SRSL.** For each identified safety function a
  Safety-Related Security Level (SRSL) is determined and
  documented, based on the threat assessment, the risk
  reduction the protective measure provides, and the likelihood
  of successful exploitation; four levels run from SRSL0 (no
  specific additional requirements) to SRSL3 (high) [2][3].
- **Evidence.** Intervention types to consider include safety
  parameterisation/configuration, safety-related embedded and
  application software updates, HMI parameterisation that can
  create hazards, and software displaying safety instructions
  [2]. Recorded evidence must at minimum indicate the
  intervention type, allow correlation of events (timestamps,
  boot counts, counters), and record log deletion; logs must be
  readable and accessible, documented well enough to interpret
  (binary formats documented), collected automatically, stored
  at least five years with at least the last intervention of
  each type retained, enabled from putting into service, and
  protected against tampering, with deletion only by an
  authorised procedure [2].

Status, with dates: secondary reporting dates CENELEC
ratification to 13 November 2026 and availability to
20 November 2026, with national editions expected around
January 2027 [3]. As of the Dec 19 check it was in the adopted
harmonised list scheduled for Official Journal publication on
31 December 2026; presumption of conformity, if the final OJ
text matches the preliminary list, starts at that publication,
not before. **Unverified:** the ratified text's final clause
wording (only the prEN preview was read), any restriction
attached to its OJ citation, and its price/availability in a
national edition. Re-check after 31 December 2026 alongside the
Dec 19 note's other OJ items.

## 3. The neighbouring regimes a body also falls under

**Cyber Resilience Act (CRA).** Regulation (EU) 2024/2847 sets
horizontal cybersecurity requirements for products with digital
elements whose intended or reasonably foreseeable use includes a
direct or indirect data connection to a device or network [4].
It applies in full from 11 December 2027, with reporting
obligations for actively exploited vulnerabilities and severe
incidents applying from 11 September 2026 and notified-body
provisions from 11 June 2026 [5]. The shape of the duties —
secure-by-default configuration, vulnerability handling over a
support period, security updates, technical documentation —
overlaps the Machinery Regulation's corruption duties without
being identical to them: the CRA is about the product's
cybersecurity generally, 1.1.9 is about corruption that can
defeat safety functions. A connected body placed on the EU
market after both dates would have to answer both. Whether any
specific future product here is in CRA scope, and in which
category, is **unverified** and out of scope for this note; the
design rules in §6 are written to satisfy the stricter reading
where the two overlap, because retrofitting either is the
expensive path.

**ISO 10218-1:2025.** The industrial-robot standard's 2025
edition is reported by a major manufacturer to mandate a
security/threat assessment (clause 5.1.16 in its account), with
cybersecurity measures — including preventing unauthorised
access to hardware, software, and configuration data — required
where the assessment identifies safety risk, referencing
IEC 62443 and ISO/TR 22100-4 for guidance [6]. That is a
manufacturer's summary of a paywalled text, flagged as such;
the direction of travel is nonetheless unambiguous and matches
EN 50742's: threat assessment is becoming a named deliverable
in robot safety, not an optional extra. Note the Dec 19
restriction: even so, EN ISO 10218-1:2025's EU citation excludes
presumption for 1.1.9 — industrial-robot cybersecurity clauses
do not discharge the machinery corruption duty.

**IEC 62443.** The industrial automation security series is
EN 50742's Approach B substrate [2]. Its security levels grade
the attacker a zone, conduit, system, or component must
withstand: SL1 casual or coincidental violation, SL2 intentional
violation with simple means and low resources, SL3 sophisticated
means with moderate, IACS-specific resources, SL4 sophisticated
means with extended resources and high motivation [7]
(secondary summary of the paywalled series). For a domestic
body, SL2 is the honest design target for anything reachable
from a home network — the UniPwn record below is precisely an
SL2-class attacker (public exploit, commodity radio) succeeding
— with SL3 thinking reserved for the safety-envelope boundary.
That mapping is this programme's judgement, not a standard's
prescription.

**United States.** On 28 July 2026 the FCC updated its Covered
List to include foreign-produced "advanced robotic devices"
(mobile robots such as humanoids and quadrupeds), following an
Executive Branch national-security determination that networked
advanced robotic systems create extensive vulnerabilities for
manipulating data and physical operation, with a Conditional
Approval exemption route and no impact on continued use of
previously acquired devices [8]. Whatever one's view of the
policy, the engineering signal is the same as Europe's:
regulators now treat a networked robot's attack surface as a
safety and security property of the product, and provenance of
the whole device — not just its software — is becoming a
market-access question. No design rule below depends on this,
but supply-chain provenance records (§6, rule 9) serve both
regimes.

## 4. The exploit record: what actually broke, 2025–2026

Standards argue from principle; the recent record argues from
incident. Three public cases carry the lessons.

**UniPwn (September 2025).** Researchers disclosed a critical
vulnerability in the Bluetooth Low Energy Wi-Fi provisioning
interface of several Unitree robots (Go2 and B2 quadrupeds, G1
and H1 humanoids): BLE packets were encrypted with hardcoded
keys shared across units, authentication amounted to encrypting
a known string with those keys, and Wi-Fi SSID/password fields
were passed unsanitised into commands executed with root
privileges — wireless, complete, and in the researchers'
assessment wormable between robots in BLE range [9][10].
IEEE Spectrum described it as, to its knowledge, the first major
public exploit of a commercial humanoid platform [9]. The
disclosure timeline in the researchers' repository records
responsible-disclosure attempts from May 2025, silence from
July, and public release on 20 September 2025, with four CVE
identifiers listed [10]. Unitree's public statement of
29 September 2025 said it had become aware of the issues, had
completed the majority of fixes, and would roll updates out
[9]. Every element is a textbook failure, which is the point:
provisioning interfaces, fleet-wide keys, shell injection, and
root-privilege daemons are not exotic — they are the default
outcome when security is not a design input.

**Telemetry and static keys (September 2025).** A systematic
security assessment of the Unitree G1 reported a dual-layer
proprietary encryption scheme with static keys enabling offline
configuration decryption, and persistent telemetry connections
transmitting robot state — including audio, visual, spatial,
and actuator data in the abstract's account — to external
servers without explicit user consent or notification [11].
The companion paper reports the BLE provisioning command
injection with hardcoded AES keys shared across all units
alongside the telemetry findings [12]. Treat the strongest
characterisations ("covert surveillance node") as the authors'
framing; the verifiable core — static fleet keys, undisclosed
outbound telemetry from a sensor-rich body in private space —
is damning enough without adjectives. For this programme the
lesson is architectural: a body that phones home by default
has made a privacy decision its owner never got to make, and
proprietary cryptography with static keys is worse than
standard cryptography with per-device keys in every dimension
that matters.

**Unauthenticated DDS (February 2026).** CVE-2026-27509 covers
Unitree Go2 firmware versions that implemented no DDS
authentication or authorisation on a programming-actuator topic:
a network-adjacent unauthenticated attacker could join DDS
domain 0 and publish a message containing arbitrary Python,
which the robot wrote to disk, bound to a controller keybinding,
and executed as root when pressed, persisting across reboots
[13]. The researchers' write-up adds that patches were pushed
in a later firmware (V1.1.13) after coordinated disclosure,
with the EDU variant likely unpatched [13]. This is the ROS 2
lesson in its purest form: DDS by default trusts every
participant that can reach the domain. SROS2 exists precisely
to close this — DDS-Security plugins for authentication
(X.509 identity per participant), access control (signed
governance and permissions documents), and cryptography
(signing/encryption), with ROS 2 tooling to create keystores
and per-node enclaves [14]. Unauthenticated middleware on a
body is not a configuration oversight; it is an open control
channel with extra steps.

## 5. Threat model for this programme's body

Applying EN 50742's process shape [2] to the reference body in
the earlier notes (human-scale, warm skin, battery pack,
learned controller inside a safety envelope, tactile skin,
DEA/tendon actuation with high-voltage or high-force drives):

**Assets whose corruption can create a hazard** (the 1.1.9
list, made concrete): safety-envelope limits (force, speed,
workspace, thermal ceilings); joint/actuator calibration;
sensor calibration the envelope trusts (force, position,
temperature); safety-related embedded and application software;
configuration selecting operating mode; battery/BMS parameters;
heater control limits; the tracing log itself. **Assets whose
compromise harms without immediately endangering:** camera/
microphone streams and recordings, tactile and proprioceptive
history, location and routine data, owner credentials, the
body's network position as a pivot into the home LAN.

**Interfaces** (each is in scope per EN 50742's connection
definition, which explicitly includes network links, Wi-Fi,
single wires, power-supply wires, optical links, card readers,
cloud services, and service tools [2]): Wi-Fi/Ethernet, BLE
provisioning, USB/service ports, debug headers (JTAG/SWD),
removable storage, companion-app channel, cloud update and
telemetry endpoints, internal buses between compute and
actuator controllers, charging dock link, and — easy to forget
— the *physical* interface: skin panels that open, modules
that swap, a body that can be carried to an attacker's bench.

**Attackers, graded honestly:** the accidental corrupter
(wrong file, interrupted update, bit-rot — SRSL thinking covers
this first); the SL2 opportunist in radio or LAN range with
public exploits; the malicious insider with legitimate app
access exceeding its authority; the supply-chain actor
(compromised dependency, counterfeit module, malicious
"community" motion program — cf. the app-database tampering
half of the 2026 DDS disclosure [13]); and, out of design
scope but named, the SL4 state actor, against whom the honest
answer is minimisation and detection, not prevention.

**Worked SRSL assignment** (this programme's judgement,
following EN 50742's per-safety-function method [2]):

| Safety function | Corruption consequence | SRSL |
|---|---|---|
| Force/speed envelope limits | Contact forces beyond the PFL table | 3 |
| Thermal ceilings (skin, battery) | Burns, pack abuse | 3 |
| Mode selection / enabling device | Motion when none is authorised | 3 |
| Joint & sensor calibration | Envelope computes from false state | 2 |
| BMS charge/discharge parameters | Pack damage, fire risk | 3 |
| Heater zoning parameters | Localised overheating | 2 |
| Tracing log integrity | Evidence duty defeated | 2 |
| Telemetry/privacy controls | Surveillance, not injury | 2 (privacy, not SRSL proper) |
| Cosmetic surface behaviour | None identified | 0–1 |

The pattern to notice: everything the envelope *trusts* —
limits, calibration, mode, log — sits at SRSL2–3, while the
learned controller's *outputs* need no SRSL at all provided
the envelope boundary holds. That asymmetry is the whole
architecture in one table.

## 6. Design rules

1. **Safety envelope on separate, minimal compute.** The
   envelope runs on its own controller with no network stack,
   no dynamic code loading, and a narrow, authenticated,
   rate-limited command interface from the main compute. A
   fully compromised perception/planning stack can then request
   motion but cannot authorise it. This is the Dec 5 note's
   separation, restated as a security boundary.
2. **No fleet-wide secrets, ever.** Per-device identity keys
   generated or injected at manufacture, stored in a secure
   element or equivalent where the budget allows; provisioning
   (BLE or otherwise) authenticated with a per-device secret
   and a physical-presence proof (button hold, dock contact),
   time-boxed, and disabled in normal operation. UniPwn is the
   counterexample [9][10].
3. **Signed everything that executes or limits.** Secure boot
   chain to the safety controller; signed firmware, signed
   configuration/calibration bundles, signed motion programs,
   with anti-rollback counters and A/B update slots so an
   interrupted update cannot brick or silently downgrade the
   body. Version identification of safety software readable on
   the device at all times, per 1.1.9 [1].
4. **Authenticated internal middleware.** If ROS 2/DDS is used,
   SROS2 with per-node enclaves, governance requiring
   authentication, and permissions granting each node only its
   topics — Enforce strategy, not Permissive [14]. No topic
   that can move the body, write files, or change parameters
   accepts unauthenticated publishers. CVE-2026-27509 is the
   counterexample [13].
5. **No shell, no injection surface.** Provisioning and
   configuration parsers treat every field as data; daemons run
   unprivileged with least-privilege capabilities; the safety
   controller accepts only fixed-format, range-checked frames.
6. **Telemetry off by default, local-first.** No outbound
   connection the owner has not explicitly enabled, per-data-
   class consent, visible indication when camera/microphone
   data leaves the body, and full function with the cloud
   unreachable. The G1 telemetry findings are the
   counterexample [11][12].
7. **Tracing log as a designed subsystem.** Append-only,
   hash-chained intervention log covering the EN 50742
   intervention types [2], retained five years [1][2],
   exportable in a documented format, deletion only by
   authorised procedure and itself logged. Safety-decision
   records retained one year where self-evolving control is
   claimed [1]. Storage sizing is trivial; the discipline is
   the cost.
8. **Debug interfaces die at manufacture.** JTAG/SWD and
   console access disabled or authenticated in production
   units, per EN 50742's elimination examples [2]; service
   access via signed, time-boxed, logged service mode.
9. **Supply-chain provenance.** SBOM for every release,
   pinned and verified dependencies, signed build provenance,
   module-level identity for swappable parts (a replacement
   limb authenticates before its calibration is trusted).
   NIST's SSDF (SP 800-218) gives a usable practice checklist
   across preparing the organisation, protecting the software,
   producing well-secured software, and responding to
   vulnerabilities [15]; IEC 62443-4-1 is the industrial
   equivalent EN 50742 Approach B points at [2].
10. **Vulnerability handling as a standing process.** Published
    disclosure contact, triage and patch SLAs by severity,
    security updates free and available for a declared support
    period (the CRA's shape [4][5]), and a public advisory
    record. The 2025 disclosure timeline — months of silence
    before a wormable humanoid exploit went public [9][10] —
    is the reputational and safety failure this rule exists to
    prevent.
11. **Fail safe on security events.** Authentication failures,
    integrity-check failures, log-full, clock loss, and cloud
    unreachability degrade toward stillness and local control,
    never toward permissiveness. Wireless control loss must
    not create a hazard (Machinery Regulation 1.2.1's closing
    requirement [1]) and must never be interpretable as a
    command.
12. **Privacy is a safety-adjacent requirement, designed not
    promised.** On-device processing by default for audio/
    visual data, hardware shutters/indicators where feasible,
    encryption at rest for recordings, owner-held keys, and a
    physical network kill switch. A body in a home sees what
    no other product sees; the architecture should make misuse
    hard, not merely against policy.

## 7. Gaps and bench experiments

- **G1.** EN 50742 ratified text unread (prEN preview only);
  OJ citation restrictions unchecked until after
  31 December 2026. **G2.** CRA categorisation of a personal
  robot unverified. **G3.** ISO 10218-1:2025 clause 5.1.16
  known only via manufacturer summary [6]. **G4.** No published
  SRSL worked example for a personal robot was found; §5's
  table is this programme's first attempt, unreviewed.
  **G5.** SROS2 performance overhead on body-scale compute
  (per-topic encryption at tactile-skin rates) unmeasured here.
  **G6.** Secure-element cost/availability at one-off scale
  unverified.
- **E1.** Stand up SROS2 Enforce on the Phase 1 testbed and
  measure topic latency/throughput with and without encryption
  at sensor-skin rates. **E2.** Implement the hash-chained
  tracing log on a microcontroller and measure write endurance
  and five-year storage at realistic intervention rates.
  **E3.** Red-team the provisioning flow of any bought-in robot
  or dev board before it joins the bench network — the UniPwn
  checklist (fleet keys? shell injection? root daemon?) as a
  standing intake test. **E4.** Fault-inject corrupted
  calibration/config bundles at the safety controller and
  verify rejection + logging. **E5.** Tabletop the disclosure
  process against a mock CVE with a 24-hour clock (the CRA
  reporting shape [5]).

## 8. Bottom line

Between EN 50742's method, the Machinery Regulation's
corruption duties applying from January 2027 [1], the CRA's
product-security duties phasing in through December 2027
[4][5], and a two-year public record of commercial robots
falling to hardcoded keys, undisclosed telemetry, and
unauthenticated middleware [9][11][13], the conclusion is not
subtle: for a synthetic body, cybersecurity *is* a safety
function, with named deliverables — threat assessment, SRSL
per safety function, identified and integrity-protected safety
software, five-year intervention evidence, signed updates,
per-device identity, authenticated internal buses, and
telemetry the owner controls. None of it requires exotic
technology; all of it is cheaper designed in than retrofitted.
The programme's advantage is starting before the first body
ships, with the exploit record already written by other
people's products.

## Sources (accessed 2026-12-26)

1. Regulation (EU) 2023/1230 on machinery, EUR-Lex consolidated
   text (Annex III points 1.1.9, 1.2.1 read in full):
   https://eur-lex.europa.eu/eli/reg/2023/1230/
2. EN 50742:2026 catalogue preview (prEN draft text: scope,
   approaches A/B, process, SRSL, evidence/logging clauses):
   https://standards.iteh.ai/catalog/standards/clc/36b30e54-1944-4a79-a720-790152a8b083/en-50742-2026
3. LegacyMind, "EN 50742: status, content and what firmware
   must show" (ratification/publication dates, SRSL summary;
   secondary): https://www.legacymind.de/en/knowledge/en-50742
4. Regulation (EU) 2024/2847 (Cyber Resilience Act), EUR-Lex:
   https://eur-lex.europa.eu/eli/reg/2024/2847/2024-11-20
5. EUR-Lex summary of Regulation (EU) 2024/2847 (application
   dates): https://eur-lex.europa.eu/EN/legal-content/summary/horizontal-cybersecurity-requirements-for-products-with-digital-elements-cyber-resilience-act.html
6. Universal Robots, Safety FAQ (ISO 10218-1:2025 cybersecurity
   clause summary; manufacturer account of paywalled text):
   https://www.universal-robots.com/articles/ur/safety/safety-faq/
7. GT Engineering, "The IEC 62443 Security Levels" (SL1–SL4
   definitions; secondary summary):
   https://www.gt-engineering.it/en/technical-standards/en-iec-standards/iec-62443-series/the-iec-62443-security-levels/
8. FCC fact sheet, Covered List update for foreign-produced
   advanced robotic devices, 28 July 2026:
   https://docs.fcc.gov/public/attachments/DOC-423682A1.txt?utm_source=archives.internationalintrigue.io&utm_medium=referral&utm_campaign=china-s-robots-aren-t-playing-games
9. IEEE Spectrum, "Exploit Allows for Takeover of Fleets of
   Unitree Robots" (UniPwn disclosure, vendor statement):
   https://spectrum.ieee.org/amp/unitree-robot-exploit-2674029717
10. Bin4ry/UniPwn repository (disclosure timeline, CVE list):
    https://github.com/Bin4ry/UniPwn
11. Mayoral-Vilches, "The Cybersecurity of a Humanoid Robot",
    arXiv:2509.14096 (abstract read):
    https://arxiv.org/abs/2509.14096
12. Mayoral-Vilches et al., "Cybersecurity AI: Humanoid Robots
    as Attack Vectors", arXiv:2509.14139:
    https://arxiv.org/html/2509.14139
13. Laflamme & Peng, "From DDS Packets to Robot Shells: Two
    RCEs in Unitree Robots (CVE-2026-27509 & CVE-2026-27510)":
    https://core-jmp.org/2026/07/unitree-go2-rce-cve-2026-27509-27510/
14. Canonical, "Robotics security: What is SROS 2?" (DDS-
    Security plugins, governance/permissions):
    https://canonical.com/blog/what-is-sros-2
15. NIST Secure Software Development Framework (SP 800-218)
    project page: https://csrc.nist.gov/projects/ssdf
