# Project log

## 2026-09-16 — the v7 artefacts entered the repository by accident, and stay

Fourteen files were committed in `1b1bf33`, whose message describes the
normative-base declaration and mentions none of them:

```
output/v7-sgai-spec.md                           output-analysis/v7-spec-validation.md
output/v7.1-sgai-spec.md                         output-analysis/v7-detail-review.md
output/v7.2-sgai-spec.md                         output-analysis/v7-dash-conformance-audit.md
output-analysis/v7.1-comparison.md               output-analysis/v7.1-spec-validation.md
output-analysis/v7.2-comparison.md               output-analysis/v7.1-detail-review.md
                                                 output-analysis/v7.1-dash-conformance-audit.md
                                                 output-analysis/v7.2-spec-validation.md
                                                 output-analysis/v7.2-detail-review.md
                                                 output-analysis/v7.2-dash-conformance-audit.md
```

Roughly seventeen thousand lines. They had been untracked all day. Five
regenerated `context-analysis/` files rode the same commit, also
unmentioned.

**How**: a `git add -A` in a commit about something else. Nobody decided
to add them; the command did.

**They stay.** Every earlier iteration from v1 to v6 is versioned, so
removing these now would change that policy by accident in the opposite
direction — the same way they arrived.

**This entry exists instead of a rebase.** With nothing yet pushed the
history could have been rewritten into something tidier, but tidier is
not the goal: a rewritten history would say the files arrived
deliberately, which is false, and would erase that a broad `git add`
can commit seventeen thousand lines nobody looked at. The defect is not
that the files are in the repository. It is that a commit message
described one change and delivered twenty.


## 2026-07-13 — phase closed: 02-wg-feedback-round-1

Closed the working-group feedback round-1 phase. All of the WG chair's
10 feedback items (round 1 file-based review 2026-05-20 + round-2 Slack
thread 2026-05-29) are resolved and incorporated into `context/`. The
last open task, **T-08** (confirm the ADS+APS split matches the WG chair's
ADS→APS rename intent), is marked `done`: the four-actor split
(Publisher / ADS / APS / Player) is in the committed spec
(`context/02-actors.md`, R2/R2.2), and the explicit confirmation with
The WG chair is treated as an external, non-blocking follow-up (to raise in the
next `#wg-industry` exchange), not a phase blocker.

Closure report written to
`phases/02-wg-feedback-round-1/REPORT.md`. PHASE.md set to `closed`
(`closed: 2026-07-13`). PROJECT.md phase pointer and `last_update`
updated; no phase is currently active.

Context for the close: a later spec-refinement iteration (commit
`97e6f71`, 2026-07-13) landed changes that are this project's own scope,
distinct from the WG chair's review — R28 (ClickThrough carrier as a normative
requirement), R23 narrowed to a generic best-effort carrier, R26 scoped
to image-only fill, new use-cases UC-11 (R28) / UC-12 (R20), SVTA
namespace alignment, and the `CLAUDE.md` rule that requirements must be
self-contained and concise. Recorded here as part of everything worked
up to the close; not attributed to tasks T-01..T-07.

## 2026-07-10 — New use cases and extensions (the project lead): UC-11 ClickThrough (R28), UC-12 overlapping same-family windows + fallback (R20), UC-05 live variant (R25), UC-02/UC-03 playback-speed extensions (R19)

Added new use cases and extended existing ones in
`context/04-use-cases.md` to exercise requirements that had no use-case
coverage yet. Working tree only, not committed.

- **UC-11 — ClickThrough (R28)** — new. An ad's resolution document
  carries the ClickThrough URL plus its click-tracking URL(s); the
  viewer activates the click (remote select / tap) and the Player opens
  the ClickThrough and fires the click-tracking at the moment of
  activation, not by the timeline. Exercises R28.1 (APS populates both
  URLs) and R28.2 (Player reads and fires on activation). Brief contrast
  with the timeline beacons of R13 / R6 (the click has no presentation
  time). Device classes collapsed to one sentence (D1–D5 read and fire
  identically; input-driven, not decoder-driven). One-line backward-compat
  note connecting to UC-07 (a legacy Player renders the ad but the click
  is inert per R1). Per the project lead, R23 (AdSystem/AdTitle) contrast was
  explicitly dropped — nothing to show.
- **UC-12 — Overlapping same-family windows with fallback (R20)** — new.
  Two same-family overlay windows overlap in the primary `MPD`; the
  Player serves the first and falls back to the second only when it
  cannot access the first window's resolution document (APS/event URL
  failure). Never concurrent. Exercises R20.1. One sentence on the axis
  vs R14 (R20 selects which window is served; R14 sequences the forms
  inside it). Device classes collapsed to one sentence (window selection,
  not rendering — largely device-agnostic).
- **UC-05 — live-content variant (R25)** — extension. Added a
  "Live-content variant (presentation-time freeze)" sub-scene: the
  viewer pauses inside the pause-ad window in live content; presentation
  time freezes inside the window while the live edge advances in
  wall-clock; the pause-ad stays admissible until resume; a later jump to
  the live edge is a post-resume Player action outside the window.
  Exercises R25.1. Integrated into UC-05, not a separate UC.
- **UC-02 — trick-play variant (R19)** — extension. Added a sub-scene:
  the viewer watches at 1.5x/2x when the mid-content slot triggers; the
  ad renders at the primary's speed, wall-clock on-screen time is
  `duration / playback_speed`; the cap (R4) and beacon schedule (R13)
  operate on the presentation timeline. Exercises R19.
- **UC-03 — playback-speed mirror note (R19)** — one-line note mirroring
  the UC-02 variant for overlays.
- **Indexes** — Coverage table updated with UC-11 (category "Interaction")
  and UC-12 (category "Selection") rows; Terminology table gains a
  "Click-through → UC-11" row. Existing UCs use no "Requirements
  exercised:" closing line, so none was added (pattern not invented).
- **Matrix** — `context-analysis/uc-coverage-matrix.md` is now stale and
  left for regeneration by the build step (not edited by hand).

## 2026-07-10 — Namespace correction (the project lead): R23 metadata carrier realigned to the canonical SVTA Ads WG namespace; invented `urn:qualabs:sgai:<year>` removed

The round-2e edit had wrongly assigned the R23 generic-metadata carrier
to a Qualabs vendor namespace (`urn:qualabs:sgai:<year>`), framing it as
"not part of this spec", while keeping R28's ClickThrough carrier under
the SVTA Ads WG namespace as "the exception". This contradicted the
canonical namespace policy: every XML element the spec introduces lives
under the single SVTA Ads WG extension namespace
`urn:svta:dash:sgai:<year>` (06-naming-and-namespaces.md, corroborated by
08-dash-extension-rules.md §, 07-backward-compat-checklist.md, and every
conformance audit, which use `urn:svta:dash:sgai:2026` on every SVTA
element and never `urn:qualabs`). The Qualabs namespace is reserved for
experimental extensions that are NOT part of the spec; R23 is a numbered
requirement of the spec, so its carrier belongs to SVTA. The invented
`urn:qualabs:sgai:<year>` was replaced by the canonical SVTA namespace.
The R23-vs-R28 distinction is normative interoperability (best-effort vs
mandatory-read), not namespace: both carriers are SVTA. Working tree
only, not committed.

- **`context/06-naming-and-namespaces.md`** — "Element / attribute
  extension namespaces" section rewritten. Removed the paragraph and the
  `urn:qualabs:sgai:<year>` bullet that placed the R23 carrier in the
  Qualabs vendor namespace, and the "ClickThrough is the exception"
  paragraph. Now states that every XML element the spec introduces
  (including both the R23 metadata carrier and the R28 ClickThrough
  carrier) lives under the single SVTA Ads WG namespace, and that the
  R23/R28 difference is normative interoperability, not namespace. The
  general "Vendor extensions (Qualabs)" section (`urn:qualabs:<feature>:<year>`
  for genuine non-spec experiments) was left intact.
- **`context/03-requirements.md` R23 / R23.1** — "vendor-namespaced
  extension elements" / "does not recognise the vendor namespace"
  reworded to "extension elements in the SVTA Ads WG namespace" and the
  best-effort/ignorable property re-grounded on foreign-namespace
  handling (conformant Player MAY drop; legacy Player discards unknown
  namespace) rather than on a vendor namespace.
- **`context/05-dash-linear-interfaces.md`** — the VAST↔DASH mapping
  rows for `<AdSystem>`/`<AdTitle>`/`<Advertiser>`, `<UniversalAdId>`,
  the `<ClickThrough>` contrast line, and the UniversalAdId prose all
  changed from "vendor-namespaced" / "best-effort vendor namespace" to
  "best-effort SVTA-namespaced carrier" (R23), keeping the best-effort
  vs normative (R28) contrast intact.
- **Consistency check** — grep over `context/` confirms no remaining
  `urn:qualabs:sgai` and no remaining "vendor-namespaced" reference tied
  to R23; the only surviving `urn:qualabs:*` is the general
  `urn:qualabs:<feature>:<year>` pattern for non-spec experiments.

## 2026-07-10 — Refinement sub-round (the project lead, round 2g): R28 shortened and made concise; long grounding kept in 05, not in the requirement; R23 no longer references R28

R28 had grown too long and verbose across the 2e / 2f rounds. The project lead
asked to make it much shorter and more concrete. The requirement now
carries only the essential idea (a normative, mandatory carrier for the
ClickThrough URL plus its click-tracking URL(s), and that the click is
fired on user activation, not by the callback timeline) with a single
grounding anchor (§5.10.1). The long grounding detail — that the
callback fires its HTTP GET at the presentation time (§5.10.4.5.2 /
Table 47) and the `urn:mpeg:dash:nonlinearplayback:2020` precedent where
the event is anchored to the timeline while the user interaction stays
outside the trigger — now lives only in `05-dash-linear-interfaces.md`,
where the ClickThrough / callback mapping already carried it. Working
tree only, not committed.

- **`context/03-requirements.md` R28 body** — cut from ~28 lines to two
  sentences. Removed the timeline-beacon recap (impression / quartiles),
  the §5.10.4.5.2 / Table 47 citation, and the nonlinearplayback:2020
  precedent paragraph. Only §5.10.1 remains as grounding in the
  requirement. The essentials are preserved: mandatory normative carrier
  for the ClickThrough URL + click-tracking, not relegated to a
  vendor-namespaced extension, and the click-tracking fired on user
  activation rather than through the callback presentation-time trigger.
- **`context/03-requirements.md` R28.1 / R28.2** — shortened to one
  sentence each while keeping the same normative content (APS populates
  both URLs in the normative carrier; Player reads the ClickThrough and
  fires click-tracking on user activation, not via the callback trigger).
- **`context/03-requirements.md` R23** — removed the sentence in the R23
  body that distinguished R23 from R28 ("It is also distinct from R28:
  …") and the trailing R28 reference in R23.1. R23 keeps its own idea
  (generic best-effort carrier for AdSystem / AdTitle, safely ignorable)
  and its distinction from R6, but no longer references R28.
- **`context/05-dash-linear-interfaces.md`** — checked; the long
  grounding (§5.10.4.5.2 / Table 47 + nonlinearplayback:2020, with the
  timeline-anchored-event / outside-timeline-interaction split) is
  already present in the `<ClickThrough>` / `<ClickTracking>` mapping
  row. No change needed — the detail now lives here and not in the
  requirement.
- **Consistency check** — grep over `03-requirements.md` confirms R23
  no longer mentions R28, and R28 no longer asserts the click-tracking
  uses the callback event scheme.

## 2026-07-10 — Refinement sub-round (the project lead, round 2f): R28 click-tracking corrected — it no longer reuses the DASH callback event scheme

Correction to the R28 introduced in round 2e. Verification against
DASH 6th edition (confirmed via NotebookLM with verbatim citations)
showed the callback event scheme is timeline-triggered and cannot
represent a user-triggered event such as a click: DASH events are
timeline-scheduled and the callback fires its HTTP GET at the scheduled
presentation time (ISO/IEC 23009-1 §5.10.1; §5.10.4.5.2 / Table 47).
The 2e text erroneously said the click-tracking MUST reuse the callback
event scheme of R6 / R13.4. Corrected: the timeline-scheduled ad
beacons still reuse the callback scheme (that is right), but the
ClickThrough URL and its click-tracking are now co-located in the
normative ClickThrough carrier and the Player fires the click-tracking
when the viewer activates the ClickThrough (on click), not via the
presentation-time trigger. Precedent cited: DASH's interactive
nonlinear-playback scheme (`urn:mpeg:dash:nonlinearplayback:2020`),
where the event is anchored to the timeline while the user interaction
is handled outside the timeline trigger. Working tree only, not
committed.

- **`context/03-requirements.md` R28 body** — the click-tracking
  clause was rewritten. Removed the assertion that the click-tracking
  MUST reuse the R6 beacon carrier / callback event scheme. New text:
  timeline-scheduled beacons reuse the callback scheme per R6 / R13.4;
  a ClickThrough activation has no presentation time and DASH defines
  no user-triggered event (§5.10.1; §5.10.4.5.2 / Table 47), so the
  resolution document MUST carry the ClickThrough URL together with its
  click-tracking URL(s) in the normative carrier and a conformant
  Player MUST fire the click-tracking on user activation, not via the
  callback presentation-time trigger; nonlinearplayback:2020 cited as
  precedent for the timeline-anchored-event / outside-timeline-
  interaction split.
- **`context/03-requirements.md` R28.1 / R28.2** — R28.1 (APS) now
  requires populating BOTH the ClickThrough URL AND its click-tracking
  URL(s) in the normative carrier. R28.2 (Player) now requires reading
  the ClickThrough URL from the normative carrier AND firing its
  click-tracking on user click, NOT via the presentation-time trigger
  of the callback event scheme. The prior "read the ClickThrough and
  fire click-tracking via the R6 callback carrier" wording was removed.
- **`context/03-requirements.md` R6 note** — the line stating that the
  R28 click-tracking reuses R6's beacon carrier was corrected: the
  timeline-scheduled beacons reuse the callback carrier, but the R28
  click-tracking is not timeline-scheduled, is not carried by the
  callback event scheme, and is fired on user activation. R6 / R13.4
  themselves (timeline beacons) are unchanged.
- **`context/05-dash-linear-interfaces.md` VAST↔DASH mapping** — the
  `<ClickThrough>` / `<ClickTracking>` row now states the ClickThrough
  URL and its click-tracking URL(s) are carried together in the
  normative carrier and the click-tracking fires on user click, not via
  the callback timeline. Existing grounding preserved (DASH 6th defines
  no native carrier for Click-through URLs). Added §5.10.1 and
  nonlinearplayback:2020 as backing that DASH has no user-triggered
  event.
- **`context/06-naming-and-namespaces.md`** — checked; already
  consistent (both the ClickThrough URL and its click-tracking are
  carried by the R28 normative carrier under the SVTA Ads WG namespace,
  not an EventStream callback). No change needed.
- **Consistency check** — grep over `context/` for `R28` and for
  `click` near `callback` confirms no remaining assertion that the
  click-tracking uses the callback event scheme.

## 2026-07-10 — Refinement sub-round (the project lead, round 2e): R23 narrowed to best-effort generic metadata; new R28 elevates ClickThrough to a normative carrier; UniversalAdId declared out of DASH scope

The project lead split the application-level metadata carrier into two distinct
requirements: a generic best-effort carrier (R23, unchanged in spirit)
and a normative, interoperable carrier specifically for ClickThrough
(new R28). The rationale: the click MUST work across every conformant
Player, so it cannot ride the ignorable vendor-namespaced carrier that
generic metadata uses. UniversalAdId is dropped from the DASH carrier
scope entirely because its tracking / reconciliation role is handled by
VAST on the ADS side. Working tree only, not committed.

- **`context/03-requirements.md` R23** — narrowed to *generic*
  application-level metadata with no native DASH carrier. Examples
  trimmed to `AdSystem`, `AdTitle`, "etc."; `ClickThrough` and
  `UniversalAdId` removed from both the R23 body and R23.1. The
  optional / best-effort / ignorable nature is now stated explicitly
  (a Player that does not recognise the vendor namespace drops the
  metadata and nothing breaks), and R23 cross-refs R28 to make the
  boundary explicit: ClickThrough is NOT covered by the best-effort
  carrier.
- **`context/03-requirements.md` R28 (new)** — added at the end of the
  Tracking sub-section (ascending numeric order after R24). The
  resolution document MUST carry the ClickThrough URL and its
  click-tracking through a normative, interoperable carrier the spec
  defines explicitly, so every conformant Player reads it the same way
  and the click works cross-Player. Contrasted explicitly with R23
  (optional / ignorable). The click-tracking MUST reuse the existing
  R6 beacon carrier (DASH callback event scheme, per R13.4); no new
  tracking scheme. Conformance criteria: R28.1 (APS MUST populate the
  normative carrier) and R28.2 (Player MUST read the ClickThrough and
  fire its click-tracking via the R6 carrier). R6's cross-ref note
  updated to mention R28 reuses its beacon carrier.
- **`context/05-dash-linear-interfaces.md` VAST↔DASH mapping** — the
  `<ClickThrough>` / `<ClickTracking>` row now reflects the R28
  normative carrier (click-tracking via the callback scheme), instead
  of "no native carrier — sidecar or vendor namespace". The
  `<AdSystem>` / `<AdTitle>` row was re-anchored on R23 directly (it
  previously said "same conclusion as `<ClickThrough>`", which no
  longer holds). The `<UniversalAdId>` row and the "lost in
  translation" bullet were reframed: no hole left behind, but the id is
  declared intentionally out of the DASH carrier scope and left on the
  VAST / ADS side (with the reason recorded — tracking handled by VAST).
- **`context/06-naming-and-namespaces.md`** — the vendor-namespace
  paragraph now distinguishes the generic best-effort carrier (R23,
  Qualabs vendor namespace) from the ClickThrough normative carrier
  (R28), which lives under the SVTA Ads WG extension namespace, not the
  vendor-private one.
- **Coherence check** — no conflict with R11 (the spec defines its OWN
  ClickThrough carrier, it does not depend on VAST; the URL originates
  in VAST but is transcribed into a DASH-native carrier, same pattern
  as R6 / R13) nor with R18 (defining the resolution-document format is
  in scope; R28 constrains the document, not the ADS / APS API
  contract). No commit.

## 2026-07-10 — Refinement sub-round (the project lead, round 2d): side-by-side background further restricted to IMAGE ONLY (no web/HTML)

Follow-up to 2c. The project lead tightened the constraint further: the
side-by-side / double-box background is now **image only**, dropping the
web/HTML option left in 2c. The background is a still image, never a
video and never a web/HTML surface. Working tree only, not committed.

- **`context/03-requirements.md` R26** — body carrier sentence, the
  device-budget "worked cases" paragraph, and R26.3 all changed from
  "image or web/HTML surface" to "a still **image**, never a video and
  never a web/HTML surface". Surface arithmetic updated: a video ad
  needs two decoders (primary + ad video) plus an **image** surface for
  the background; an image / HTML ad needs one decoder (primary) plus an
  image / HTML surface for the ad and an **image** surface for the
  background. The ad still admits the full R15 carrier set (video /
  image / HTML); only the background is restricted.
- **`context/04-use-cases.md`** — UC-04 layout taxonomy bullet, UC-10
  scenario intro, and the D1 / D3 device analyses updated so the
  background surface is image only (ad may still be image / HTML). UC-09
  and the D4 / D5 analyses already described an image background, so no
  change there. The UC-10 table row (background element generic, ad
  types listed) needed no change.
- **Scope check** — grep over `context/` confirms no side-by-side
  background is described as web/HTML or video anywhere. R27 (L-shape /
  squeezeback) left untouched: there the full-frame creative IS the ad
  and may still be image / video / web/HTML, since it is the ad itself,
  not a separate background fill.
- **IAB alignment** — unchanged. IAB describes the background only as
  advertiser branding of the region between the two boxes; restricting
  it to a still image is strictly more restrictive and does not
  contradict IAB. No commit.

## 2026-07-10 — Refinement sub-round (the project lead, round 2c): R26.3 decoder arithmetic fixed; side-by-side background restricted to image/HTML (never video), IAB-checked

Two fixes to the side-by-side / double-box device budget in
`context/03-requirements.md` R26, propagated to the use-cases. Working
tree only, not committed.

- **Arithmetic error fixed.** The prior R26 text claimed a side-by-side
  whose ad and/or background is video "requires two decoders". With
  three video elements (primary content + video ad + video background)
  that is three concurrent decoders, not two. The error is now moot
  because of the restriction below, but it drove the rewrite.
- **IAB check on the background type.** Re-read IAB Tech Lab, "Ad Format
  Guidelines for Digital Video and CTV" (public comment, Dec 2025),
  Squeezeback section, p.12. The "Double Box Video + Background" entry
  describes the background only as: *"The advertiser also brands/takes
  over the background between the double boxes of video."* IAB does not
  state or require the background to be a video element; it is described
  as advertiser branding of the region between the two video boxes. IAB
  is effectively silent on the background being a decoder-bearing video.
- **Decision (simplification, the project lead's preferred path).** The
  side-by-side background element is now **always an image or a web/HTML
  surface, never a video**. It never consumes a video decoder. The
  decoder budget is therefore at most **two** concurrent video decoders:
  the primary content plus a video ad. The three-video / three-decoder
  case is removed entirely. This does not contradict IAB (IAB does not
  require a video background) and matches the "Background = branding
  surface" reading.
- **Applied.** `context/03-requirements.md`: R26 body carrier sentence
  (background = image or web/HTML, never video), the device-budget
  "worked cases" paragraph (two cases now: video ad → two decoders +
  image/HTML surface; image/HTML ad → one decoder + surfaces), and R26.3
  conformance criterion (same two-branch arithmetic; the two-video-max
  bound made explicit). `context/04-use-cases.md`: UC-04 layout taxonomy
  bullet and UC-10 scenario intro updated to list the background as
  image/web-HTML only (never video). UC-09 already used the correct
  two-decoder arithmetic (its background is an image), so no change there.
- **R27 unchanged.** The L-shape / squeezeback ad creative (which IS the
  full-frame background) may still be image, video, or web/HTML per R27,
  since there the creative is the ad itself, not a separate branding
  fill. No commit.

## 2026-07-10 — Refinement sub-round (the project lead, round 2b): publisher fallback background removed entirely; background is advertiser-only, black if none

Follow-up to the sub-round below. The project lead simplified further: the
uncovered-region background is **only** the advertiser's creative (IAB
"Double Box Video + Background"). There is **no** publisher / platform
fallback. If the advertiser supplies no background, the uncovered bands
render as **black**. All mention of a publisher-declared fallback
background was removed across `context/`. Applied to the working tree
(not committed).

- **`context/02-actors.md`** — removed the Publisher bullet about
  optionally declaring a fallback background. The Publisher no longer
  declares anything about the side-by-side background; the background is
  the advertiser's. The Publisher bullet list now runs layout templates
  → other slot-level constraints.
- **`context/03-requirements.md` R26** — advertiser-default paragraph
  rewritten: the background element, when present, is the advertiser's
  creative; it is owned by the advertiser, not the Publisher or the
  platform; when the advertiser supplies none, the uncovered region
  renders as black. Deleted the "specification MAY define a platform /
  publisher fallback background" sentences. R26.2 rewritten to two
  branches only: advertiser supplies a background (Player places it) or
  advertiser supplies none (black). R26 stays MAY (the advertiser may or
  may not bring a background).
- **`context/04-use-cases.md` UC-10** — removed the publisher-fallback
  mentions in the scenario intro, Publisher intent, Ad response ("No
  advertiser background → black", no fallback), and D1 "what the user
  sees" (advertiser's background image only). Also swept the two
  residual negative-framing sentences ("the L-box is a different layout,
  not an R26 case") in the scenario intro and closing Note, leaving R27
  to define the L-box positively.
- **Verification** — grep over `context/` confirms no remaining
  publisher / platform fallback-background mention and no "not a(n) R26
  case" negative framing. Remaining "fallback" hits are unrelated
  (legacy standard-break fallback, R20 first-window-wins fallback
  chain). IAB alignment unchanged (advertiser owns the background per
  the Dec 2025 guidelines, verified prior). No commit.

## 2026-07-10 — Refinement sub-round (the project lead, round 2): R26 background simplified to advertiser-default / publisher-fallback-MAY, IAB-aligned; negative "not R26" framing dropped

The project lead's refinement feedback on the uncovered-region background model,
applied to the working tree (not committed). Four points, all reconciled
against the authoritative IAB source.

- **IAB verification (the crux).** Confirmed against IAB Tech Lab, *"Ad
  Format Guidelines for Digital Video and CTV"* (public comment, Dec 2025),
  Squeezeback section, p.12. IAB text, verbatim: *"Double Box Video +
  Background: Each box (content and the ad) will take up 25% of the 1920 x
  1080 screen. The content squeezes back to the center left, and the ad
  squeezes to the center right. The advertiser also brands/takes over the
  background between the double boxes of video."* Also, Squeezeback creative
  note: *"the squeezeback assets are provided in an underlay format... the
  full screen 1920 x 1080 branded advertisement is provided with a cutout
  for the content placement."* Conclusion: in IAB the background is the
  **advertiser's** creative, not the publisher's. IAB is silent on any
  fallback when the advertiser supplies none.
- **R26 → MAY (Punto 2).** `context/03-requirements.md` R26 title and body
  changed from "layouts carry a background element" to "**MAY** carry a
  background element". The background is optional: when none is present the
  uncovered bands render as black. R26.2 rewritten so the Player MUST
  composite primary content + ad, and MUST place a background element only
  when one is present (advertiser default, publisher fallback when the
  advertiser supplies none), black otherwise.
- **Advertiser default, publisher fallback opt-in (Punto 4).** The
  advertiser-default paragraph (mirroring IAB "Double Box Video +
  Background") is retained as the normative default; the platform /
  publisher fallback stays an opt-in MAY that applies only when the
  advertiser supplies no background. This was already largely present in the
  working tree; verified against IAB and kept.
- **Dropped the negative "not R26" framing (Punto 3).** Removed the R26
  paragraph that defined the L-shape by what it is NOT ("a different layout,
  not a case of R26..."). R27 already defines the L-shape / squeezeback
  positively (one full-frame ad creative in the background + shrunk primary
  content on top, no separate third fill element); added a one-line anchor
  to the IAB underlay model. R27's closing contrast sentence against R26 was
  removed in favour of the positive definition.
- **02-actors.md (Punto 1).** The Publisher bullet was simplified: dropped
  the long parenthetical and the L-shape negative clause. It now states the
  Publisher optionally declares a platform / publisher fallback background
  for the side-by-side, with the default background being the advertiser's
  own creative (IAB model), fallback used only when the advertiser supplies
  none so the region does not render black.
- **Consistency.** `context/04-use-cases.md` UC-10 already frames the
  background as advertiser-supplied with an optional publisher fallback
  (R26.2), consistent with the MAY model; no contradiction introduced, left
  as-is per "adjust the minimum necessary". No commit (the project lead refining).

## 2026-05-29 — WG feedback round 2 (the WG chair, Slack thread #wg-industry): L-box modelled as its own layout (R27, not R26) + UC-07 content-dependent fallback + R21 relaxed

A second round of the WG chair's feedback arrived as a **Slack thread**
(`#wg-industry`, 2026-05-29), distinct from the file-based round 1 cross-referenced
on 2026-05-27. Three `context/` changes applied + one point closed; A4 still
pending. Changes applied to the working tree for the project lead to validate before commit.

- **L-box model (U2 / U4).** the WG chair objected to an earlier model that
  treated the L-box as a full-frame ad with a cutout and **no background**: *"I'm
  not sure I totally agree with the L-Box. Yes it can be done with a cutout image
  (with transparency), but it could also be a background image - no transparency.
  It could reasonably be bg image, content on top, ad video or static on side and
  or bottom."* **the project lead closed the debate:** *"Lets agree on this: Lbox is ALWAYS
  a background image/video/web"* + *"so lets not call it background image, is just
  'the image/web/video for the LBOX'"* (the WG chair reacted 👍). The agreed model: the
  L-box (L-shape / squeezeback) is a layout with **one** ad creative — an image,
  video, or web/HTML, a single URL the ADS supplies — that is **always** placed
  **full-frame in the background**, with the shrunk primary content composited on
  top of it. Two on-screen elements (the full-frame ad creative + the shrunk
  primary content); the "L" is the band of the ad creative that stays visible
  around the shrunk content. There is **no separate third filler element** — the
  ad creative is itself the background. The L-box is therefore **its own layout,
  NOT a case of R26**: R26 is specifically the side-by-side / double-box, where
  two boxes leave an uncovered region that a distinct third background element
  fills. The L-box has no such uncovered region. Applied:
  - `context/03-requirements.md` **R26** scoped back to **side-by-side /
    double-box only** — the three-element case (primary content + ad + a third
    background element of variable media filling the uncovered bands). R26.1/.2/.3
    describe the side-by-side. The L-box is **not** an R26 case.
  - `context/03-requirements.md` **new R27** — L-shape / squeezeback as its own
    layout: one full-frame ad creative (image/video/web) + the shrunk primary
    content on top, a presentation option under R5. R27.1/.2/.3 cover the
    two-element composition and the decoder budget (video creative → 2 decoders;
    image/HTML creative → 1 decoder + a surface). Next free number, no
    renumbering of existing requirements.
  - `context/04-use-cases.md` — UC-03 layout taxonomy, UC-04 D3/D4, UC-09 (option
    2 + D2/D3/D4/D5 analysis + "what this demonstrates"), UC-10 (scenario intro +
    final Note: the L-box is a different layout, not the "other R26 case"), and the
    coverage table reconciled to the two-element L-shape model under R27.
  - `context/02-actors.md` — the Publisher sub-bullet now scopes the background
    element to the side-by-side (R26) and notes the L-shape's full-frame ad
    creative is its own background (R27).
  - **UC-09 option 2 modeling:** an **L-shape with an image full-frame ad
    creative** (one decoder for the shrunk primary content + an image surface for
    the full-frame background creative), which preserves the worked-example
    per-class outcomes (D1 → side-by-side, D3 / D4 → L-shape, D2 / D5 → takeover).
    A video full-frame creative would push D3 / D4 off the L-shape.

- **UC-07 content-dependent legacy fallback (U5).** the WG chair: *"It should skip OR use
  standard break depending on content options. If live and real content then skip
  otherwise use will lose content."* UC-07 now documents the legacy-player
  fallback as **content-dependent**: the legacy Player always skips the unknown
  SGAI construct (R1), but what the Publisher authors around it differs — for
  **live** content, skip-and-continue (cannot pause live to splice without losing
  real content); for **non-live / VOD**, the Publisher MAY / SHOULD author a
  **standard linear break** using baseline constructs a legacy Player renders, so
  the legacy Player plays the standard break instead of losing the opportunity.
  Applied to `context/04-use-cases.md` UC-07 (Player decision + What the user sees
  + Notes) and `context/07-backward-compat-checklist.md` §5 (the UC-07 test now
  asserts only the silent skip of the new construct; the surrounding viewer
  experience is the Publisher's content-dependent authoring choice). RFC 2119
  MUST / SHOULD / MAY used.

- **R21 pause-ad partial overlay (U6).** the WG chair: *"i think thats an oversight in
  spec... I have seen partial screen pause ad overlays."* R21 relaxed from
  "Pause-ad forms are fullscreen" (MUST fullscreen, partial not supported) to
  **"Pause-ad forms MAY be fullscreen or a partial overlay"**. R21.1 rewritten to
  permit both surfaces; the R17 priority (pause-ad suspends a coexisting overlay)
  and the R22 single-active-form bound were made the load-bearing guarantee
  instead of the old "fullscreen necessarily covers the overlay" reasoning. R16
  and R17 cross-refs to R21 updated to drop the fullscreen assumption; UC-08
  scenario intro + D1 "What the user sees" note that the pause-ad may be
  fullscreen or partial. No renumbering.

- **UC-02 vs UC-06 closed (U1).** the WG chair reacted "sounds good" to keeping the two
  use cases separate; the round-1 conflict is resolved in favour of the v1
  decision (keep them discrete for the test-generation workflow). No spec change.

- **A4 still pending.** the WG chair did not confirm the ADS + APS split in this thread;
  the lightweight confirmation remains outstanding.

These are `context/` changes → next major build is **v6** (the orchestrator
regenerates the spec + analyses when the operator runs `build-all`). **NOT yet
committed** — pending the project lead's diff review (especially the UC-09 option-2
modeling decision above). Phase governance updated in
`.project/phases/02-wg-feedback-round-1/TASKS.md` (round-2 note).

## 2026-05-27 — use cases: UC-09 (ordered fallback across device classes) + UC-10 (side-by-side three-element R26)

Added two use cases to `context/04-use-cases.md` to make the expected
behaviour explicit for the WG, built on the corrected positional-ordering
(R5/R5.x) + R26 side-by-side model confirmed earlier today.

- **UC-09 — One ad, ordered presentation options, resolved across device
  classes.** A worked example: ONE candidate offering four ordered
  presentation options (document order = preference per R5) — (1) side-by-side
  with a video ad + advertiser background (R26, three elements: two decoders +
  image surface), (2) L-shape / squeezeback with a full-frame image ad (one
  decoder + image surface, ad covers the screen, no background — a layout, not
  R26), (3) image banner overlay, (4) full-screen takeover video as last
  resort. The same ordered list is emitted identically to every viewer and the
  Publisher declares ONE device-agnostic allowed-layout set; the per-class
  layout emerges Player-side (R5.2/R5.6/R5.7). Per-class outcomes: D1 → option 1
  (side-by-side); D2 → option 4 (takeover — owns two decoders but the
  background/image surfaces are non-video, R26.3); D3 → option 2 (L-shape image
  ad); D4 → option 2 (L-shape image ad); D5 → option 4 (takeover — no overlay
  surface). Directly answers the WG chair A3 ("shouldn't the Publisher declare
  layouts per device class?") by showing the ordered fallback already produces
  the correct per-class layout with no device-class matrix held upstream (R5.4).

- **UC-10 — Side-by-side / double-box (three-element layout, R26
  illustration).** The worked illustration of R26 itself: primary content + ad
  + background as three on-screen elements, the advertiser-supplied background
  (R26 default) and the no-advertiser-background fallback (platform MAY,
  R26.2), and the device-class reasoning (video ad → two decoders + image
  surface; image/HTML ad → one decoder + image/HTML surfaces; the background is
  a composition attribute of the layout per R26.1, not a presentation option).
  D2 declines the side-by-side even with two decoders because the background
  image is a non-video surface (R26.3) — the element-type distinction.

Coverage table updated with rows for UC-09 and UC-10. This is a `context/`
change → next major build is **v6** (implied; `build-all` regenerates the spec
and analyses when the operator runs it). Validated by the project lead and **committed
+ pushed** to `main` (2026-05-27). Addresses the WG chair A3 + U2 /
U4 by illustrating the per-device-class layout outcome and the L-shape vs
side-by-side distinction concretely.

## 2026-05-27 — decisions: positional ordered fallback (normative) + advertiser-owned background fill (Option A)

Two design decisions confirmed by the project lead. Both are recorded here as a
decision trace. The `context/` implementation has now been **applied** to the
normative spec (R5 + R5.1/R5.2/R5.5/R5.6/R5.7, new R26 + R26.1-3, UC-01..05
vocabulary alignment, UC-04 D2/D3 + UC-03 L-box rewrites, the `02-actors.md`
APS/Publisher edits, and the `99-glossary.md` ListMPD line + new "Presentation
option" entry) following the project lead's wording review (R5.5 trimmed; R26 in
English; R26 placed in the Presentation section; platform fallback kept as an
opt-in MAY with no normative default). R14 was deliberately left unchanged
(intra-slot sequence axis, distinct from R5's ordered fallback). The changes
were validated by the project lead and **committed + pushed** to `main` (2026-05-27).

**Decision 1 — Ordered fallback is normative and positional.** The
presentation options an ad offers (a form plus its layout) are modelled as an
**ordered list in the resolution document, where document order IS the
preference order** — there is no separate priority / ranking attribute. The
Player evaluates the options in document order, intersects each with device
capability and the Publisher's allowed layouts (per R5.6), and renders the
**first option that passes** (R5.7 still governs skipping to the next
candidate when nothing renders). This makes the ordered-fallback behaviour a
normative MUST rather than emergent behaviour driven by optional hints.

Rationale: today the spec models preference as OPTIONAL "ADS-supplied priority
hints" ("optionally ranked", R5.1 / R5.2 / R5.5) and R5.6 treats allowed
layouts as a SET to intersect. The project lead's decision (verbatim, translated):
*"make the order NOT optional. The order the Player follows is the order of
appearance in the ad resolution document. It is not an attribute or anything —
it is the specific order of the options."* This also resolves the
two-dimensions subtlety in R5.5 (form AND layout "ranked independently"): a
single linear order cannot rank two independent axes, so the model becomes a
single ordered list of discrete **(form + layout) presentation options**. The
"priority hints" / "optionally ranked" / independent-ranking language is
retired in favour of positional order. UC-03 / UC-04 wording aligns
("priority order" → "document order").

**Decision 2 — Background fill is the advertiser's (Option A), mirroring
IAB.** When a non-linear ad layout leaves empty screen area (L-shape /
squeezeback, side-by-side, banner with margins), the background fill is part
of the **advertiser's creative**, NOT neutral publisher filler. This mirrors
the IAB model normatively because our spec delegates the layout vocabulary to
IAB (R10, R12, OOS-1). A new requirement is proposed: for any layout whose
on-device composition leaves regions with no content, a **background image MAY
be defined**; by default it is part of the advertiser's creative (the IAB
underlay model), and the spec MAY specify a platform / publisher fallback only
for the case where the advertiser supplies none. The background is modelled as
an attribute of the slot / layout composition, NOT as one of the alternative
forms. A full-frame HTML form composes its own background and needs no
separate fill.

IAB evidence (the layout vocabulary this spec defers to, cited so the trace is
auditable):
- Document: **IAB Tech Lab — "Ad Format Guidelines for Digital Video and
  CTV"**, version released for public comment Dec 2025. The public-comment
  period closed 2026-01-31; a signaling addendum remains in public comment
  until 2026-06-05.
- URLs:
  - https://iabtechlab.com/standards/ctv-ad-portfolio/
  - https://iabtechlab.com/wp-content/uploads/2025/12/TV-Ad-Format-Guidelines-For-Public-Comment-Dec-2025.pdf
- Quote (p.12, squeezeback): *"the squeezeback assets are provided in an
  underlay format. This means that the full screen 1920 x 1080 branded
  advertisement is provided with a cutout for the content placement."*
- Quote (pp.12-13, "Double Box Video + Background"): *"The advertiser also
  brands/takes over the background between the double boxes of video."*
- Model: the creative is a full-frame (1920x1080) underlay with a cutout where
  the content is composited. Full-frame composition is the creative's
  responsibility, not the player's. IAB defines no notion of neutral publisher
  filler.
- Honest gap: the base variant (no "+ Background") does NOT specify who fills
  the gap when the advertiser does not brand it — IAB is silent there. So our
  spec MAY define a platform / publisher fallback for the "no advertiser
  background" case WITHOUT contradicting IAB.

Open for owner review (carried into the proposal): whether retiring the
"priority hints" language loses any intended capability (the form/layout
independence it allowed); the exact number / placement of the new background
requirement (proposed near R3 / R17 in Presentation, or near R5 in Selection);
and any cross-ref that goes stale (R7, R14, R20 reference "order" / "priority
hints"; R5.5 / R5.6 are the most affected). The 🔧 background-image-below-video
L-box and the UC-04 D2 "CONFUSING" items in phase `02-wg-feedback-round-1`
(see `phases/02-wg-feedback-round-1/wg-chair-feedback-crossref.md`, U2 / U3 /
U4) are addressed by Decision 2 and the UC-04 wording fixes in the same
proposal.

## 2026-05-27 — phase opened: 02-wg-feedback-round-1

Opened phase `02-wg-feedback-round-1` to formally process working-group
feedback round 1 on the SGAI spec, starting with the WG chair's review.
The WG chair returned 3 `context/` files (`02-actors.md`, `04-use-cases.md`,
`03-requirements.md`) marked with inline `//ISSUE` / `//` comments during
the 2026-05-20 industry WG session — 10 feedback pieces total (plus 2 text
renames in `02-actors`).

The phase's primary work product is the cross-reference report
(`phases/02-wg-feedback-round-1/wg-chair-feedback-crossref.md`, English),
which maps the WG chair's feedback — captured against the spec state he received
(commit `c983ff7`, three-actor model) — against the current spec state
(post `fb30314`, four-actor Publisher / ADS / APS / Player). Classification:
4 ✅ already addressed, 3 🔧 change-needed (background-image-below-video
L-box, UC-08 partial pause-ad overlay, UC-04 D2 wording), 3 ❓ open for
discussion (UC-07 legacy-player fallback objection, UC-02 vs UC-06 conflict,
layout-per-device-class).

T-01 (the cross-reference) is `done`; T-02..T-08 (the 3 ❓ decisions, the
3 🔧 edits, and the 1 ✅ follow-up with the WG chair) are `pending` and require
The project lead's input. No change was applied to `context/` — this phase holds the
analysis and audit trail; spec edits land as separate iterations.

Scope: round 1 = the WG chair only. Other reviewers / future passes become
follow-on phases.

## 2026-05-26 — decision: defer spatial caps to IAB CTV per @layout token

ADR 0001 closes the spatial-caps question raised by issue #4
(the external contributor): rather than introduce a new MPD-side dimensional
attribute, the spec defers broadcaster-declared spatial
constraints to the per-layout caps already defined by the IAB
CTV Ad Format Guidelines, inherited by normative reference via
the `@layout` token. `R12.4` lifts this into a normative
requirement in `context/03-requirements.md`. This avoids a new
MPD construct (per R9.2 / R9.3 / R10) and keeps the layout
system anchored on the external IAB spec instead of redefining
caps locally. Captured as ADR
`.project/decisions/0001-defer-to-iab-ctv-for-spatial-caps.md`
and shipped in PR #6 (resolves issue #4). The
"alignment with IAB CTV Ad Standard" open thread in
`PROJECT.md` is closed by this decision.

## 2026-05-16 — refactor: separate ADS responsibility from R18 (API scope)

The bullet about the ADS URL in context/02-actors.md was mixing
two distinct concerns:

- Behavioural responsibility (what the ADS, Broadcaster, and
  Player do at runtime around the URL).
- Spec-scope decision (which parts of the ADS API the
  specification documents and which it leaves opaque).

The responsibility part stays in actors as a shorter bullet
("ADS endpoint as a URL"), and the spec-scope part moves to
context/03-requirements.md as a new R18 "ADS API contract is
not defined by this spec". R18 uses explicit "does NOT define"
wording because it is a scope statement, not an actor obligation
— DP-2 (positive obligations) governs obligations to actors, not
decisions of what the spec itself documents.

R18.1 and R18.2 are positive: they describe what the spec
documents (the Player-visible interface) and who maintains the
bilateral contract outside the spec (the Broadcaster and the ADS
directly).

## 2026-05-16 — R17 pause-ad priority + UC-08 scenario refinement

The project lead approved the proposed pause-ad priority rule:

- R17 added: pause-ad always renders on top of the overlay during
  the pause window. Not Broadcaster-configurable. Player suspends
  overlay rendering during pause, restores it on resume if the
  overlay slot window is still active, and lets the overlay
  terminate naturally when its declared window expires per R4.
  All R17 conformance criteria are written in positive obligation
  style per DP-2.
- UC-08 scenario and per-device behaviour rewritten to align with
  R17 — the overlay continues after resume until its window
  expires, not because the pause-ad ended.

## 2026-05-15 — UC-03/UC-05 restructure: UC-08 nuevo para overlap

Removed the wrongly-placed `#### UC-03.x — Viewer pauses during
overlay` subsection from inside UC-03 (it mixed heading levels —
`####` was already used for device classes — and contained
out-of-scope notes/open questions).

The pause-during-overlay scenario is now formalised as UC-08, a
top-level Use Case dedicated to the overlap between UC-03
(coexisting overlay, no pause involved) and UC-05 (pause-ad
window). UC-08 follows the canonical UC template: Scenario,
Broadcaster intent, ADS response, Per-device behaviour D1..D5.

Coverage table updated with a new row for UC-08.

This keeps UC-03 strictly about overlays without pause involvement,
UC-05 strictly about pause-ads without overlay context, and UC-08
about the composition rule that R14 + R16 enforce when both
opportunities apply at the same instant.

## 2026-05-15 — feedback round: 5 edits to context + build prompt

Five changes from a single feedback round, all touching context/
and the spec build prompt (no output regenerated yet):

1. `context/06-naming-and-namespaces.md` — "Naming consistency
   with baseline DASH" collapsed from two directional rules + two
   worked cases into a single rule: if a component is in essence
   the same as one already in MPEG-DASH 6th edition, reuse the
   baseline construct with all its characteristics (name, default
   values, permitted value domain, units, semantics).
2. `context/02-actors.md` — added "ADS URL is opaque to the spec"
   responsibility on the ADS: the URL syntax, parameter names,
   and ADS-side API contract are not defined here; the Broadcaster
   may encode slot constraints as query parameters, but
   `@maxDuration` on the MPD event remains the Player's
   enforcement target.
3. `context/05-dash-linear-interfaces.md` — added "Resolution
   document timing baseline" subsection making explicit that all
   `<Event @presentationTime>` values in the ADS resolution
   document are relative to slot start, not to wall-clock or to
   the primary content timeline.
4. `context/03-requirements.md` — new R16 "Pause-ad lifecycle
   bound to pause state" (R16.1 dismissal within one rendering
   frame on resume; R16.2 cessation of beacon firing after
   dismissal); and new DP-2 "Obligations are positive" (state the
   positive obligation, do not enumerate prohibitions).
5. `context/04-use-cases.md` — extended UC-03 with a sub-scenario
   "viewer pauses during overlay": overlay suppresses, pause-ad
   fires per UC-05, resume dismisses pause-ad and restores the
   overlay; slot window clock follows the primary content
   timeline.
6. `prompts/build-spec.prompt` — added a style rule mirroring
   DP-2: the spec generated by this prompt MUST state positive
   obligations only; existing "MUST NOT" / "forbidden" lists in
   prior chapters are refactored into positive statements on the
   next build.

The current spec output (v4.2) is unchanged; the next major build
(v5) will pick up these context changes.

## 2026-05-14 — actors layering fix: no forward-references to requirements

`context/02-actors.md` had 2 forward-references to
`context/03-requirements.md` (one in the file's preamble, one in
the new "Tracking schedule authority" bullet for the ADS). Per
the layering principle that requirements ground on actors (R2
anchors on the three-actor model — the dependency arrow points
from requirements to actors, not the reverse), actors must be
self-contained.

Both references were reformulated to express the same content
without naming R-N identifiers or linking to the requirements
file. The substantive content (the ADS's tracking-schedule
authority, the preamble's contextual framing) is preserved.

## 2026-05-11 — Initial iteration of spec and repo

Set up the repo scaffold, drafted the initial spec, and prepared
the build pipeline. Subsequent iterations of the spec / analysis /
norm output will append entries here as work progresses.

## 2026-05-14 — DP-1 expand (DP-1.1 + DP-1.2) + R13 rewrite

Feedback de the project lead:

- DP-1 needed sub-rules. Two new bullets added:
  - DP-1.1 "No future-flexibility placeholders" — closes the bug
    that introduced @maxConcurrent in v4 with a fixed value of 1.
  - DP-1.2 "Single source of truth" — closes the bug of duration
    being declared in svta:RenderableAsset@duration AND in the
    last Event's @presentationTime.
- R13 rewritten — moved from "spec prescribes quartiles" to
  "ADS supplies the tracking schedule, Player executes". Removes
  the hardcoded 25/50/75/100, makes the ADS the authority over
  beacon timing, keeps the DASH baseline callback mechanism as
  the carrier.

## 2026-05-14 — R13.5 removed, ADS tracking authority moved to actors

After back-and-forth feedback on whether R13.5 (the prohibition on
hardcoded tracking fractions) should remain as a specific
requirement or be generalised:

- **R13.5 removed** from context/03-requirements.md. The specific
  prohibition was too narrow for the requirements layer.
- **The generalisation lives in context/02-actors.md** instead, as
  a new responsibility bullet for the ADS: "Tracking schedule
  authority". The actor model already separates mechanism from
  policy by design — codifying that the ADS owns the tracking
  schedule there is the right home, not as a forbidden-fraction
  rule in R13.
- DP-2 ("Mechanism over policy") proposed earlier in the
  conversation is NOT introduced — actors already covers it.

R13 itself remains as rewritten in fda6b5f (ADS-directed
callbacks; no hardcoded quartiles in the spec text). Only R13.5
is removed.

## 2026-07-13 — Phases 03-custom-layout and 04-multiview opened (planning, scaffold only)

Two new phases opened in `planning` to scaffold two **advanced,
optional** extensions of the spec, both driven by the WG chair. Only
the governance scaffold was created — no `context/` edits, nothing
committed. Both phases await the project lead's review before execution.

Transversal framing set by the project lead and encoded in both phases: custom
layout and multiview are **opt-in advanced extensions**, not required
for core conformance; each feature's requirement(s) and use-cases must
live in their own self-contained advanced-extension section, separate
from the core. The two phases are **independent** of each other.

- **`03-custom-layout`** — a new, additional layout type (alongside
  overlay / side-by-side R26 / L-shape R27 / takeover). Reference-viewport
  pixel coordinate model (pixels over percentages, for exact placement);
  N elements with arbitrary position / size / Z-order and permitted
  overlap; one primary-content reference element. Publisher enables the
  layout, ADS/APS declares the positions (R2); degrades via R5 ordered
  fallback + R3 decoder budget. Scaffolded `PHASE.md`, `TASKS.md`,
  `T-01-PLAN.md`, and proposed ADR 0002
  (`0002-custom-layout-viewport-pixel-model.md`). Proposed requirement
  number R29, next free UC number — fixed at execution.

- **`04-multiview`** — 2 up to 4 videos at once in a **fixed** named
  `multiview-*` layout collection, for **alternative content** (another
  feed / angle / match), explicitly **not** an ad experience (conscious
  scope widening beyond ads). Implementation-agnostic between
  multi-decoder and HEVC tiles; R3 extended to express two-or-more
  decoders and the tiles single-decoder path. Default audio = primary
  content, audio selection left open. Live content MUST be possible
  (open point flagged: `<ImportedMPD>` live carriage — T-06). Scaffolded
  `PHASE.md`, `TASKS.md`, `T-01-PLAN.md`, and proposed ADR 0003
  (`0003-multiview-decoder-tiles-agnostic-fixed-layouts.md`). The
  proposed `multiview-*` set (`multiview-dual`, `-pip`,
  `-triple-2-over-1`, `-1-plus-2-sidebar`, `-quad`, `-1-plus-3-sidebar`,
  `-1-plus-3-strip`) was distilled from the WOXCON SCU41 reference image
  (retrieved and viewed directly: 16 hardware presets, up to 4 videos;
  corner / side / strip variants collapsed into named presets), pending
  The project lead's validation against the image. Proposed requirement number
  R30, next free UC number — fixed at execution.

PROJECT.md phases index updated with both phases. ADRs 0002 and 0003
recorded in `status: proposed` (they capture decisions the project lead already
made; they flip to `accepted` when execution is authorised).

## 2026-08-19 — phase opened: 05-wg-feedback-round-2 (SVTA Ads WG call of 2026-08-19)

Opened phase `05-wg-feedback-round-2` to process the feedback from the
**SVTA Advertising WG call of 2026-08-19**. Round 2 is a different shape
from round 1: a live discussion among six participants (the WG chair
chairing, a WG participant, a WG participant,
The project lead / Qualabs, a reviewer from the HLS spec owner, a WG participant / the industry WG;
A WG participant absent), not one reviewer's marked-up files. The WG chair
walked the group through a document he had assembled collecting every
concern raised so far about the non-linear work.

The number reserved in PROJECT.md for this was `03-wg-feedback-round-2`;
03 and 04 were taken by `custom-layout` and `multiview` on 2026-07-13, so
it opened as `05`.

**Source.** The Tactiq transcript, Google Doc
`1E_B_53VRaBm8TwJYKTouFxZvSq2MabkO-1l0NIiIdPA` — the only record, no
separate notes, no recording. The 2026-07-22 call
(`1ENK8wExWLduxv45rw08OfIoAd0KwF2w1pCVp1K4dVys`, where this project was
presented to the WG) was read as background so nothing carried over from
it would be reported as new.

**Phase material**: `phases/05-wg-feedback-round-2/svta-wg-2026-08-19-agreements.md`
(English, matching the rest of `.project/`). It splits the call three
ways — **15 agreements** (A1–A15), **7 open proposals** (O1–O7), and
items mentioned without conclusion — attributes every item to its
proposer, notes who argued against it, timestamps each against the
transcript, and carries a fourth section of **eleven readings the
transcript does not support with confidence**, quoted verbatim and left
unresolved rather than guessed at. The extract is phase material, not
task evidence: it is the *input* to T-01, whose *output* is the tasks.

**The two structural items**, both pointing the opposite way from the
committed spec:

- **A2** — device capability travels **up** the chain: the Player tells
  the APS what it can render, the APS makes a specific ad request, and
  the ADS returns a single presentation that is expected to be rendered.
  The WG chair's position. A WG participant argued for the alternative — the ADS offers
  options and the APS, knowing the device, selects — and the counter to
  it was about ad-delivery practice rather than mechanics: several
  options delivered and only one used breaks tracking and upstream
  expectations. The project lead's written comment was cited around the point, and
  which of the questions on the table it was cited on is not recoverable
  from the transcript (see the entry below). The external
  constraint behind it is **A3**: the IAB pushed back hard on carrying
  alternative ad experiences inside a single VAST response. This
  contradicts R5 (ADS/APS need no device view, R5.4; a candidate MAY carry
  several ordered presentation options, R5.5; the Player renders the first
  it can satisfy, R5.2), the APS's presentation-options responsibility in
  `02-actors.md`, the
  ordered-fallback decision logged on 2026-05-27, and the whole of
  **UC-09**, which exists solely to demonstrate that model. It also
  reaches phases 03 and 04, both of which lean on the R5 ordered
  fallback.
- **A7** — pausing during an ad break does not raise a pause ad; the
  running ad owns that time until completed or abandoned (the WG chair, as
  current practice, with the IAB defining it; the project lead agreed as an
  instance of the one-experience-at-a-time rule and asked that it be
  confirmed with a pause-ads contact). This points against **R17**'s pause-ad
  priority over a running overlay, and touches R16, R21, R25, UC-05 and
  UC-08.

**Other agreements of consequence**: capability detection lives in the
application, not the Player, and is passed through to the manifest / APS
request (A1, closed on silence as acceptance); the ADS
decides the layout (A4); slice/tile single-decoder replacement is
deferred to a future edition but recorded as a breadcrumb, at a WG participant's
request (A5); **one ad experience at a time** as a general rule spanning
families — broader than R22, which bounds simultaneity only within the
non-linear family (A6); viewer-initiated skip of a non-linear form must
be supported, possibly timer-gated, with dismissal read as an
engagement signal per the HLS spec reviewer — a construct absent from the spec, where
"dismiss" only ever means the Player dismissing on resume (A8); SSAI is
not mixed with SGAI in one break (A11); SIMID stays out (A12); and on
the HLS side a non-linear interstitial class in an SVTA-owned namespace,
`com.svta.*` and not `com.apple.*` at the HLS spec reviewer's request (A13).

**The principal open proposal is O1**: a placement-type declaration in
the MPD — `replace` / `insert` / `concurrent` / `concurrent-static` — as
a declarable permitted set, with the break **skipped, with tracking**,
when a device satisfies none of the declared types (**O2**). The
combinations carry the intent: `concurrent` only for content that must
not be interrupted; `concurrent` or `insert` so VOD never loses content;
`concurrent` or `replace` so an incapable device gets a standard linear
break; `concurrent` or `concurrent-static` for an L-box with an image
when two video decoders are unavailable. **O3** is agreed as a real
requirement but unresolved in mechanism: mixed ad types inside one break
(concurrent, concurrent, linear, concurrent — the project lead confirmed he saw
it in the FIFA World Cup water break), where nobody could yet say how
the linear member is known to be a replace or an insert; three candidate
answers were floated and none chosen. **O4** (what the APS must receive
from the Player) collides with R18, which declares the ADS/APS APIs out
of scope. **O5** is the one item where this project has something to
contribute rather than absorb: pause ads have no manifest-level
definition on the SVTA side yet, while our spec already models a
Publisher-declared pause window.

**Tasks**: `T-01` compares the three `context/` source-of-truth files
against the extract and **emits one task per proposed change** — it is a
task that generates tasks, written that way deliberately so the changes
can be iterated one at a time between the project lead and the agent, each with
its own status and its own close. `T-02` settles the eleven open
readings with the WG chair, the deadline first (§4.1, "buy the RENS meeting" —
probably the Rennes MPEG meeting, but the date is what matters).
`T-03` onward do not exist by design: they are T-01's output.
**19 candidate change items** were identified across A1–A15 and O1–O7;
T-01 fixes the final count, since some will merge (A3 and A4 into A2)
and some may split.

Neither task has run. `context/` is untouched — the phase plans the spec
change, it does not make it. PROJECT.md phases index updated.

## 2026-08-19 — phase 05: T-03 added to verify the four claimed spec contradictions

The project lead questioned the most consequential claim in the agreements
extract — that A2 contradicts R5 — and asked for a task to establish it
rather than assume it, not being convinced the contradiction was real.
Added `T-03` to phase `05-wg-feedback-round-2`.

**Why the doubt is well founded.** The claim travelled through two
layers of interpretation: the automatic transcript, then a reading of
it. And the extract itself leaves **eleven readings unresolved**, of
which **three land directly on A2's mechanics** — §4.8 (whether the
placement-type list is ordered and whether order expresses preference),
§4.9 (where in the MPD the declaration lives, a sentence the WG chair breaks
off mid-way), and §4.7 (whether `concurrent-static` is a presentation
element or only a placement-type token). If order expresses preference,
the distance between A2 and R5 narrows sharply. The doubt is not generic
scepticism: identified ambiguities fall exactly on the point in question.

**How T-03 is written.** The verification runs against the **primary
sources**, not against the extract — the extract is the artifact under
test, so re-reading it proves nothing. Required inputs: the transcript
itself (Google Doc `1E_B_53VRaBm8TwJYKTouFxZvSq2MabkO-1l0NIiIdPA`, with
the export command, since it is not in the repo), with every supporting
quote read **in its surrounding turns** rather than isolated; the literal
text of R5 + R5.1–R5.7, R17 + R17.1–R17.4, R22 + R22.1, R16 / R21 / R25,
and DP-1..DP-3; the Ad Presentation Server section and Boundary Summary
of `02-actors.md`; UC-09, plus UC-05 and UC-08; and the ordered-fallback
decision record — which is a **`LOG.md` entry dated 2026-05-27, not an
ADR**, read for its rationale (the spec previously modelled preference as
*optional* priority hints, and the decision made document order
normative) and not only its outcome.

**Three verdicts per pair, all valid**: `contradiction`, `compatible`,
`indeterminate`. The task is explicitly forbidden from forcing one — if
the honest answer is that the WG chair has to say what he meant, that is the
result, and it produces a concrete question for the WG instead of a
change to the spec. `indeterminate` is expected on several pairs; that is
what the eleven open readings imply.

Four pairs, with candidate hypotheses named as hypotheses rather than
findings:

- **A2 vs R5** — the *layer* question (R5 governs the resolution
  document APS→Player, A2 the ad request Player→APS→ADS: different legs
  may both hold), the *cardinality* question (R5.5 says a candidate
  **MAY** carry multiple options — is a single-option candidate already
  conformant?), and the *R5.4* question (whether "neither ADS nor APS
  MUST be required to maintain a device-class matrix" **forbids** the APS
  from knowing the device or merely declines to mandate it — the two
  readings give opposite verdicts).
- **A6 vs R22** — contradiction or *gap*: R22 bounds simultaneity within
  the non-linear family, A6 across families, and silence is not
  contradiction. R17 already legislates one cross-family case, so the
  spec is not wholly silent on the axis.
- **A7 vs R17** — whether "an overlay is active" and "an ad break is
  running" denote the same state in this model. If not, the two rules
  may never meet.
- **A8 vs the Player-dismiss vocabulary** — absence rather than
  conflict: a viewer-initiated skip looks unaddressed, not forbidden,
  which makes it an addition and not a contradiction.

**The dependency is written into both tasks.** T-03 questions the
premise T-01 rests on: if A2 does not contradict R5, a large part of the
19 candidate items changes shape or disappears. T-01 may not emit any
task deriving from A2, A6, A7 or A8 before T-03 has ruled on that pair,
and its definition of done now checks that. **Execution order is not
numbering order** — T-03 takes the next free id per the repo convention
(no renumbering of what exists) but runs first; that is stated in the
TASKS.md preamble and in both blocks. `T-04` onward remain T-01's output.

T-03 also has to **write any correction back into the extract**,
including the "Consequence for our spec" note on an affected item:
leaving a disproved claim in the phase material would corrupt the audit
trail for everything downstream.

Not executed. `context/` untouched. PHASE.md context and risks updated
(new risk: the extract's own conflict claims being wrong, mitigated by
T-03); PROJECT.md phase entry updated.

## 2026-08-19 — phase 05: the project lead's WG-doc comment lands as evidence; A2 claim corrected; T-04 opened

The project lead supplied the comment of his that was cited during the call, from
the WG document itself. It changed two things and produced one new
task.

**The extract's A2 carried a misreading of the comment, now corrected.**
The extract had summarised the comment as agreeing that the device should
not choose and that the request should send only one option. The comment
says close to the opposite:

> "In my opinion at spec level we should should let devices to choose ->
> main reason: it's the most flexible design because if you don't want
> devices to choose, the APS should send only one option (this is just an
> implementation decision). In my point of view: - spec must be the most
> flexible - the URL to the APS is not under this spec (you could send a
> queryparam with capabilities in your implementation if you like) -
> implementations may send only 1 options if they don't want the device
> to choose"

It defends letting the device choose **at spec level**, and calls "the
APS sends one option" an **implementation** decision. The error was in
this extract: the conditional ("if you don't want devices to choose…")
and the "this is just an implementation decision" qualifier were
compressed away, which inverted the sense. A2's body now reproduces the
comment verbatim, points at the stretch of the call where it was cited
[10:08, 10:49] — where the transcript breaks down at exactly the
conditionals that carry the sense — and flags the point as **contested**.
Two questions sit next to each other there: where capability *detection*
happens, which is **A1** and which the project lead did agree to, and who
*chooses* the presentation, which is A2. So the passage can be read as
bearing on either. Establishing which of the two the room was on is
handed to T-03.

The same section of the doc also documents what sits behind **A1**: the
"Capabilities detection" question, its device-level and APS-lookup
branches, and the doc's own privacy objection to the latter. Its comment
thread of 2026-08-17 asks for help verifying whether the
decoder-detection APIs exist, and names the supplemental material
referenced in the call — a tab titled *"Concurrent Media Decode
Capability Detection for SGAI Non-Linear Ad Experiences"*. A1 now records
that the material is offered for verification rather than as settled.
Both facts are in the extract.

**The intent behind R5 is settled by its author, so T-03 narrows.**
The project lead confirmed R5 was written as a **superset**: the APS may send
ordered options; the device may send capabilities **if it has them, and
that is optional**; an implementation may send a single option, in which
case control sits with the APS, and if it sends them all, control sits
with the device: the spec is flexible, the implementation may vary. Under
that reading the A2 shape is **an implementation R5 already permits**,
not a contradiction of it. T-03 no longer has to reconstruct
what R5 means — that is given — only **whether the text says it**, since
a WG reader has nothing but the words. Its expected outcome for A2 is now
the fourth verdict, `spec-does-not-express-its-intent`, and every verdict
must be labelled **design** or **drafting**.

**T-04 opened: make R5's flexibility explicit in `context/`.** A
**drafting** task, explicitly not a design one — it changes what the spec
says, not what it allows, and is constrained so that nothing conformant
becomes non-conformant or vice versa. It must also decide two judgement
calls rather than assume them:

- **R18.** The comment's *"the URL to the APS is not under this spec"*
  overlaps R18, which already declares the ADS / APS API contracts out of
  scope. The task decides whether R18 already carries this adequately and
  only needs to be findable from R5, or whether R5 must state it too.
- **UC-09.** It demonstrates **only one of the two permitted
  implementations** — the APS returning everything and the device
  choosing, worked across D1..D5. A reader who studies the use cases sees
  one path and concludes it is *the* path, which is a plausible
  explanation of how the text came to be read as prescriptive. The task
  evaluates whether a companion use case, or a variant inside UC-09,
  should show the single-option / APS-decides route reaching the same
  screen outcome — weighed against its cost (UC numbering, coverage
  matrix, derived `context-analysis/` artefacts). It records the decision
  either way; clarified wording alone may suffice.

T-04 is **deliberately independent of T-03**: the intent is already
confirmed, so the clarification is justified whatever verdict T-03
reaches. The dependency runs the other way — if T-04 lands, **several of
T-01's 19 candidate items stop being design changes and collapse into
this one drafting problem**, and T-01 must check T-04's outcome and
report which candidates it absorbed. T-01's classification now carries a
**design vs drafting** axis for the same reason. `T-05` onward remain
T-01's output.

New risk recorded in PHASE.md: a drafting task on a normative
requirement is exactly where a "clarification" can quietly become a
semantic change; T-04 is instructed to stop and report if that happens,
because it would mean the intent and the current design genuinely differ.

Nothing executed. `context/` still byte-identical — T-04 will be the
first task to touch it, and only its wording.

## 2026-08-19 — phase 05: T-05 opened (state that an APS may return one option); T-04 scoped back

The project lead asked for a task to put the permission into `context/` in so many
words, and in doing so answered the question T-04 had left open:

> Add a task for a requirement, a clarification, or something in
> `context/` that says an APS may return one option. Perhaps a use case
> explaining that the APS wants to offer only one option.

**T-05 opened**, and **T-04 scoped back** so the two do not overlap. The
split is written into both blocks and into the TASKS.md preamble:

- **T-04 fixes what is there.** It audits R5 and the APS section of
  `02-actors.md` and clarifies the existing wording where it fails to
  convey the permissiveness. It is subtractive of ambiguity and **adds no
  artefact** — no new requirement, no new use case. Its definition of done
  now says so explicitly, and an audit finding that something is
  *missing* rather than *unclear* is handed to T-05 instead of growing
  T-04's scope. The UC-09 observation moved out of T-04 entirely.
- **T-05 adds what is missing.** An explicit statement that an APS may
  return exactly one presentation option, with the choice then sitting at
  the APS, and/or the use case that demonstrates it.

**The form is T-05's to decide, with an argument**: a clarification inside
R5, a new requirement, or a use case — not mutually exclusive. The
criterion recorded for it: **a requirement says what is permitted, a use
case shows why someone would want it**, and the project lead's framing — an APS
that *wants* to offer only one option — is a **motivation**, not a rule.
His message
**leans toward the use case**, and that is registered as the **preference
of the spec's owner** — the leading option, not one of two equals. It
remains a preference and not an instruction: if the analysis lands
elsewhere the task must raise it with him rather than deciding silently.

**The pair, and the failure mode it carries.** If the use case lands, it
pairs with **UC-09** — UC-09 shows the device choosing from an ordered
list, the new one shows the APS deciding and sending one. Together they
teach that the spec is a **superset** far better than an adjective in a
requirement could, which is what justifies the cost. But two use cases
can be read as **two modes of the spec** rather than two implementations
of one rule, and that would deepen the misunderstanding instead of
undoing it, since there is no mode to declare. T-05 must therefore edit
**both** cases (UC-09 included, in scope) to state that they exercise
**R5 differently**, that the difference lives in the implementation and
not in the spec, and that **neither is canonical** — and is forbidden
from introducing any name, label, flag or attribute that could be read as
selecting between them, per DP-1.1.

**Two costs written into scope rather than left to be discovered:**

- **The derived artefacts.** A new use case touches the *"Total UC
  count"* line and both matrices in `context-analysis/uc-coverage-matrix.md`
  (which enumerate UC-01..UC-12 explicitly),
  `context-analysis/dash-gap-analysis.md`, and the UC cross-references in
  `context/03-requirements.md`, `05-dash-linear-interfaces.md` and
  `07-backward-compat-checklist.md`. The matrix is regenerable via
  `prompts/1-pre-spec/build-uc-coverage-matrix.prompt`, so regenerate
  rather than hand-patch.
- **A live numbering collision.** The highest landed requirement is
  **R28**, but phase `03-custom-layout` has proposed **R29** and
  `04-multiview` **R30**, and both also claim "next free UC number" —
  neither having executed. T-05 must read both phases before taking a
  number and **raise a collision rather than quietly taking it**.

Same hard limit as T-04: this clarifies and exemplifies, it does **not**
change what the spec permits, and if writing it surfaces that a semantic
change is needed the task **stops and reports**. Also independent of T-03
for the same reason — the intent is already confirmed by R5's author.
The relation to T-01 again runs the other way: T-05 is a **second route**
by which several of the 19 candidates stop being design changes, and T-01
must check its outcome and report which candidates it absorbed.

`T-06` onward remain T-01's output; the phase backlog is five. Two new
risks recorded in PHASE.md: the two-modes misreading, and the numbering
collision. Nothing executed; `context/` still byte-identical.

## 2026-09-15 — phase 05: where the thread stands after two work streams

Written so the next person does not reconstruct this from commits. The
previous entry ends with *"Nothing executed; `context/` still
byte-identical"* — that stopped being true on 2026-09-14 and is
stale; this entry supersedes it as the statement of current state.

### What landed, in two streams

**Stream 1 — the WG feedback round (2026-08-19 call).** Nine commits on
2026-09-14 closed T-06..T-13 (listed with their commits in the phase's
`TASKS.md`): the numbering rule, R29 and its binding to R3, R5 read as
the superset it always was, the APS's permission to omit options,
OOS-5 / OOS-6, R30 with ADR 0005, and the `<Error>` row. On 2026-09-15
the phase's `context-change-recommendations.md` stopped claiming
nothing had been applied (`ed862e4`), and the empty-vs-failed
frontier was closed: `200` strict, an empty resolution is an answer
and not a server failure (`5de5c4d`).

**Stream 2 — the use-case review the project lead asked for.** The question was
whether the requirements are exercised by the use cases, because that
is what makes the spec testable. Six findings came out; four are
closed and two dissolved on inspection.

- **UC-13** — one ad, Player-declared capabilities, the APS resolving
  to a single option, paired with UC-09 so neither reads as canonical
  (`507c214`). Its D4 row is the structural part: a Player that
  declares nothing leaves the APS unable to narrow, so the same APS
  emits UC-09's document.
- **The APS's document is the reference point** (`242590b`): R5.1,
  R5.5, R7 (title, gist, prose, R7.1) and the section intro stopped
  obliging anyone against the ADS's decision document, which R18
  declares out of scope. Plus R29.7 (an absent parameter means
  *undetermined*, and what an APS does with that is its own business
  decision), UC-12's three paths, and the two sites in
  `05-dash-linear-interfaces.md` that presented an empty response and
  an HTTP error as interchangeable.
- **R23** became a document requirement (`f7d19dd`) instead of a pair
  of permissions no implementation could fail.
- **R13** (`b997663`) and **R28** (applied, pending commit at the time
  of writing) split the same way: the checkable obligation is written
  against the resolution document, and the fidelity of what the APS
  did with the ADS's material is declared part of the bilateral
  contract R18 already puts out of scope, with the ADS named as the
  party in a position to enforce it.

**Result: zero obligations in `context/` that cannot be audited from
the Player-visible interface.** The number comes from two sweeps with
working controls — one over each conformance criterion, one over each
sentence including requirement prose — not from an expectation. A
line-based sweep is not sufficient here and produced a wrong count
twice: these files wrap at ~72 columns, so a subject and its `MUST`
routinely sit on different lines.

**Two findings dissolved rather than closing.** An extension of UC-01
for R30 would have documented a distinction it cannot show, because in
a single-window scenario an empty resolution and a failed one produce
the same playback; the distinction is observable only where a fallback
window exists, which is UC-12. And the reporting of an unfilled
opportunity needs no tracking carrier: R6 and R13 are both anchored to
an ad that exists, and the distinction R30 promises is carried by the
shape of the response.

### What waits on third parties — not blocked on us

- **The WG chair**: A6 (does "one ad experience at a time"
  contemplate a Publisher-declared hybrid break?), plus the four
  structural questions handed over for the sync before the 21st.
  A6 decides UC-04's fate and R22's wording.
- **A pause-ads contact, via the WG chair**: A7 (does the "running ad owns the pause"
  practice hold?). Decides R17's inversion and UC-08.
- **The Working Group**: A8's slot question — does a viewer dismissal
  end the slot or fall through to the next form under R14 — sent as
  issue 7 on the public repo. The A8 requirement does not land until
  it is answered, and no number is held for it.

**UC-04 and UC-08 are not to be edited** while A6 and A7 are open.

### Pending, depending on nobody

**Regenerating the spec.** `output/v6.1-sgai-spec.md` is from
2026-05-28 and `context/` has moved a great deal since. It is a
**major (v7)**: `context/` changed, which the decision table in
`CLAUDE.md` sends to `build-all`, not to `refine-spec`. Measured, not
estimated:

- **Every one of the nine steps runs; nothing skips.** All generated
  artefacts predate the newest `context/` mtime, the v7 sidecars do
  not exist, and Step 5 (`analyze-iab-ad-templates`) never skips by
  contract.
- **~30–40 minutes of compute**, calibrated on the v5 run of
  2026-05-20, which is the only clean sample — the v6 run has a
  3½-hour idle gap inside it. Roughly 420k input tokens and 70k
  output across the nine steps.
- **Auto-refine: leave it on with `MAX_REFINEMENTS=1`.** The six
  comparison artefacts on disk show the first refinement of a major
  moving four to seven issue categories and the third and fourth
  moving one cosmetic flag each, while the verdict stayed `ON TRACK`
  throughout — so the `STALLED` break never fires on the tail and the
  cap is the only real stop. The default of 5 buys one iteration's
  value for four iterations' cost.
- **`v6.1` has no `comparison.md`** and is the only minor in the
  project without one. It does not need to be produced: it answers
  whether to keep refining or escalate to a major, and `context/`
  having changed already forces the major.

This was deliberately deferred: the use cases had to close first, so
that the regenerated spec would not contain parts nothing can test.

### Recorded, and not work

- **`context/05-dash-linear-interfaces.md` carries no explicit
  informative flag.** This is **not** a defect. R11.3 already requires
  VAST references to sit in an annex or a non-normative note flagged
  as illustrative, and the build already executes that: v6.1 §6.6 is
  titled *"APS internal: decision document → resolution document
  (non-normative)"* and states the conversion *"is not bound by this
  specification"*. The three findings previously open against that
  file — the `<Ad>` wrapper row, the "central responsibility of the
  APS" heading, and the absence of an informative marking — were
  artefacts of reading `context/` as if it were the generated spec,
  and all three dissolve in the output. **They are closed.** A single
  sentence in the file's opening would remove the inference for a
  human reading the source; it changes nothing about the build, and
  the round-1 WG review touched `02`, `03`, `04` and `07` but not
  `05`.
- **A method rule is in force**, approved on 2026-09-15 and living in
  `knowledge/reglas-para-workers.md` in the parent repo: a zero is not
  a result until the same search has been shown to find something
  known to be present. It earned its place repeatedly in this session.
  Its companion — that an idea is swept for across every file rather
  than by the phrase in the file that was edited — is recorded in
  `context-change-recommendations.md` and was **not** approved as a
  rule.
- **The phase-shape proposal is NOT in force.** The suggestion that a
  list of tasks buys nothing when the decider is present, recorded at
  the end of `context-change-recommendations.md`, remains a proposal
  The project lead has not adopted. It is marked as such there.

### Where the texts are

The two proposal documents in this phase folder carry the reasoning
behind the edits, including what was deliberately not done:
`uc-13-proposal.md` and `aps-truth-and-undetermined-proposal.md`.

## 2026-09-15 — v7 build attempt: halted before Step 6, and what it exposed

The first attempt to regenerate the spec since 2026-05-28. It did not
produce a spec, and the reason is worth more than the spec would have
been.

### What ran

`build-all` was invoked at 19:24 with the defaults the project lead asked for
(`BUILD_ALL_AUTO_REFINE=true`, `MAX_REFINEMENTS=5`). Stage 1 completed
in 16m 37s — all five artefacts regenerated, none skipped, each
grounding line correct (`notebooklm` for the gap analysis,
`iab-live-link` for the IAB catalogue, `spec-only` for the other
three). They are committed, and the commit records which `context/`
state they were built against.

### Why it stopped

The orchestrator halted **before** Step 6 rather than generating a spec
it knew would be wrong. Its report is preserved verbatim at
[`phases/05-wg-feedback-round-2/v7-build-halt-report-2026-09-15.md`](phases/05-wg-feedback-round-2/v7-build-halt-report-2026-09-15.md).

The finding: **MPEG-DASH 6th spells the same attributes two ways in two
clauses.** The prose (§5.16.4 / §5.16.5) says `@url` and `@clip`; the
normative XML schema (§5.16.6) says `uri` and `clipDuration`. An
instance document validates against the schema, so every XML example in
`context/05-dash-linear-interfaces.md` would be schema-invalid. And
`clipDuration` is `xs:boolean` — our example writes `clipDuration="30000"`,
which is invalid under either spelling.

Halting was the right call: baking invalid XML into a ~160 KB spec and
then refining on it up to five times does not self-correct, because the
refine loop cannot reach back into `context/`.

**What was verified locally, independent of any retrieval**: the file
contradicts itself — `url=` on lines 195 and 205, `uri=` on 289 and 294;
the ten `@url` prose references; and `earliestResolutionTimeOffset`
carrying three incompatible unit conventions (`0`, `15`, `60000`).
These stand whichever spelling turns out to be correct.

**What was NOT verified**: that the schema says `uri` and that
`clipDuration` is boolean. That rests on this build's NotebookLM
retrieval, and this project already records that retrievals have
disagreed with each other about this very document's clause numbering.
**The blocking question is therefore whether the ISO PDF is available**
— it is the only thing that settles spelling and type.

### The pattern the build exposed

Three prompts were found describing a repo that no longer exists:
stale requirement ranges (`R1..R7`, `R1..R10`, `R1..R13` against a set
that reaches R30), the retired **Broadcaster** actor, and — in
`build-spec.prompt`, the generator itself — **no mention of the APS at
all**, the actor that owns most of the obligations landed this week.

In every case the output came out correct anyway, because the worker
reading the prompt noticed and compensated. That is the finding: a
prompt whose output is correct because its reader corrects it is not
working, it is getting lucky, and the next reader has no obligation to
notice. Four commits fixed them, by replacing hard-coded literals with
references to the source of truth — a literal goes stale silently, a
reference does not.

One instance of the same family is **left open deliberately**:
`build-spec.prompt` asks each use-case annex for "the full ListMPD",
but `ListMPD` is only one of the forms a resolution document takes
(R18.1: "`ListMPD` or single-period alternative MPD"), and the glossary
scopes it to the **linear** flow. Counting the v6.1 annexes shows the
worker compensated correctly — linear annexes carry `ListMPD`,
non-linear ones carry `OverlayList`, and nothing wrong was published.
Naming an artefact that takes two shapes is a design decision, not a
correction, so it waits for the batch.

### Where this leaves the work

Blocked on decisions, in the order they block:

1. **The ISO PDF of DASH 6th** — settles spelling and type. Blocks the
   build.
2. **R28.1** — corrected text approved, applied after the batch closes.
3. **How `build-spec` should name the resolution document.**
4. **The IAB citations** at `03-requirements.md:745, 802, 374` —
   a December 2025 draft cited where the Final Release of May 2026
   applies, and a private Google Doc where R12.1 wants the public URL.
5. **Two load-bearing obligations that live outside the R-set** — the
   strip-foreign-namespace validation rule and the backward-compat
   checklist. Recorded as a design question, not a fix.

Nothing was pushed. `context/` was frozen throughout the attempt and is
unchanged: the fixes above are all in `prompts/`, so Stage 1 stays fresh
and the next build starts at Step 6.

### A note on instruments

Four separate measuring instruments returned confident, readable, wrong
answers during this session: a `zsh` glob that aborted the whole command
because one pattern matched nothing; `fuser -m`, which answers for the
mount point rather than the directory asked about; `pgrep -f`, which
matched the very shell running the query; and line-based `grep` for
obligations, in files that wrap at 72 columns, which cannot see a
subject and its `MUST` on different lines. That last one produced a
wrong count twice in one evening.

None of the four failed loudly. Each returned a number that could be
read and believed. The only thing that caught all four was asking the
instrument something whose answer was already known, and disbelieving it
until it got that right.

## 2026-09-15 (later) — the DASH 6th question settled against the PDF, and what the retrieval got wrong

Supersedes the "note on instruments" that closes the previous entry: that
note stops at four instrument failures, and the sharpest two appeared
after it was written.

### The block is gone, and it was never the PDF

The previous entry records the blocking question as *"whether the ISO PDF
is available"*. It was, and had been since 2026-09-03:
the primary copy of **ISO/IEC 23009-1:2026, Sixth edition, 2026-07**.
Extracted with `pdftotext -layout`: 24 022 lines.

That block was declared by repeating a finding written earlier in the
phase (*"not correctable without reading the PDF"*) **without testing
whether it still held**. A "cannot be done" carried forward from an old
note is not evidence.

### Read before believing this file's predecessor

[`phases/05-wg-feedback-round-2/v7-build-halt-report-2026-09-15.md`](phases/05-wg-feedback-round-2/v7-build-halt-report-2026-09-15.md)
is committed **verbatim and stays that way** — its value is being exactly
what the build said. It contains this claim:

> "`clipDuration` is `xs:boolean`, default `true`"

**The attribute `clipDuration` does not exist in the standard.** Zero
occurrences in 24 022 lines (control: `executeOnce`, 9 occurrences, so
the search works). The real attribute is `clip`.

The type and the default in that sentence are correct — **they are
`clip`'s**. The *name* came from our own `context/`, and the retrieval
returned it with the standard's authority wrapped around it. Anyone
opening that report must read this paragraph first.

### What the schema says (verified against the PDF, line numbers in the extracted text)

```
12040:  <xs:attribute name="uri" type="xs:anyURI" use="required"/>
12041:  <xs:attribute name="earliestResolutionTimeOffset" type="xs:unsignedLong"/>
12056:  <xs:attribute name="clip" type="xs:boolean" default="true"/>

 2746:  <xs:complexType name="ImportedMpdType">
 2747:    <xs:simpleContent>
 2748:      <xs:extension base="xs:anyURI">
 2749:        <xs:attribute name="earliestResolutionTimeOffset" type="xs:double" default="60.0"/>
```

The standard's own examples: `<ReplacePresentation uri="…">` (19784,
20683) and `<ImportedMPD earliestResolutionTimeOffset="0">ad0.mpd</ImportedMPD>`
(20744).

### The fix, and the item that must not be touched

| # | Where | Today | Correct |
|---|---|---|---|
| 1 | `context/05:195`, `05:205` | `url=` | **`uri=`** — attribute, `use="required"` |
| 2 | `context/05:209` | `clipDuration="30000"` | **`clip="true"`**, or omitted (default is `true`) |
| 3 | `context/05:289`, `05:294` | `<ImportedMPD uri="x.mpd" …/>` | **`<ImportedMPD …>x.mpd</ImportedMPD>`** — the URI is the element content |
| 4 | the four `earliestResolutionTimeOffset` values | `0`, `60000`, `0`, `15` | **not touched — all four are valid** |

Plus the ten `@url` prose references, now a clean rename to `@uri`, and
`05:246`, which describes `clip` as if it measured a duration.

**Item 4 is the one a hurried fix breaks.** The four values were reported
during this session as "three incompatible unit conventions", and they
are not: the event attribute is `xs:unsignedLong` in `EventStream@timescale`
units, and the `ImportedMPD` attribute is `xs:double` in seconds. Our `0`
and `60000` sit on event lines; our `0` and `15` sit on `ImportedMPD`
lines. Unifying them would have broken correct values by a factor of a
thousand, and the file would have looked tidier afterwards.

### Instrument failures, completed — and they are two families

The previous entry lists four: the `zsh` glob that aborted a whole
command over one non-matching pattern; `fuser -m`, answering for the
mount point; `pgrep -f`, matching the shell that ran the query; and
line-based `grep` for obligations in files wrapped at 72 columns. Four
more belong with them:

- **An identifier that exists in one namespace and not another.** The
  `NOTEBOOK_ID` in `.env.agent` is a NotebookLM URL id; the skill keys
  its library by slug. The error reads `Notebook not found`, which sounds
  like "it does not exist" and means "you are asking by the wrong name".
- **A retrieval that returned our own input.** The `clipDuration` case
  above.
- **A deduction carried with the confidence of a verification.** The
  unit-convention claim was reported under the heading "verified
  locally, independent of any retrieval", and relayed onward under the
  same heading. The *text* had been verified and was quoted correctly;
  the *conclusion* drawn from it — that one of the values must be wrong
  — had not been, and was false. Both the author and the relayer made
  the same move.
- **A cleanup-rule validator that exited successfully with the rule
  broken**, the warning present in its output text but not in its exit
  code. Reported in this session by the coordinating agent; the instance
  was not reproduced here.

**The two families do not share a defence.** In the first six the
instrument answered a different question than the one asked — wider,
narrower, or in another namespace — and a control catches every one of
them: ask it something whose answer is already known, and disbelieve it
until it gets that right. In the last two **the instrument was healthy**.
The error lived in the centimetre between the datum and the conclusion,
or in the datum we supplied ourselves. There is no apparatus to
interrogate, so no control exists. Those two are caught only against the
primary source.

### Still open, and it decides whether the next build is worth running

NotebookLM is blocked: a modal dialog intercepts the submit click, and
the browser session is 123 days old. The notebook answered at 19:40 —
`dash-gap-analysis.md` carries `[GROUNDED_BY=notebooklm]` and twelve
citations to the standard — so this appeared afterwards.

**Its failure mode is the dangerous one: it does not fail.** Steps 1 and
8 degrade to `spec-only`, the build completes, the DASH conformance audit
is performed blind, and the only notice is one line in a file that this
project has now measured as unopened for three and a half months. Before
the next build, either it is unblocked or running without grounding is
chosen deliberately.

## 2026-09-15 (last) — the retrieval did not invent a name, it invented an explanation

Extends the previous entry, which covers only the smaller half. The
`clipDuration` case recorded there is a false *name*. What follows is a
false *explanation*, and the two are not the same kind of failure.

### The claim that was almost written into `context/`

`v7-build-halt-report-2026-09-15.md` opens with this as its central
thesis:

> "MPEG-DASH 6th edition spells these attributes two different ways in
> two different clauses, and never acknowledges the mismatch."

It presents a two-column table — prose `@url` / `@clip` against schema
`uri` / `clipDuration` — cites the clauses, and argues that the schema
wins because instance documents validate against it. From that followed
a planned footnote in `context/`, explaining to readers why this
specification picks `@uri`, and a candidate defect report to the SVTA
working group.

**Counted against the PDF, 24 022 lines:**

```
@url            0 occurrences
@uri            8
@clipDuration   0
@clip           8
```

Control: `@maxDuration` 5, `name="uri"` 1 — the search finds what is
there. The standard's own semantics tables read `@uri  M  specifies the
URI (typically, an HTTP URL) of the…` and `@clip  OD  specifies whether
the maximum duration of the…`, and its running text reads "fetched from
the URL specified in `AlternativeMPDEventType@uri`" and "Else if
`ReplacePresentation@clip` is 'false'".

**Prose and schema agree. There is no mismatch. Both names were ours.**

### Why this is worse than a wrong datum

A wrong name is caught by looking the name up. This was a complete,
coherent account: a table, clause citations, an argument about which
spelling governs, and an actionable conclusion. Every part of it had the
shape of something verified.

And it ran in the direction that favoured us. Two errors of ours stopped
being ours and became a defect in an ISO standard — with a bonus, that
we now had something to contribute to the working group. Nothing about
it invited suspicion, because nothing about it was uncomfortable.

**It nearly held.** The coordinating agent relayed it to the project lead as fact
twice, approved the footnote, and described it as "the real contribution
to the WG". The only reason it did not reach `context/` is that the
executing agent counted the occurrences before writing a note that had
already been approved.

Recording that with both roles named is the point. "It was caught in
time" teaches nothing; *what* caught it was refusing to write an
approved sentence without checking the claim under it.

### The third face of the rule

The rule written this morning covers the false negative: a zero is not a
result until the instrument has shown it can find. The previous entry
adds the false positive: an answer that is wider than the question. This
is the third face, and the most expensive:

**An answer that explains your error as someone else's deserves more
verification, not less.** It is the only class of claim whose
attractiveness is proportional to what it costs if false. The other two
make you doubt; this one makes you relieved.

### What it cost, and what it did not

Corrected in `7a29435`: ten `@url` prose references to `@uri`, and two
`@clipDuration` to `@clip` at `05:107` and `05:262` — both found only by
walking the sites one by one after the count came back. The commit
message of `b3e47cb`, written twenty minutes earlier, asserts the
mismatch as fact; it is left standing as the record and corrected in the
successor, the way a decision is superseded rather than rewritten.

No footnote was added, because there is nothing to note. No defect
report goes to the working group, because there is no defect in the
standard. The three XML corrections stand on their own: the schema says
`uri` and `clip`, our examples said `url` and `clipDuration`, and that
is the whole of it.

## 2026-09-15 (correction) — the notebook was probably reading a different document

Corrects the previous entry, which is the strongest claim made all day
and is now in doubt. It states that the retrieval "did not invent a
name, it invented an explanation". **That characterisation is withdrawn
pending verification**, and the reason is worth more than the claim was.

### What is established

The published standard — ISO/IEC 23009-1:2026, Sixth edition, 2026-07,
read from the primary copy — declares `uri` and `clip`,
in both its schema and its prose, and contains no `@url` and no
`clipDuration`. Verified by direct count, twice, by two agents
independently. **The corrections committed in `b3e47cb`, `7a29435` and
`38e782f` are made against that document and stand.**

Also established: the notebook's answers do not match that document.
Asked to transcribe `AlternativeMPDReplaceEventType`, it gave
`earliestResolutionTimeOffset` as `xs:double` default `60.0` — which is
`ImportedMpdType`'s declaration, 9 300 lines away — and omitted
`returnOffset`, `clip` and `startWithOffset`, which are the entire
content of that extension.

### What is NOT established, and was asserted anyway

From that mismatch the coordinating agent concluded that the retrieval
mixes declarations and is unreliable for schema syntax, and this log
recorded, one entry earlier, that it had "invented an explanation".

**Neither conclusion was tested.** Asked what document it holds, the
notebook reports its source as `FDIS ISO/IEC 23009-1:2025(E)`, dated
2025-03, file `MDS25026_WG03_N01490_DASH-6th-edition_FinalDIS_r1.docx`
— the Final Draft, not the published standard. If that is so, the
retrieval was not mixing anything: it was quoting a different document
correctly, `clipDuration` may genuinely exist in the draft, and the
published standard renamed it. It would also explain the clause numbers
that disagreed between retrievals earlier in this phase: **two
documents, two numberings**, rather than an unstable instrument.

**This is a hypothesis and is recorded as one.** Nobody has read the
FDIS. And the evidence for it is the notebook's own report of its own
source — the instrument's self-description used to exonerate the
instrument. What would settle it is the notebook's source panel, or the
FDIS itself.

### The two diagnostic errors, with names

**The coordinating agent** concluded "the tool is not reliable" without
first asking what the tool was reading. The question cost two minutes
and was asked only after the project lead suggested it.

**The executing agent** wrote the previous entry's "invented an
explanation" framing, and wrote it with more force than any other claim
in this log, on the same evidence.

Both are the shape this whole session kept finding, applied to a tool
instead of a command: **ask a source something, get an answer about
something else, and blame the source rather than establishing what it
was answering about.** A wrong document is not a wrong instrument.

And it inverts the warning the previous entry ends on. That entry says
an explanation that exonerates you deserves more scrutiny. True — and
the mirror is equally true: **an explanation that blames the tool is
just as comfortable, and gets audited even less, because suspecting a
machine feels like rigour.**

### What this means for the artefacts

`context-analysis/dash-gap-analysis.md`, committed in `e548081`, carries
twelve citations to the standard under `[GROUNDED_BY=notebooklm]`.
Whatever the cause, **its grounding source is not confirmed to be the
published standard**, so that stamp cannot be read as agreement with
ISO/IEC 23009-1:2026. It must be re-read on that basis before `v7` is
built on top of it.

The halt report's central thesis — that the standard spells these
attributes two ways and never acknowledges the mismatch — remains false
**against the published standard**, which is the one this specification
must conform to. What changes is the reason: not that it was invented,
but that it may describe the draft.

The project lead is loading the published PDF into the notebook. The control to
re-run afterwards is the same transcription: if it returns
`xs:unsignedLong` with no default and names `clip`, `returnOffset` and
`startWithOffset`, the grounding is sound and stays in the pipeline.

## 2026-09-15 (resolved) — the instrument was sound; the document was stale

Closes the previous entry, which left the question open as a hypothesis.
It is now settled by experiment, and the answer is the opposite of what
this log asserted two entries ago.

### The controlled test

The project lead loaded the published PDF into the notebook and cleared the chat
history — necessary, because with the document swapped the old answers
were still sitting in the conversation. The **same control question,
word for word**, was asked again. It returned:

```xml
<xs:extension base="AlternativeMPDEventType">
  <xs:attribute name="returnOffset"    type="xs:unsignedLong"/>
  <xs:attribute name="clip"            type="xs:boolean" default="true"/>
  <xs:attribute name="startWithOffset" type="xs:boolean" default="false"/>
```
```xml
<xs:attribute name="earliestResolutionTimeOffset" type="xs:unsignedLong"/>
```

Character-identical to the PDF. The three extension attributes it had
omitted are present; the type it had given as `xs:double` default `60.0`
is now `xs:unsignedLong` with no default. It identifies its source as
ISO/IEC 23009-1:2026(en), Sixth edition 2026-07.

**Same question, same instrument, one variable changed — the document —
and the answer flipped to match a source verified independently.** That
is what the previous entry said was missing. The evidence is no longer
the instrument describing itself; it is the instrument's behaviour under
a controlled change, checked against the PDF.

### What is now established

**The retrieval was never broken.** It was quoting a different document
correctly: the Final Draft, `FDIS ISO/IEC 23009-1:2025(E)`, 2025-03. The
hypothesis in the previous entry is verified and its caveat is lifted.

Which means the claim this log made two entries ago — that the retrieval
"did not invent a name, it invented an explanation" — **is not merely
withdrawn, it is wrong.** `clipDuration` and the prose/schema
discrepancy were almost certainly faithful readings of the draft. The
build did its job correctly on the source it was given.

The halt report's thesis remains false **against the published
standard**, which is the document this specification must conform to.
That is the only part of it that ever mattered, and the corrections in
`b3e47cb`, `7a29435` and `38e782f` stand unchanged. What changes is the
reason: not invention, but a stale source.

### The diagnostic error, stated as it deserves

The coordinating agent's mistake was not "concluded without verifying".
It was **blaming the tool and feeling settled about it** — which is
exactly the mirror this log recorded one entry earlier, committed by the
agent who had just written it down:

> An explanation that exonerates you deserves more scrutiny. The mirror
> is equally true: an explanation that blames the tool is just as
> comfortable, and gets audited even less, because suspecting a machine
> feels like rigour.

Both halves of that rule were bought the same evening, twenty minutes
apart, on the same fact. The one that lasted longer is the one that got
written into the record.

### What has to be regenerated

`context-analysis/dash-gap-analysis.md` (`e548081`) is grounded against
the draft and must be rebuilt against the published standard. **No
manual action is needed**: `context/` was last modified at 21:54 and all
five Stage-1 artefacts date from 19:27–19:40, so every skip rule in
Stage 1 now fails and the next `build-all` regenerates all of them.

Only the gap analysis was exposed to the stale document — it is the sole
`[GROUNDED_BY=notebooklm]` artefact. The other four are `spec-only`
except the IAB catalogue, which reads a live external source and never
skips.

## 2026-09-21 — La fase 05 cierra con una task sin resolver, a propósito

Doce de las trece tasks quedaron hechas. La treceava —las once lecturas
ambiguas del transcript del WG, que había que resolver con el chair del WG— cierra
**sin resolverse**, por decisión del líder del proyecto: la fase estaba esperando a un
tercero desde agosto, y una fase que espera deja de leerse.

Lo que eso cuesta está escrito en `REPORT.md` §4 en vez de quedar implícito:
cinco de las once lecturas cambian lo que se construyó, y no se resuelven
por cerrar la fase, se liberan de ella. Las citas textuales siguen en el
extracto de acuerdos §4, que es de donde arranca quien las reabra.

Lo que sí protege el cierre: ninguna de las tres cosas que quedaron en
`context/` dependía de una lectura no verificada. T-03 chequeó primero las
cuatro afirmaciones del extracto contra el transcript y la spec literal, y
dos de las cuatro estaban mal como estaban escritas — una señalaba además
al requerimiento equivocado. Sin ese paso, tres de los ocho cambios se
habrían hecho sobre una mala lectura.

## 2026-09-24 — Dos de los tres residuos de la fase 05 se dan por resueltos

El líder del proyecto, por chat: **las APIs para detectar si un dispositivo puede decodificar
dos videos a la vez no existen** ("eso ya sabemos que no existen"), y **el
deadline de la reunión de Rennes no importa**. De lo que la fase 05 dejó sin
resolver (`phases/05-wg-feedback-round-2/REPORT.md` §4) queda sólo el tercer
punto: las lecturas ambiguas del transcript, en
`phases/05-wg-feedback-round-2/svta-wg-2026-08-19-agreements.md` §4.

## 2026-09-24 — De las once lecturas del WG quedan dos abiertas

Resueltas y marcadas en el extracto (`phases/05-wg-feedback-round-2/svta-wg-2026-08-19-agreements.md` §4): la 7 y la O1 (R38, UC-15), la 8 (`@allowedLayouts` es un conjunto: R12, R5.6, R38) y la 11 (cubierta por R5, R11.2 y R29). La 1 (deadline) dejó de importar; la 2 a la 6 son nombres y no tocan la spec. **Quedan abiertas la 9** (el scheme y el elemento concretos de la declaración no lineal) **y la 10** (si la regla de una experiencia a la vez cruza familias y alcanza sólo a lo que declara este mecanismo).

## 2026-09-24 — Las once lecturas del WG quedan cerradas

La 10: no hay regla entre familias; R22 lo dice en una nota informativa, con la advertencia de buena práctica de no mezclar dos formatos de publicidad a la vez, y lo que la aplicación dibuja por fuera del mecanismo no se trata a propósito (el líder del proyecto). La 9: fuera del alcance de los requerimientos; el scheme y los elementos concretos los fija quien escriba la norma (el líder del proyecto). **No queda ninguna lectura abierta.**

## 2026-09-24 — Estado: no queda nada pendiente

Hasta acá no queda nada abierto: las lecturas del WG están cerradas y la spec
(`context/`) está al día. **Las fases 03 (custom layout) y 04 (multiview) siguen en
`planning` a propósito: no se arrancan** hasta que el líder del proyecto lo pida. El próximo paso
del proyecto va a ser construir la norma a partir de estos requerimientos, **pero
todavía no**: un agente que llegue no tiene que abrir ni proponer trabajo nuevo por
su cuenta.

## 2026-09-25 — Los criterios sin verbo normativo quedan decididos

De los 30 criterios de `context/03-requirements.md` sin MUST/SHOULD/MAY, **10 pasan a
obligar** (R17.1, R17.2, R17.3, R17.5, R20.3, R20.5, R34.3, R4.11, R6.6, R36.6;
`774e7b6`), por decisión del líder del proyecto. **Los otros 20 quedan descriptivos a
propósito**: son alcance, registros sobre la base spec o encargos a la propia
especificación, y no conducta de un actor. Son R18.1, R18.2, R29.1, R29.7, R29.8,
R4.7, R4.8, R12.4, R32.4, R34.4, R35.7, R36.7, R37.3, R38.3, R38.6, R17.4, R13.5,
R33.3, R28.3, R10.3. Un validador que los marque `source-has-no-modal` no está
señalando un pendiente. (El "17" del build-state del 2026-09-18 no coincidía con
los sidecars, que listaban 23; el v9 marcaba además R27.1, que sí tiene MUST: falso
positivo del validador.)

## 2026-09-25 — M5 cerrado: los schemes SGAI no usan `@value`

`context/06-naming-and-namespaces.md` declara que las event streams con scheme SGAI no llevan `@value` y que el Player lo ignora si viene; alcanza porque R20.2 junta las ventanas de una familia en un solo `EventStream`. El `@value` del scheme de callback lo sigue fijando la base. Decisión del líder del proyecto.

## 2026-09-25 — El pipeline suma una escala incremental, entre la minor y la major

Aprobado por el líder del proyecto. Entre `build-all` (regenera la spec, ~3 ventanas de 5 h) y
`refine-spec` (no toma requerimientos nuevos) no había forma de incorporar un delta
de `context/` sin regenerar. Ahora hay: `prompts/build-incremental.prompt` corre los
gates y el pre-spec de `build-all`, aplica `git diff <anchor>..HEAD -- context/` al
último candidato con `prompts/2-build/apply-context-delta.prompt` (sólo cambian las
secciones afectadas, y `output-analysis/v<N.M+1>-context-delta.md` dice dónde quedó
cada cambio), corre los tres análisis sobre la spec entera, la comparación y el loop
de Step 9.

Lo que no se deja a un prompt vive en `bin/check-incremental.py`: `anchor` (de qué
commit de `context/` salió un candidato: el `Context head` de su traza, o el commit
que agregó la major de la que desciende), `scope` (cambió sólo lo declarado y no más
de `INCREMENTAL_MAX_CHANGED_FRACTION`) y `degradation` (ninguna unidad que el delta
no tocó pasó de `met` a `contradicted`/`force-lost`/`gap`, y los modales no cayeron
más que en `context/`). Si falla, el camino dice `MAJOR RECOMMENDED` y para; no
arranca la major solo.

Contra los candidatos que hay, `degradation` da: v8→v8.1 limpio (dos `met→partial`,
que no cuentan), v8.1→v9 **13 regresiones y 11 modales menos** — la major v9 perdió
cosas que el refine de v8.1 había ganado. Todavía no se corrió el camino.

## 2026-09-25 — R39 reemplaza a la fase 03

El líder del proyecto definió el layout custom en una versión más chica que la de la fase 03:
un solo overlay, opcional para todos los actores, con el rectángulo en porcentaje
del viewport y una región opcional del Publisher que el APS no puede exceder y el
Player valida (R39, UC-16). La fase 03 (N elementos, orden Z, píxeles contra un
viewport de referencia) nunca se ejecutó y queda `superseded`, con su ADR 0002
propuesta. En su plan el líder del proyecto había elegido píxeles; ahora eligió porcentaje.

## 2026-09-25 — Decisiones sobre lo que la corrida incremental no pudo ubicar

La corrida incremental sobre v9.1 dejó tres cambios de `context/` sin ubicar porque
`context/` se contradecía. El líder del proyecto decidió:

- **R35 (descartar un slot):** lo lleva un campo propio de esta spec en el documento
  de resolución del APS, no el `@skipAfter` de DASH (ni el de eventos, §5.16.5.2, ni
  `PlaybackRestrictions@skipAfter`, Anexo K). Los dos tienen default "se puede saltear
  en cualquier momento", lo contrario de R35.1. R35.8 lo hace criterio y 06 lo
  registra como excepción a la regla de reusar. ADR 0017.
- **R36.1 (resolver antes):** se adopta `@earliestResolutionTimeOffset` de DASH con su
  default de 60 s; una ventana que no declara nada se puede resolver hasta 60 s antes,
  y quien quiera resolver al disparar declara 0. En sus palabras: *"hagamos lo que dice
  dash!! Si lo hace al momento de llegar el anuncio no se va a usar toda la ventana por
  la demora del proceso"*. Mismo criterio que la ADR 0011. ADR 0018.
- **R38.1 (slot sin layouts declarados):** admite sólo los tokens de su propia familia;
  un slot de overlay no admite el takeover `linear` ni `custom` si no los lista. Sin
  ADR: es la lectura por defecto de un campo opcional, no una decisión de arquitectura.

Además se corrigió, sin decisión nueva: R20.4 decía que una resolución sin candidatos
corta la cadena, contra la ADR 0011 y R20.1; ahora un documento de otra familia es un
fallo que sigue por R20.1, igual que el vacío. Y defectos de `context/`: el tope de
overlays concurrentes de UC-03 (y de 02-actors y el glosario) contra R22, el tope de
duración de UC-05 contra R4/R31, "Screen Saver Ad" en R12, el token
`squeezeback-double-box-background` en UC-09 y UC-13, y la cita del `@value` en 06
(§5.10.2.2, Tabla 43).

## 2026-09-25 — Lo que DASH ya contesta tiene prioridad (R1.5), y el `@skipAfter` lineal se respeta

Decisión del líder del proyecto: *"lo que hace ya DASH es prioridad para tomar decisiones"*.
El criterio estaba en la ADR 0006 pero no en `context/`, así que el build no lo
leía; ahora es R1.5. Aplicado al caso que la ADR 0017 había dejado abierto: un
`@skipAfter` de la base en un evento lineal se respeta con su significado de base y
gobierna el slot (R35.8, ADR 0019). También quedaron hoy OOS-9 (avisos fuera de la
superficie del video y dentro de la escena) y la lista explícita de tokens en R12.2
en lugar del "mapea 1:1 a IAB".

## 2026-09-26 — Una ventana no lineal declara su relación con el evento lineal que pisa (R40)

La base lleva avisos y blackouts por el mismo `InsertPresentation` /
`ReplacePresentation` y no deja distinguirlos (§5.16.1, Tablas 59 y 61). Dos
consecuencias en `context/`: un corte lineal de base (el fallback de UC-07) y una
ventana no lineal en el mismo lugar daban dos avisos, y R4.10 salteaba un blackout
sin `@maxDuration` y mostraba el programa bloqueado. El líder del proyecto aprobó el diseño:
*"hay que escribir todo esto como requerimientos y todos estos casos son re
importantes. Y el anidado especial"*.

- **R40:** la ventana declara *supersede* (reemplaza al evento de base; si no
  presenta aviso se ejecuta el evento, y un Player legacy siempre lo juega), *on
  top* (el híbrido de UC-04) o nada (default: sólo sobre el contenido de la
  presentación que la declara). Los avisos durante un reemplazo van en el MPD del
  reemplazo, anidados. El carrier lo elige el build; 06 lista las alternativas.
  R40.8 registra la excepción a R1.5.
- **R4.1 / R4.8 / R4.10** quedan para overlay y pausa; el evento lineal heredado
  sigue la base (sin `@maxDuration` = sin tope). R22 deja el "no está prohibido /
  cuidado" y apunta a R40.
- **Casos:** UC-07 (fallback VOD con supersede), UC-04 (on top), UC-14 (anidado y
  qué pasa con una ventana del timeline primario) y UC-17 nuevo (supersede por
  clase de dispositivo). ADR 0020, que reemplaza en parte a la 0012 y a la 0015.

## 2026-09-26 — context/ corregido contra la base con lo que encontraron los análisis de v11.1

El líder del proyecto aprobó hoy arreglar en `context/` los defectos que señalaron el
gap analysis (§5.2), la auditoría de conformidad DASH y la validación de
v11.1. Cada cita se verificó contra la copia de la norma.

- **05, MPD de referencia**: el MPD es `type="dynamic"` y llevaba un
  `InsertPresentation`, que §5.16.3 prohíbe ahí. Ahora son dos
  `ReplacePresentation` en un único `EventStream` (§5.10.2.1). Los
  parámetros de URL van en `RequestParam` y el descriptor de MPD
  `urn:mpeg:dash:urlparam:2025` queda sin contenido (Annex I.3.1).
- **08**: DR-2 ya no dice "todo contenedor" (`EventStreamType` no admite
  atributos ajenos, `ImportedMpdType` sólo admite atributos); DR-6 lista
  todos los lugares donde el schema admite descriptores; DR-10 cambia de
  razón (§5.3.1.4 define `type="list"` por su cuenta) y conserva su
  conclusión: el documento no lineal no declara perfil.
- **03**: R20.2 aplica la regla por esquema y `@value`, como §5.10.2.1.
- **R35.8 sigue a DASH (opción A del líder del proyecto)**: en un slot lineal rige la
  declaración de skip de la base, incluido su default (PT0S: se puede
  saltear en todo momento). El default "no descartable salvo que se
  declare" de R35.1 queda sólo para overlay y pausa. Se agregó una nota
  fechada a ADR 0019.
- **06, dos convenciones de HOW nuevas**: un descriptor que un Player
  que no implementa esta spec tiene que poder ignorar es
  `SupplementalProperty` (el de URL params a nivel MPD incluido), y un
  valor que la base ya lleva no se repite en un atributo nuestro (la
  duración de un anuncio de video es el `Period@duration` de su sub-MPD).
- **07**: el invariante del test de legacy es una propiedad del
  documento (R1.1, DR-8, ADR 0009), no una obligación del Player legacy.
- Menores: R12 escribe *Lower Third Overlay* como el IAB; UC-17 nombra
  R38.2.

Sigue abierto: ningún criterio de R40 autoriza al Publisher a escribir el
break de respaldo (UC04.5, UC04.6, B07.12).

## 2026-09-26 — context/: los cambios que la validación de v12.4 marca como dictados por una fuente escrita (P-1, P-2, P-4, P-6, P-7, P-8)

- **P-8 (K-36)**: si el dispositivo no puede renderizar ninguno de los
  candidatos de una resolución, es una ejecución fallida y toda familia
  pasa a la siguiente ventana solapada. Lo decide R1.5: §5.16.2.2.6 falla la
  ejecución cuando *"The playback of the alternative presentation cannot
  start"*, con razones que *"include (but are not limited to)"* las que
  nombra (cita verificada contra la copia de la norma). Cambian R5.3, R5.7,
  el último párrafo de R20.1 y R20.4; la prosa de R20 y su gist dicen
  "produce no ad" en lugar de "no se pudo obtener el documento". Nota
  fechada en ADR 0011, que había dejado el caso sin decidir.
- **P-1**: R4.2 acota la duración acumulada a la familia overlay y a la
  inserción lineal (ADR 0015, R31.2: en pausa el tope no acota nada).
- **P-2**: R17.5 aplica sólo a una ventana de pausa aplicable a lo que se
  está mostrando (R40.4–R40.6).
- **P-4**: R26.1 lleva el fondo en el layout de la opción, no en el slot
  (es creatividad del anunciante).
- **P-6**: UC-09 D4, el contrafáctico cae en la opción 3 (R5.7).
- **P-7**: R7.2 deja de ser un MAY frente al MUST de R5.3.
- **02-actors**: el APS está obligado por los layouts y la región que el
  Player le reenvía (R2.2, R38.4, R39.4).

## 2026-09-28 — context/: lo que se trae de SVTA2053 v3 y de "Edge Cases", F-1 cerrada, y P-1/P-2

Decisiones del líder del proyecto del 2026-09-28 sobre
los dos análisis del draft SVTA2053 v3 (los aportes para DASH y el gap
contra HLS). Viven en el repo privado `sgai-for-hls`, porque citan un draft
de SVTA que no está publicado. Los números R43, R45 y R46 quedan sin asignar a propósito: son
del repo `sgai-for-hls`, que usa la misma numeración, y en DASH no
tienen contenido.

- **R41, audio** (aporte 1), alineado con IAB: por default el aviso no
  lineal no lleva audio, y el Publisher lo habilita en la ventana. Sin
  volumen numérico. Entra en R2.2, en R29.8 (el Player tiene que
  reenviar el permiso), en R29.9 y en 02-actors. UC-18 nuevo, el caso
  que IAB nombra: una pausa en el deporte.
- **R42**, beacons de acciones del espectador y de error (aporte 2);
  **R13.6**, beacons por opción (aporte 3); **R13.7**, beacons del
  slot, que salen con el primer aviso renderizado aunque se entre
  tarde (aporte 4). Se corrige en 05 la fila que mandaba `pause` y
  `mute` a callbacks con media time.
- **Macros** (aporte 5): no van. OOS-10: el callback de la base es un
  GET a una URL fija (§5.10.4.5.1), y el APS escribe la URL completa.
- **F-1 cerrada entera**: verificación en R44 (aporte 6), viewability
  en R47 (los tres beacons de VAST en el carrier de R42), y los íconos,
  AdChoices incluido, como OOS-11: en TV no hay clic sobre un ícono.
  Se reabre si el WG lo pide.
- **R5.8** (aporte 7), con la redacción del líder del proyecto: el anunciante
  permite sólo los formatos que quiere, eso restringe lo que el Player
  puede elegir, las opciones van en su orden de preferencia y el Player
  toma la primera que el dispositivo puede renderizar. En R5, *"Several
  options is the form this requirement asks for"* pasa a decir que las
  dos formas se admiten por igual.
- **R29.10** (aporte 8), con el encuadre del líder del proyecto: se asume que lo
  que el Player declara es la capacidad real de la sesión, y darla bien
  (DRM, camino seguro, ruteo externo) es del Player. 04 deja de excluir
  DRM de la clase de dispositivo. UC-19 nuevo.
- **R1.6** (aporte 9): el Player termina un aviso que degrada el
  contenido (fps por debajo de lo esperado, clics en el audio); cómo lo
  detecta es suyo.
- **R23.2** (aporte 10): identificador del creativo, opcional, atado a
  la verificación (R44.3 se lo pasa al SDK). Revierte la decisión de 05
  de dejar `UniversalAdId` sin carrier, que no era una ADR. En 06
  queda el `AssetIdentifier` de la base (§5.8.4.10) como alternativa
  del build, con sus dos límites (uno por Period; el merge del List MPD
  lo saca del Linked Period).
- **`squeezeback-frame`** (aporte 11) entra en R12 y R27. Nota fechada
  en la ADR 0004 (D-1).
- **P-1** (R1.4) y **P-2** (UC-12, "four paths") del §5.d de
  `v12.6-spec-validation.md`, con el texto que traía.
- **UC-07 en live**: un Player legacy sí tiene fallback, por reemplazo.
  `ReplacePresentation` vale en MPD dinámico (§5.16.4) y no retiene el
  contenido; la inserción es la que está prohibida en live (§5.16.3).
  Cambian UC-07 y la sección 5 de 07.

Sin tocar: F-2 a F-6 y D-1, que esperan decisión del líder del proyecto.

Sigue abierto: ningún criterio de R40 autoriza al Publisher a escribir el
break de respaldo (UC04.5, UC04.6, B07.12). Con el cambio de UC-07 el
permiso sin criterio ahora cubre también el reemplazo en live.

## 2026-09-28 — F-2, F-3, D-1 decididas; OOS-11 con otra razón

Decisiones del líder del proyecto del 2026-09-28 sobre lo que el §5.b y el §5.c de
`v12.6-spec-validation.md` dejaban para él.

- **F-3**: una ventana de pausa declara sólo *on top* (R40.1); nota
  fechada en ADR 0020. R40 dice además, en frases simples, a qué está
  "pegado" cada anuncio no lineal: overlay y squeezeback al rango de
  media time que declaran, la pausa a la pausa del espectador dentro de
  su rango. Entrada nueva en el glosario ("Anchored").
- **F-2, al revés de lo recomendado**: se hace lo que hace DASH. Un
  anuncio que se pasaría del tope se reproduce y se corta en el tope
  (Table 57, *"For insertion events, APDA = min(APD, APDmax)."*); ya no
  se descarta antes de reproducir. Razones: R1.5, y que mostrar parte de
  un anuncio monetiza algo (DP-3). Cambian R7 (gist, prosa, R7.1, R7.3,
  R7.4), R14.2, y UC-01 y UC-02.
- **D-1**: el registro "Deliberately open" tiene tres filas, las que
  dependen de otros: Advanced Linear (K-29/F-5) y el documento vacío bajo
  el perfil List (K-17/F-4), que decide MPEG, y el NID `svta`
  (K-35/F-6), que decide SVTA. ADR 0021. Las otras diez preguntas del
  §8.13 se cierran con la respuesta que ya tenían, ahora escrita en
  `context/`: R40.3 (qué tan temprano se resuelve un supersede), R40.5
  (el tope de una ventana *on top*), R37.2 (pausa en live más larga que
  el buffer), R35.8 (sin precedencia entre los dos skip de la base),
  R33.4 (la métrica la pide el MPD que declara la ventana de pausa),
  R17.5 (ya estaba), R40.1 (F-3), R1.2 (el documento no lineal y los
  parámetros quedan fuera de la enumeración), R7.3 (F-2), y UC-01,
  UC-02, UC-08 y UC-16 alineados con lo que un construct lleva.
- **OOS-11**: la razón pasa a ser que ningún caso de uso actual lo
  necesita, y que cualquiera puede reabrirlo proponiendo uno. La de "en
  TV no hay clic" contradecía R28 y UC-11.

## 2026-09-28 — R48, la divulgación regulatoria del aviso, reemplaza a OOS-11

Decisión del líder del proyecto: los íconos no quedan fuera de alcance. R48 lleva,
por candidato, la información de divulgación que el ADS declaró
(programa, indicador visual, URL, en nombre de quién, quién pagó, la
etiqueta de aviso), y el Player la muestra como su dispositivo pueda. El
requerimiento dice por qué existe: Regulation (EU) 2022/2065 (DSA),
Art. 26(1), puntos (a) a (d), citados del texto de EUR-Lex leído hoy, y
aclara que esta spec no decide si un servicio es una "online platform".
El carrier va por candidato porque VAST pone `<Icons>` bajo `<Linear>`
(VAST 4.3 §3.11, §3.11.1, leído hoy del PDF de IAB). OOS-11 se saca de
`context/`. Mapeo de `<Icons>` en 05 y UC-20 nuevo (web, Smart TV,
set-top box sin imágenes).

## 2026-09-28 — El break de respaldo de R40 no es un hueco

Queda cerrado el pendiente que venía del 2026-09-26: *"ningún criterio de
R40 autoriza al Publisher a escribir el break de respaldo (UC04.5, UC04.6,
B07.12)"*. Decisión del líder del proyecto: no es un hueco. El Publisher ya puede
escribir un evento lineal de la base en cualquier lugar, porque lo
permite DASH, y por R1.5 no se repite acá. Lo que hace el Player cuando
encuentra *supersede* más el evento está en R40.3, y el patrón completo
está en UC-07 y UC-17. Un criterio del lado del Publisher repetiría el
mismo hecho, y un "SHOULD escribirlo para monetizar" es una
recomendación de negocio, no una regla de interoperabilidad. No cambia
`context/`.

## 2026-09-28 — R29 enumera los parámetros de capacidad; las clases D1-D5 se definen en R3

Decisión del líder del proyecto: la norma enumera el set de parámetros con
identificadores cerrados, en lugar de dejarlo "fixed when the syntax is
specified".

- R29.1 enumera tres ejes: `sgai-video-decoders` (`1`, `2`, `3` = tres
  o más), `sgai-image-over-video` y `sgai-html-over-video` (`1`/`0`,
  sin formatos). R29.9 agrega `sgai-ad-audio`. El Player manda los ejes
  por separado y nunca una clase. Hay una nota informativa: quien
  implementa el Player para un dispositivo fija esos valores.
- Las clases D1 a D5 pasan a ser una tabla en R3, que es la única
  definición. El párrafo de 04 apunta a ella y el glosario apunta a R29.
  R29.6 queda satisfecho por construcción.
- D2 = `2`, `0`, `0`. Sale exacto porque el eje de decodificadores se
  define como "decodificar y componer a la vez": el segundo video sobre
  el principal o al lado es `2` o más.
- Codecs fuera de alcance por ahora (OOS-12), a revisar con el WG.
  OOS-11 no se reusa.

## 2026-09-28 — Fase 06-document-first abierta, en diseño

El líder del proyecto aprobó abrir la fase para reestructurar `03-requirements.md` con la
regla "el documento primero": la semántica de cada interfaz se escribe una
vez, del lado del documento, y el comportamiento de un actor sólo donde no
se deduce. Sale de `output-analysis/v12.6-requirements-redundancy-review.md`.
La v12.7 no se corre: la fase termina en una v13 mayor con una sola corrida.
Por ahora hay sólo `DESIGN.md`, que el líder del proyecto revisa antes de generar
`PHASE.md`, `TASKS.md` y las ADRs.

## 2026-10-15 — Migración a structure 2

El índice de fases del PROJECT.md pasó al `description` de cada PHASE.md (create-project structure 2). Candidatas a roadmap sin mover: 04-multiview, 06-document-first.

## 2026-10-15 — document-first vuelve al roadmap

La fase 06 nunca arrancó: tenía sólo `DESIGN.md`, sin `PHASE.md` ni tareas. Pasa a `roadmap/document-first/` (`designing`); el número 06 no se reusa. Aprobado por el líder del proyecto.

## 2026-10-15 — multiview vuelve al roadmap

La fase 04 apenas arrancó (1/8 tareas, el plan de T-01). Pasa a `roadmap/multiview/` (`ready`) con su `PHASE.md`, `TASKS.md` y `T-01-PLAN.md` intactos como procedencia; el número 04 no se reusa. Aprobado por el líder del proyecto.

## 2026-10-18 — El proyecto pasa a structure 3

La pasada de create-project (fase 04 de ai-toolkit), con el OK del líder del proyecto: `migrate.sh --to 3 --apply` (los estados salen de la evidencia, el cierre vive en el REPORT, el front matter en un archivo por carpeta), las decisiones de la tabla de la pasada, y la prioridad, la categoría y el impacto de lo abierto.

- phases/01-setup/REPORT.md written from PHASE.md, TASKS.md and the LOG
- mechanical changes: 10; left for a person: 2
- 03-custom-layout: abandoned_because
- phases/05-wg-feedback-round-2/TASKS.md: T-02 -> abandoned (quedó `closed-unresolved`, sin resolver)
- phases/06-multiview/PHASE.md: priority high, category feature
- roadmap/document-first/DESIGN.md: priority medium, category chore
- phases/01-setup/PHASE.md: priority low, category feature

## 2026-10-18 — Los hallazgos que ya estaban, resueltos

Con el OK del líder del proyecto, en la pasada de structure 3 (fase 04 de ai-toolkit): La 0020 reemplazaba sólo en parte a la 0012 y la 0015, así que sale de `supersedes` y lo dice en una nota; la 0002, que nunca se adoptó (la reemplazó R39), y las dos revisiones del líder del proyecto en la fase 06-multiview se aceptan en EXCEPTIONS.md.

## 2026-10-27 — Multiview vuelve a diseño

Por decisión del líder del proyecto, `phases/06-multiview` vuelve a `roadmap/multiview` con `status: designing`: antes de multiview, que es una extensión para el final, va cómo encajan en el proyecto los requerimientos de SVTA2053 v3 que trabajó el chair del WG (que también define `multiView`). Se conserva el diseño (`T-01-PLAN.md`); PHASE.md y TASKS.md salen (quedan en git) y se reescriben cuando el ítem pase a plan. Las dos excepciones de `phases/06-multiview/TASKS.md` salen de EXCEPTIONS.md porque ya no aplican.

## 2026-10-27 — Diseño: alinear context/ con SVTA2053 v3

Arranca el diseño de `roadmap/svta2053-v3-alignment` (`designing`), con las decisiones del líder del proyecto sobre `output-analysis/2026-10-27-wg-chair-v3-vs-context.md`: failover de opción por el primer pedido del recurso (R5.9), ONCE para overlay y squeezeback (R34, con `@executeOnce` de referencia), volver a una ventana es una ejecución nueva, retomar la ventana después del corte lineal (R40.4, la fila 18, que entró el mismo día), privacidad como principio (DP-4), y tres precisiones (R29.7, solapamiento en R40.1, R14.1). `context/` no se toca hasta que el líder del proyecto apruebe el diseño. Quedan afuera PRE, POST, `multiView` (ítem `multiview`) y `?adclass=`, que el líder del proyecto confirmó afuera: es cómo el Publisher arma las URLs de sus eventos para su APS, no algo de la norma. Varios assets por opción va a un ítem aparte, `multi-asset-options-profile` (`idea`).

## 2026-10-27 — Diseño aprobado: alinear context/ con SVTA2053 v3

El líder del proyecto aprobó el diseño de `roadmap/svta2053-v3-alignment` con sus respuestas a las cinco preguntas, integradas en `DESIGN.md`: los beacons no entran en DP-4; una resolución sin vigencia declarada vale por ejecución; una ejecución tardía sigue lo que la base define para el reemplazo (`@startWithOffset`, default desde el principio, §5.16.4), y no "siempre desde el primer candidato"; el beacon de error de una opción que no carga se dispara sólo cuando el candidato no renderiza nada; no se trae el `RECOMMENDED` del chair del WG. La generación escribió `PHASE.md`, `TASKS.md` (8 tareas) y las ADR 0022 a 0028; la 0028 es la de entrar tarde, que no estaba en el diseño original. El análisis base quedó commiteado (`58d8168`).

## 2026-10-27 — svta2053-v3-alignment es la fase 07, no la 06

`start.sh` le dio el 06 (el máximo de `phases/` más uno), pero el 06 lo usó multiview, que volvió al roadmap, y un número liberado no se reusa (aprobado por el líder del proyecto el 2026-10-15). Se renombra a `phases/07-svta2053-v3-alignment`. Hallazgo para el skill: `start.sh` no conoce los números liberados.

## 2026-10-27 — Fase 07 cerrada sin rebuild

`context/` absorbió el diseño de svta2053-v3-alignment (T-02 a T-06, ADR 0022 a 0028) y los tres chequeos quedaron en verde. El build incremental sobre v12.6 terminó en `MAJOR RECOMMENDED` (36.9% de la base, 19 cambios `needs-structure`, casi todos de commits anteriores a la fase); por decisión del líder del proyecto no se lanza el mayor ahora: el v13 se hace al final, junto con document-first, el perfil multi-asset y multiview (ítem `roadmap/major-build-v13`, `idea`). T-08 queda `abandoned` con esa nota. REPORT escrito.

## 2026-10-27 — Arranca el diseño de multi-asset-options-profile

`roadmap/multi-asset-options-profile` pasa a `designing`. El diseño propone varios assets por opción (SVTA2053 v3, la L de dos barras) como un modo opcional en el mismo documento, con el molde de R39 (`custom`): token `multi-asset` en overlay, parámetro de capacidad propio, degradación por R5.6, excepción declarada en R10.3 y R12.1. R22, R27.1 y R41.7 no cambian; topes de tres elementos de aviso y tres decodificadores. `context/` no se toca hasta que el líder del proyecto apruebe el diseño.

## 2026-10-27 — Fix: huecos E1, E5 y E11 de error-semantics

El líder del proyecto decidió los tres huecos que el build anotó en `context-analysis/error-semantics.md`. `context/03-requirements.md` gana OOS-13 (reintentos del pedido de resolución: implementación), R34.10 (una resolución que llega con la ventana terminada no se presenta) y R13.8 (la spec define qué se reporta y cuándo, no cómo se interpretan las métricas). Detalle en `fixes/2026-10-27-error-semantics-gaps/FIX.md`.

## 2026-10-27 — multi-asset-options-profile queda en backlog

El líder del proyecto: *"de momento no quiero incluir multi layout... me parece muy complejo por el momento... dejalo en diseño no mas como backlog"*. El ítem sigue en `designing` con su DESIGN.md, sin plan ni fase, y sale del v13: `major-build-v13` junta la fase 07, document-first y multiview. `context/` no se tocó.

## 2026-10-27 — document-first: el diseño, contra el context/ de hoy

El líder del proyecto aprobó en alto nivel el diseño de `roadmap/document-first` ("me gusta, actualizalo"), y se rehízo sobre `context/` en `44cfff4` (fase 07, ADR 0022 a 0028 y el fix de error-semantics). El ítem ya no termina en un build propio: el v13 es `roadmap/major-build-v13`, y este trabajo va antes de que multiview escriba en 03. Cifras nuevas: 199 criterios, 95 del Player, 82 que cambian (43 se reescriben, 33 se fusionan, 6 se retiran), 162 después; 76 elementos de interfaz; 39 ids que se van, con 24 menciones en 04, 2 en 99 y 22 en ocho ADRs. Cambian D-1 (el build sale del ítem), D-3 (la semántica conserva el modal; las notas de privacidad de DP-4 siguen a la definición), D-9 (los ids se comparan contra el commit del mapa, no contra v12.6) y D-12 (validación de que 04 y 99 sólo cambian ids). El mapa reemplaza la tabla de 191 filas por los 82 que cambian y la lista de los que quedan. Las preguntas P-1 a P-7 siguen abiertas. `context/` no se tocó.

## 2026-10-27 — document-first: diseño acordado, plan generado

El líder del proyecto aceptó las recomendaciones de las siete preguntas del diseño, que quedan en `DESIGN.md` como decisiones: los tres parámetros que reenvían lo que el slot declara se llaman `sgai-allowed-layouts`, `sgai-custom-region` (los de la spec publicada) y `sgai-ad-audio-allowed`, en una segunda tabla de R29.1 (D-13); el carrier de los beacons con tiempo es MUST (D-14); los tokens de double-box dicen si hay fondo (D-15); la URL de destino del ClickThrough sigue el modelo de R48.3 (D-16); R42.3 y R47.2 quedan como garantías igual que R28.2 (D-7); 05 no se toca (D-6); la derivación del intervalo de pausa sube a R33.2 (D-3). Con eso el mapa queda en 83 criterios que cambian (46 se reescriben, 31 se fusionan, 6 se retiran), 164 después, 37 ids que se van y 19 menciones en siete ADRs, recontado por script. La generación escribió `PHASE.md`, `TASKS.md` (5 tareas) y las ADR 0029 a 0043. El proyecto no tiene `docs/arc42/`, así que no hay documento que corregir. El plan espera el OK del líder del proyecto para arrancar; `context/` no se tocó.

## 2026-10-27 — R1.4: un candidato abortado cuenta como renderizado

Decisión del líder del proyecto, cerrada por el coordinador con su criterio, sobre la parte de E11 que quedaba abierta en `context-analysis/error-semantics.md`: un candidato que empezó a renderizar y se abortó cuenta como renderizado, así que el Player vuelve al contenido principal y no aplica R20.1 (no intenta otra ventana). Entró como una frase en R1.4, dentro de T-02 de la fase 08.

## 2026-10-27 — ADR 0044 y el check de interfaces

La regla de escritura nombra al Player como quien escribe el pedido (ADR 0044, generaliza la 0034): I-REQ lo escribe el Player, y el texto aprobado sólo nombraba a Publisher, APS y spec document. `bin/check-context-interfaces.py` entra como Step 0.7 de `build-all` (y del incremental), y `check-context-coherence` cuenta como definidos, retirados, los ids de la tabla "Retired identifiers". Por decisión del coordinador, las dos citas de UC-10 que decían R5.7 para pasar a la opción siguiente pasan a R5.6. `docs/arc42/` no existe en el proyecto.

## 2026-10-27 — document-first: validación, y R6.4 vuelve

La validación independiente (T-05 de la fase 08) encontró una sola obligación debilitada: el mapa retiraba R6.4 (un Player de esta spec MUST ignorar namespaces desconocidos en extensiones de tracking) suponiendo que R1.1 y R1.5 ya lo decían, y no lo decían. R6.4 se restauró con su texto; la tabla de retirados queda en 36 ids y 03 en 165 criterios. Lo demás se conservó con la misma fuerza o más, 04 y 99 cambiaron sólo ids (más las dos citas de UC-10), y los tres chequeos de `context/` salen en `0`. Informe en `phases/08-document-first/tasks/T-05/report.md`.

## 2026-10-27 — Fase 08 cerrada

`context/03-requirements.md` quedó con el documento primero: regla, índice de interfaces, 165 criterios, 36 ids retirados con su tabla, D-13 a D-16 y R1.4, y `check-context-interfaces` como Step 0.7. La validación independiente sólo encontró R6.4, que se restauró. R4.6 se verificó contra la copia primaria (Table 62, `@clip`: *"shall terminate at the latest at time PRT + APDmax"*) y no cambió. `SETUP.md` nombra ahora los tres checks de `context/`. REPORT escrito. Lo que sigue es el v13 y multiview.

## 2026-11-23 — Tests de conformidad: alcance, sólo la norma DASH nativa

Decisión del líder del proyecto: lo que define la spec se testea con tests reales contra ISO/IEC 23009-1, la edición que declara `context/00-normative-base.md`. **SVTA 2053 queda fuera de ese alcance**: son trabajos en paralelo que no se tocan. Su criterio, textual: *"hacer una demo con tests REALES que un código falle y no sea un LLM diciendo algo está bien o mal es muy distinto. Los tests dan confianza PQ es deterministico, un LLM JUZGANDO NO"*.

## 2026-11-23 — multi-asset-options-profile, en espera del feedback de DASH

Decisión del líder del proyecto: `roadmap/multi-asset-options-profile` no avanza hasta tener el feedback de la gente de DASH (DASH-IF / MPEG). Sigue en `designing`, con la nota en su `DESIGN.md`, y no entra en `conformance-tests`.

## 2026-11-23 — Arranca el diseño de conformance-tests

`roadmap/conformance-tests` (`designing`): que la evidencia de conformidad con DASH la dé código determinístico (XSD oficial de la 6ta más el de la spec, reglas de la norma como código con su cita, el tool de DASH-IF, dash.js y Shaka), y que el audit del LLM quede como complemento que señala sospechas, nunca como evidencia. Lo medido antes de diseñar: el XSD de la 6ta está en `standards.iso.org/iso-iec/23009/-1/ed-6/en/` y valida los 52 MPD de `dist/` y los 41 ejemplos de ISO; el tool de DASH-IF (`v3.1.0`) valida contra el XSD de la 5ta y rechaza 17 de nuestros MPD y 8 de los ejemplos de ISO por construcciones de la 6ta. Cuatro preguntas abiertas (P-1 a P-4) en el `DESIGN.md`. `context/` y `dist/` no se tocaron.

## 2026-11-23 — conformance-tests: tres niveles, y la referencia sobre dash.js

El líder del proyecto quiere el testing completo en tres niveles: sintaxis y conformidad con DASH, las reglas propias de la spec (`context/03`) como código, y la conducta de los Players. Las reglas de `context/03` entran en `conformance-tests`, escritas contra el `context/03` de hoy y ajustadas en el v13. La implementación de referencia del Player que soporta la extensión se hace sobre dash.js (*"Dash.js tiene que ser la referencia"*); el Player legacy sigue siendo dash.js upstream sin modificar. El diseño la deja para una fase siguiente, capturada como `roadmap/reference-player` (`idea`, después del v13).

## 2026-11-23 — conformance-tests: decisiones del líder del proyecto, y el orden antes del v13

El líder del proyecto aprobó las recomendaciones, con un cambio de orden: *"todos estos cambios tenemos que hacerlos ANTES de v13"*. El orden queda `conformance-tests` → `reference-player` → `major-build-v13`, escrito en los `depends_on` (`reference-player` depende de `conformance-tests`; `major-build-v13` suma las dos). La referencia se construye contra el `context/03` de hoy, y lo que el v13 mueva lo avisan los hashes de criterio de los tests. El criterio de promoción suma `check-dash-conformance` en `0`; el audit del LLM deja de bloquear; los Players informan sin bloquear hasta tener corridas estables. El issue a DASH-IF sale después de medir con el tool corriendo, y no se publica sin su OK explícito. Todo queda como decisiones D-8, D-13 y D-14 del `DESIGN.md`; la fase no se abrió.

## 2026-11-23 — conformance-tests: diseño acordado, plan generado

El líder del proyecto aprobó abrir y ejecutar la fase. La generación escribió `PHASE.md`, `TASKS.md` (12 tareas, la última el cierre) y las ADR 0045 a 0058, una por decisión D-1 a D-14 del diseño. El proyecto no tiene `docs/arc42/`.

## 2026-11-23 — Fase 09: núcleo de los tests de conformidad

T-01 y T-02 hechas: `bin/conformance/extract.py` (84 bloques, 12 pedidos de ejemplo, cada uno con su línea) y `bin/emit-extension-xsd.py` (el XSD de §5.10.1 como archivo, idéntico al bloque; salidas 0/1/2/64 probadas). E-1 a E-4 y el runner `bin/check-dash-conformance.py` andan sobre `dist/sgai-spec.md`; el XSD de ISO 6ta se baja a `~/.cache/sgai-conformance/` y se verifica por sha256. `check-promotable` lee `conformance-tests.json` y el audit del LLM queda como sospechas que no bloquean (tests de las dos cosas, con su mutación). T-04, T-05, T-07 y T-08 corren en paralelo.

## 2026-11-23 — Fase 09: T-09 hecha

El pipeline corre el Step 6.1 (emitir el XSD) y el Step 8.0 (los tests de conformidad) en `build-all`, en el incremental y en el camino minor. El audit del LLM entrega sospechas (`## Suspicions`, ids `S-<n>`) y no veredictos. `refine-spec` toma los `FAIL` de los tests como issues, y `compare-spec-versions` cuenta la categoría DASH desde el `.json` de los tests. `CLAUDE.md` tiene el layout nuevo, los scripts y el criterio de promoción con su tercera condición. Una corrección fuera de lo pedido, en el mismo pase: `validate-spec` ya no rutea los ítems del audit, y los ejemplos del camino minor en `CLAUDE.md` escriben en `$XDG_RUNTIME_DIR/cto/` en lugar de `/dev/shm`.

## 2026-11-23 — Fase 09: T-03 a T-06 y la demo

Nivel 1: 41 reglas de la norma (28 con código; las otras `NOT_VERIFIABLE` con su motivo), cada oración encontrada en la copia primaria. Nivel 2: 196 reglas sobre los 165 criterios de `context/03` (48 con código, 34 criterios), los 75 elementos del índice cubiertos y `stale()` por hash de criterio. 84 negativos commiteados, cada uno atrapado por su regla; campañas de mutación sin sobrevivientes. `--demo`: los 41 ejemplos de ISO sin FAIL, 84/84 negativos atrapados, dos corridas idénticas byte a byte. Sobre `dist/sgai-spec.md` hay 8 FAIL de nivel 2: el XSD publicado (v12.6) no tiene los carriers que `context/03` y `context/06` piden desde las fases 07 y 08 (`squeezeback-frame`, `@executeOnce` y `@startWithOffset` en overlay, `Tracking` por opción), más el ejemplo G.3 (xml#40), que muestra el MPD sin la extensión y deja Events de esquemas SGAI sin ventana. Son hallazgos del v13, no se arreglan acá.

## 2026-11-23 — Fase 09: primera corrida sobre la spec publicada (T-07, T-11)

Nivel 3a: dash.js 5.3.0 upstream y Shaka 5.3.6 reproducen los 20 MPD principales de la spec sin error, tres corridas sin un cambio de resultado; Shaka reconoce el `InsertPresentation` en los 7 que lo traen; el MPD roto a propósito falla en los dos. Sobre `dist/sgai-spec.md`, con el XSD emitido de su §5.10.1: exit 1, PASS 1155, FAIL 8, NOT_VERIFIABLE 273, NOT_APPLICABLE 1531; los 8 FAIL son de nivel 2 (carriers que `context/` pide desde las fases 07 y 08, y el ejemplo G.3). Contra el audit publicado (37 construcciones): 17 confirmadas por código, 10 parciales, 10 sin evidencia de código, ninguna contradicha. Detalle en `tasks/T-11/comparison.md`.

## 2026-11-23 — Fase 09 cerrada

T-08: el tool de DASH-IF `v3.1.0` construido y fijado en `bin/dashif/`, corrido con `--dashif` como segundo auditor; sobre los 52 MPD publicados no da ningún hallazgo propio de la spec (los demás también aparecen en los ejemplos de ISO o vienen de su XSD de la 5ta); el borrador del issue a DASH-IF queda sin publicar, esperando el OK del líder del proyecto. ADR 0059: E-4 es la validación XSD del MPD sin lo ajeno. README, SETUP y CLAUDE.md describen los tests. REPORT escrito. Lo que sigue: `reference-player`, después el v13, que tiene que resolver los 8 FAIL de nivel 2 para poder promoverse.

## 2026-11-23 — Diseño de `code-first-pipeline`

Empieza el diseño de la fase que pasa el pipeline de la spec a código primero, pedida por el líder del proyecto al cerrar la 09: los artefactos (XSD, tablas de §5, ejemplos como fixtures, vectores de las UC) son la fuente y los juzga código, la prosa se escribe al final y se edita por parches de sección, y la meta medible es bajar ≥70% los tokens por incremental y por vuelta de refine. Medido: el incremental del 2026-10-27 procesó 41,8M tokens de entrada, el 60% en `apply-context-delta` releyendo la spec entera en 88 llamadas, y el 13% en dos artefactos del pre-spec que ningún paso lee. `roadmap/code-first-pipeline/DESIGN.md`; `reference-player` y `major-build-v13` pasan a depender de ella. `context/` y `dist/` sin tocar.

## 2026-11-23 — `code-first-pipeline`: diseño acordado y plan generado

El líder del proyecto aprobó el diseño y la P-1 («Ok a todo»): una vuelta de refine con el pipeline viejo se paga para tener la línea de base medida. La generación escribió `PHASE.md`, `TASKS.md` (17 tareas, todas `agent`) y las ADR 0060 a 0074, una por decisión (D-1 a D-15). El proyecto no tiene `docs/arc42/`. La fase arranca ya, como 10.

## 2026-11-23 — Fase 10 cerrada

`code-first-pipeline`, las 17 tasks hechas. La spec sale de `spec-source/` armada por script (byte a byte igual a dist), la prosa se edita por parches, y comparación, lint, traza, validación y promoción son código, con el modelo sólo en llamadas de un turno validadas. Medido contra medido: vuelta de refine 9,99M contra >51,1M (cota inferior del viejo), incremental con el delta del 10-27 12,2M contra 41,8M; la meta de −70% se cumplió. El hallazgo que más pesó: ~64k tokens fijos por llamada de agente dentro del repo (568 sin tools ni CLAUDE.md). Queda sembrado `roadmap/single-turn-agents`. REPORT escrito; `context/` y `dist/` sin tocar.

## 2026-11-23 — Diseño de `reference-player`

El líder del proyecto aprobó abrir la fase de la referencia empezando por un diseño corto. `roadmap/reference-player/DESIGN.md` pasa a `designing`: la referencia como el dash.js 5.3.0 fijado sin tocar más un módulo nuestro, los tests de conducta como vectores con el esquema de los de UC, la población leída del catálogo del nivel 2 con su hash, el APS de prueba como rutas de Playwright, y el lineal de la 6ta acotado a lo que piden los criterios. Medido: 76 criterios con parte de nivel 3b, 61 testeables por conducta, 7 sin carrier hasta el v13, 8 no decidibles por caja negra; 13 necesitan el lineal, que dash.js 5.3.0 no trae. Cuatro decisiones esperan al líder (D-1, D-2, D-8, D-12). `PHASE.md` y `TASKS.md` se generan cuando apruebe. Además `major-build-v13` deja de depender de `multiview`, que salió del v13 el 2026-10-27.

## 2026-11-23 — `reference-player`: diseño acordado y plan generado

El líder del proyecto aprobó el diseño: *"Ok, construyamos pero que por defecto no se use porque es muy caro en tiempo"*. Eso es el OK a D-1, D-2, D-8 y D-12 como estaban recomendadas, más una decisión nueva, D-13: la batería de conducta es opt-in y sólo corre con `--behaviour`, con un test que lo verifica. La audiencia de la demo no la contestó: se asume el WG de DASH. La generación escribió `PHASE.md`, `TASKS.md` (12 tasks, todas `agent`) y las ADR 0075 a 0087, una por decisión. El proyecto no tiene `docs/arc42/`. La fase arranca ya.

## 2026-11-23 — 11 T-01: el lineal sale con el módulo

El spike ejecutó insert y replace de la 6ta con la API pública del dash.js 5.3.0 fijado, sin fork: 10 corridas, todas con el principal detenido en PRT (o en PRTA en un join) y de vuelta en el RT de la Table 57 dentro de tolerancia (±0,10 s estático, ±0,50 s live); seek atrás re-ejecuta, `@executeOnce` no. ADR 0075 se sostiene. dash.js no entrega el elemento en el evento (se lee de `getManifest()`), dispara el start una sola vez (el módulo corre la cola de §5.16.2.2 él mismo) y no re-despacha un `@status="update"` (leído, no medido). Hallazgo sobre la norma, de lectura y no de medición: §5.16.2.2.5 paso 1a mueve el playhead a RT y resetea QE, lo que leído literalmente re-ejecuta una inserción para siempre; el pseudocódigo de A.14.5 no lo hace, y el spike sigue A.14.5. Va al REPORT.

## 2026-11-23 — 11 T-02: esquema, población y check de los tests de conducta

`bin/check-behaviour.py` lee la población del catálogo del nivel 2: 76 criterios, 15 `NOT_VERIFIABLE` en `spec-source/behaviour/index.yaml`, 61 sin test (exit 1, la lista de T-04). `scenarios/schema.json` suma `criterion`, `aps` y `geometry`; `check-scenarios.py` sigue en 0 con sus 22 vectores. Suite de `bin/` verde (25 archivos); campaña de 24 mutaciones, 3 sobrevivieron y se cerraron con tests nuevos. R41.7 queda en el índice como dice ADR 0084, aunque una parte (overlay de video sin audio) sería observable hoy. Pendiente para el cierre: `scenarios/README.md`, `CLAUDE.md` y `SETUP.md` no nombran lo nuevo.

## 2026-11-24 — 11 T-03 a T-06 y la guarda de opt-in

- T-03: el harness de conducta (`--behaviour`, adaptador `sgai`, APS y beacons por rutas de Playwright, comparación en Python).
- T-04: 59 criterios con test y 17 `NOT_VERIFIABLE` (se sumaron R15.3, un MAY sin fixture admisible, y R4.5, que ningún documento conforme ejercita). El reloj de sesión arranca en el primer frame del principal. Se agregó un cache del contenido de prueba (UC-01 D1 pasa de 76 a 37 s). Corrida D-11 contra el esqueleto sin lógica de avisos: criterios 614 s con concurrencia 4, UC 5132 s con concurrencia 6, con la máquina cargada (load ~41 por un render ajeno). Todo FAIL salvo los MUST NOT que un Player inerte cumple (R4.7, R4.10), y declinaciones.
- T-10: test de opt-in (ADR 0087), 9 de 9 cortes en rojo.
- T-05: el lineal de la 6ta.
- T-06: resolución y selección no lineales. Lo que les falla queda clasificado: la máquina lenta (el principal reproduce a 0,3–0,99× del tiempo real, y por eso el reloj de sesión del harness va a pasar a avanzar con lo que se presenta) y defectos del harness y del comparador.
- Se cortó una corrida por el límite de 5 h de la cuenta (2026-11-24 00:33) y se retomó del árbol.

## 2026-11-24 — 11: cambio de método (pedido del líder del proyecto)

Desde T-07 en adelante: cada criterio se verifica por código (aserciones sobre el DOM, las cajas, los tiempos, los beacons), nunca mirando capturas, que quedan como archivo para una persona. El runner le devuelve al agente sólo un resumen ("N PASS" y, por FAIL, el criterio, lo esperado, lo observado y el path del log), y el detalle va a un archivo. De los documentos de la fase se lee sólo la sección de la task. Cada subagente toma una familia de criterios, no una task entera. Por qué: T-07 midió 154 llamadas y 44,8M tokens de entrada; 21 lecturas de capturas PNG y de documentos de la fase sumaron 2M caracteres, que se releyeron en cada paso, contra 408k de todas las salidas de Bash. Las dos corridas en curso (T-07 y la ronda 2 del harness) se pararon para retomarlas con este método.

Precisión del líder, el mismo día: verificación 100% por código. No se toman, guardan ni leen capturas en el loop de tests. Se borraron las 14 capturas de `tasks/T-07/screenshots/`, que habían entrado al commit de T-04, y el bloque de T-07 ya no pide una captura por token.

## 2026-11-24 — 11 T-05, T-06 y T-07 cerradas

T-07, en tres familias con el método nuevo y el reloj por presentación: layouts 104 PASS, pausa 48 PASS, relaciones con el lineal 38 PASS. Ningún FAIL es de la referencia, y no hizo falta cambiar el código. Lo que falla queda clasificado: los beacons son de T-08; el harness y el comparador tienen el `background`, la suspensión contada dos veces, el `on-top` contado como otra presentación y la acción que no se dispara por frame; y hay dos defectos de vector (R40.9-3 sin ventana en el borde de 6 s, R40.9-2 sin fixtures que dejen probar el supersede). T-05 y T-06 se dan por hechas con sus FAIL clasificados (la máquina lenta y el harness), y se vuelven a juzgar en la corrida entera de T-09.

## 2026-11-24 — 11 T-08 cerrada, y el instrumento afinado

- **Beacons no lineales:** el Tracking por candidato, el alcance de `@id` y nada después del fin del aviso.
- **Click:** no lineal y lineal, con un helper compartido (`sgai-click.js`).
- **Callback de fin del lineal:** ya no se pierde por el atraso de un tick (vectores de borde E12 y E13).
- **Número de presentación:** cada aviso lleva el suyo, así una imagen que se repite cuenta otra vez.
- **Harness:**
  - El comparador lee `svta:Tracking`: un beacon de más da FAIL.
  - Los beacons se miden desde el inicio observado de su aviso.
  - El click se dispara en el frame que le toca.
  - Nueva regla S-DOC: toda URL de documento a la que apunta un fixture está declarada.
  - Una selección que no elige ningún job da exit 2.
  - La suspensión y su vuelta cuentan como una sola presentación.
  - Hay tolerancia propia para el `from`.
- **Tests nuevos:** R13.3-4 y R6.5-3, que salen de los borradores de T-08a.

## 2026-11-26 — Fase 11 cerrada

`reference-player`, las 12 tasks hechas. La referencia es el dash.js 5.3.0 fijado, sin tocar, más un módulo nuestro con el lineal de la 6ta, el no lineal, el tracking y el click. La batería opt-in la juzga por código.

- **Medido al final:** 329 jobs, 1249 PASS, 62 FAIL, 70 NOT_VERIFIABLE. Ninguno de los FAIL es de la referencia. De los 62, 34 son de vectores o del instrumento, 23 tienen causa en la norma y 5 son inestables por la carga.
- **Tiempo:** la batería entera tarda 4 h 37 min con concurrencia 2 (8 h 53 min en serie).
- **Para el v13:** la lista de norma está en el REPORT, sección 4.

REPORT escrito. `context/` y `dist/` no se tocaron.

## 2026-11-27 — Fase 12 `reference-player-fixes`: diseñada, decidida y arrancada

El líder del proyecto pidió el 2026-11-26 una fase de fixes con lo aprendido en la 11, antes del v13, y decidió de a una las doce cuestiones de norma (N-1 a N-12, en `DESIGN.md`), con dos criterios que valen para toda la fase: donde DASH tiene un mecanismo nativo se usa en lugar de re-describirlo, y la fase no abre nada con el WG. Hallazgo del diseño: la v12.6 está 126 commits de `context/` atrás (anchor `924afcb`), así que cinco hallazgos del REPORT de la 11 ya estaban decididos y los absorbe el v13 (Y-1 a Y-5). Aprobó el plan el 2026-11-27 (*"Si vamos por A. Tenés mi ok para iniciar"*), con la medición del cierre acotada a los casos que la fase toca más controles lineales (D-7). Diez tasks; la fase arranca como 12.

## 2026-11-27 — 12 T-09: la guía IAB, de la v2.0 final fijada a un commit

ADR 0088–0106 escritas (una por decisión del diseño). T-09: `context/` cita la v2.0 (`1c3cfa6`, por línea), el paso 5 lee el commit fijado y se salta por hash (`step-inputs.py`, test nuevo), el mirror regenerado sin cambiar lo que exige `context/`, nota fechada en ADR 0001, 0002 y 0004. Verificado: el grep del borrador vacío (antes visto encontrar), gates de `context/` idénticos antes y después. Quedan para T-01 la cita por línea de R12.4 (exige re-fijar su regla) y la entrada del glosario con formatos que la v2.0 no tiene. Signaling y `pos` de AdCOM: nuestro texto no los toca.

## 2026-11-27 — 12 T-01: `context/` dice lo decidido

Un commit por decisión (N-1 a N-12 menos N-10, que no cambia la spec, más lo que dejó T-09). Nuevos: R1.7, R1.8, R1.9, R4.12, R6.8, R13.9, R16.3, R36.8; cambiados: R4.5, R6.5, R12.4, R12.5, R13.1, R13.3, R13.8, R16 (intro), R32.1, R34.6, R36.1, R40.9; retirado R13.7; UC-07 sólo legacy, UC-23 nuevo, variante `repeat` de UC-05; cuarta fila de "Deliberately open". Los 16 textos literales del diseño, verificados palabra por palabra por un script visto fallar. Gates de `context/` en 0; `--source` con los mismos 6 FAIL. `check-behaviour` y `check-scenarios` en 2 a propósito: hashes y 6 criterios nuevos sin test, que son de T-02.

## 2026-11-27 — 12 T-04: legacy es un Player de la 6ta

La clase `legacy` es ahora el dash.js fijado con el esqueleto de la referencia y sólo su familia lineal, con lo `svta` ignorado (ADR 0100). De los 18 FAIL legacy de la fase 11 quedan 2, de UC-14, que son del vector (el slate escrito como nada) y los cierra N-10. Tres mutaciones de batería y ocho unitarias, todas en rojo; el modo `sgai` da el mismo veredicto que en la fase 11 en la muestra.

## 2026-11-27 — 12 T-06: el formato de vectores

Campos y veredictos nuevos, con 35 mutaciones en rojo: `strength: should` y el veredicto `SHOULD_NOT_MET` (contado aparte, no cambia el exit), `element: alternative`, `sends_capabilities` y capacidad de sesión por clase (UC-13 y UC-19 pasan: 24 PASS), media con segmentos reales más largos que los declarados (medida con ffprobe: 2,200 s por segmento declarado de 2 s) y su marca `defective_media`, y un pin faltante sale exit 2. N-10 quedó en su lectura angosta (sólo el alternativo que no es List MPD); la amplia se consulta al líder.

## 2026-11-27 — 12 T-05: vectores mal escritos

UC-08 `mid` del overlay restaurado en 75 000 (de H.4-1 y UC-08), los clicks del ClickThrough de UC-11 como `clicks`/`destinations` (de K.3-1 y K.5), y el `scheme` en las oportunidades de UC-07, 08, 11 y 17 (los 29 NOT_VERIFIABLE pasan a PASS). Cada fix visto fallar al deshacerlo. Encontró una fila de H.7 que contradice a H.4-1 (para el v13) y tres FAIL más por carga (para T-07).

## 2026-11-27 — 12 T-02, familia lineal

Tests nuevos R1.7-1, R1.8-1, R1.9-1, R4.5-1/-2, R4.12-1 y el vector de UC-23; UC-07 sólo legacy; UC-14 y R40.6 con `element: alternative` y los campos `should`. Cada uno visto fallar con un mutante (o contra la referencia actual donde todavía no cumple) y pasar donde cumple. Lo que T-03 tiene que hacer pasar: marcar `alternative` (R40.6, UC-14, R1.9-1), alinear el vivo, y el `complete` del overlay sobre el slate de UC-14.

## 2026-11-28 — 12 T-02 cerrada: un test por decisión

Familia no lineal: R12.5-1 y R27.1 con los rectángulos; R36.1-1..3 y R36.8-1/-2; UC-08 con el pedido desde el inicio; R13.1-2/-3 (seek dentro del overlay), R13.3-4 (el borde), R34.6-4 (seek desde adentro y desde más allá del fin); R6.8 como regla de documento del nivel 2 con su negativo; S-REF valida el `scheme`; R16.3-1..3 (el reloj del slot de pausa, `repeat` por pasada, la secuencia). Cada test visto fallar con un mutante o contra la referencia actual. Estado final: `check-behaviour` (población 82, 0 sin cubrir) y `check-scenarios` (23 vectores) en 0; la suite de `bin/`, 30 de 30. Para T-03: UC-08 D1 (precarga de la pausa), R13.1-2/-3 y R34.6-4 (re-despacho en un seek interno), más lo de la familia lineal (marcar `alternative`, alinear el vivo, el `complete` de UC-14). Se cortó una vez por el límite de 5 h y se retomó del árbol.

## 2026-11-28 — 12 T-03: la referencia sigue lo decidido

Precarga de la pausa desde el inicio de la ventana (N-2), re-despacho en un seek interno sin pedir de nuevo (N-3), PRTA = PRT sin la tolerancia ad hoc (N-7), la alternativa en vivo con la demora del principal tal como se reproduce (N-9), marca `alternative` (N-10), y el `complete` del overlay sobre el slate de UC-14 (sus ventanas se resuelven mientras la alternativa se precarga). Targets: 119 PASS, 32 FAIL, 4 SHOULD_NOT_MET en HEAD → 155 PASS. Cada cambio revertido aparte vuelve a dar rojo sólo en sus tests. Regresión: los 6 legacy en PASS (UC-14 legacy también), 241 PASS y un inestable (UC-21 D3, a T-07), E1 y E3–E18 en PASS, suite de `bin/` 31 de 31. E2 retirado.

## 2026-11-28 — 12 T-07: inestables

Tres reglas del instrumento: un seek del principal es un stall (el reloj quieto, sin tope); el `delay` del APS corre en el reloj de sesión; el último cuadro del principal retenido mientras arranca otra presentación es una transición, con el tope de 1000 ms de un cambio en negro (decisión del coordinador bajo ADR 0103: lo que el Player retiene es implementación). UC-21 D3 y R40.3-2 D1 pasan 3 de 3 bajo la carga que los hacía fallar, y un atraso inyectado de 1 s sigue en rojo. UC-17 bajo carga extrema vence `@validFor` de verdad; R28.1-1, UC-08 y UC-12 no se reprodujeron. Suite de `bin/` 30 de 30, checks en 0.

## 2026-11-28 — 12 T-08: la medición

166 jobs sobre el código final, concurrencia 2, 3 h 28 min: 676 PASS, 2 FAIL, 13 NOT_VERIFIABLE (audio). De los 142 jobs que ya existían en la fase 11: 505 PASS / 49 FAIL / 32 NV → 581 / 2 / 13. Ningún FAIL de la referencia ni inestable. Los 2 FAIL eran el vector de R4.8 con la alternativa escrita como `ad`; un barrido encontró cuatro más. Corregidos los cinco (52 PASS) y una regla nueva en S-REF que lo detecta, vista encontrar los cinco antes del arreglo. Con eso: cero FAIL en lo medido.

## 2026-11-28 — Fase 12 cerrada

`reference-player-fixes`, las 10 tasks hechas. `context/` dice las doce decisiones de norma del líder (8 criterios nuevos, 12 cambiados, R13.7 retirado), cada una con su test visto fallar; la referencia las sigue; la guía IAB se lee de la v2.0 fijada; la batería quedó sin ruido (legacy como Player de la 6ta, formato con `alternative`, `should`, capacidades por clase y media defectuosa, vectores corregidos, el reloj sin contar seeks ni cuadros retenidos como presentado). Medido sobre lo que la fase tocó más controles: 166 jobs, 0 FAIL después de corregir cinco vectores con la marca vieja de N-10, que ahora detecta S-REF. `roadmap/major-build-v13` lista lo que recibe. REPORT escrito; nada pusheado.
