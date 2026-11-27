# Use Cases

> See [`02-actors.md`](02-actors.md) for the four-actor model
> (Publisher / ADS / APS / Player) and [`03-requirements.md`](03-requirements.md)
> for the requirements that ground these scenarios.

## Frame

Each use case describes a **scenario** (what happens in the playback
session) and the **expected behavior on each device class D1–D5**.
The Publisher's intent (rules) and the ad response (decided by the
ADS, presented to the Player by the APS as the resolution document)
are declared once per scenario; the per-device sub-sections describe
how the Player decides and what the user sees on each device class.
This structure mirrors how Publishers actually validate compliance:
they don't pick one device — they need a single scenario to be
deterministic across the heterogeneity of their viewer population.

The cases below are intentionally **agnostic to the specific MPD
constructs that will implement them**. Cases must remain valid
against multiple design alternatives. If a future design changes the
names of events, resolution documents or attributes, these cases
should still hold without rewriting. New use cases can be appended
as they surface; existing ones are not deleted, only marked
superseded if the design renders them obsolete.

**Quantity is not a cost here.** A case describing a scenario an
operator actually runs is evidence that this specification was
designed against the reality of operation rather than against a model
of it, so a case that surfaces from a real discussion is written down
when it surfaces rather than noted for later. What a case must be is
**real**: an invented scenario nobody runs teaches an implementer
nothing and costs every reader the time to find that out. The bar is
not how many cases there are — it is whether each one happened.

## Terminology

For external readers familiar with industry vocabulary:

| Industry term | Term in this doc |
|---|---|
| Pre-roll | UC-01 — Slot at start of session |
| Mid-roll | UC-02 — Mid-content slot |
| Post-roll | (out of scope — see "Out of scope") |
| Linear ad | An ad whose form takes over the primary content surface during a slot |
| Non-linear ad | An ad whose form is composited on top of the primary content during a slot |
| Ad pod / ad break | UC-06 — Multi-ad break |
| Click-through | UC-11 — ClickThrough activation |

## Device classes

The device classes D1 to D5 are defined in R3 of
[`03-requirements.md`](03-requirements.md), as combinations of the
capability axes of R29.1: how many video streams the device can decode
and composite at once, and whether it can composite an image or HTML
together with video. That table is the only definition. Codec
support and network conditions are not axes (OOS-12). Content
protection is not orthogonal in the same way, because on some devices
it changes how many decoders are available: the class a device belongs
to is the one it has in the session, with the primary content as it is
being played, and getting that right is the Player's (R29.10, UC-19).

## Coverage

Each scenario is specified against all five device classes. The
table below summarises, at a glance, the dominant Player behavior
each class exhibits in each scenario. It is a navigational aid, not
a substitute for the per-device sub-sections inside each UC.

| Scenario | Category | D1 | D2 | D3 | D4 | D5 |
|---|---|---|---|---|---|---|
| UC-01 Slot at start of session (pre-roll) | Linear | full-fidelity linear | linear (same) | linear on single decoder | linear on single decoder | linear on single decoder |
| UC-02 Mid-content slot (mid-roll) | Linear | full-fidelity linear | linear with optional pre-buffer | linear on single decoder | linear on single decoder | linear on single decoder |
| UC-06 Multi-ad break | Verification | full sequence | full sequence | full sequence on single decoder | full sequence on single decoder | full sequence on single decoder |
| UC-07 Legacy Player encounters new constructs | Cross-cutting | — | — | — | — | — |
| UC-11 ClickThrough | Interaction | reads carrier, fires click on activation | same | same | same | same |
| UC-12 Overlapping same-family windows + fallback | Selection | first window wins; the next window is attempted whenever an attempt produces no ad, including a document with no candidates or with none the device can render | same | same | same | same |
| UC-03 Coexisting overlay | Non-linear | highest-fidelity overlay | video overlay or side-by-side (if allowed) or skip | HTML or image overlay | image overlay | skip (graceful) |
| UC-05 Pause-triggered ad | Action-triggered | rich pause overlay | video pause overlay (if video form available) or skip | HTML or image pause overlay | image pause overlay | skip (graceful) |
| UC-04 Hybrid linear + overlay | Mixed | linear + overlay | linear + video overlay (if video form available) or linear only | linear + image/HTML overlay on top | linear + image overlay on top (HTML declined) | linear only (overlay skipped) |
| UC-10 Side-by-side / double-box (three-element R26) | Composition | three-element side-by-side (video or image/HTML ad + background element) | side-by-side declined (background element is a non-video surface) | side-by-side for image/HTML ad; declined for video ad | side-by-side for image ad; declined for video/HTML ad | side-by-side declined (no overlay surface) |
| UC-08 Overlay window crosses a pause-ad window | Composition | overlay swaps to pause-ad on pause, restores on resume | overlay swaps to video pause-ad if available, else pause-ad declined; overlay restores on resume | overlay swaps to HTML or image pause-ad, restores on resume | overlay swaps to image pause-ad, restores on resume | both opportunities declined gracefully |
| UC-09 One ad, ordered options across device classes | Worked example | side-by-side (video ad + background) — option 1 | full-screen takeover video — option 4 (image ad/background surfaces unrenderable) | L-shape image full-frame ad creative — option 2 (no second decoder for side-by-side) | L-shape image full-frame ad creative — option 2 (no HTML, no second decoder) | full-screen takeover video — option 4 (no overlay surface) |
| UC-13 One ad, Player-declared capabilities, APS resolves to one option | Worked example | side-by-side — option 1, emitted alone | full-screen takeover — option 4, emitted alone (non-video surfaces declared absent) | L-shape — option 2, emitted alone (HTML axis omitted, not relied on) | L-shape — option 2, after walking the full list it received (declared nothing) | full-screen takeover — option 4, emitted alone (no overlay surface) |
| UC-14 Non-linear ad over a replacement that is not advertising (window in the replacement's own presentation) | Composition | overlay composited over the slate (video on the second decoder, or image / HTML surface) | video overlay only — no non-video surface over video | image or HTML overlay composited over the slate | image overlay composited; HTML declined | declined — no overlay capability |
| UC-15 Publisher-restricted layouts forwarded to the APS | Selection | L-shape image — the APS chose within the forwarded set | lower-third declined, no allowed option renderable → skip | L-shape image | L-shape image | skip (graceful) — no allowed layout without an overlay surface |
| UC-16 Custom overlay inside a Publisher region (optional) | Selection | custom overlay inside the region, if the Player supports `custom` | skip (no non-video surface over video) | same as D1 | same as D1 | skip (no overlay surface) |
| UC-17 Non-linear window supersedes a linear break, kept as fallback | Mixed | L-shape image over the programme; break not played | break played — no allowed option renderable | L-shape image; break not played | L-shape image; break not played | break played — no overlay surface |
| UC-18 Squeezeback with the ad's audio during a sports lull | Presentation | video L-shape with the ad's audio if the device can switch the audio, else image L-shape, silent | video L-shape with the ad's audio if the device can switch the audio, else nothing | image L-shape, silent | image L-shape, silent | skip (graceful) |
| UC-19 UC-09 candidate on a device whose protected playback admits one decoder | Selection | walks the options as D3 while the content is protected: L-shape image — option 2 | — | — | — | — |
| UC-20 One ad with AdChoices disclosure on three devices | Presentation | web player: the icon, and a click opens the link | — | Smart TV: the icon, and a remote button shows the URL on screen | same as D3 | set-top box: a device-native indicator, and a remote button shows the URL |
| UC-21 VOD rewind over an overlay window, and a seek into it | Timing | presented again on each entry, resolved anew; once only when declared; a late entry from the first candidate, or at the offset when declared | skip (no image surface over video) | same as D1 | same as D1 | skip (no overlay surface) |
| UC-22 Linear mid-roll inside an overlay window, no relation declared | Mixed | overlay suspended during the break, resumed after it in the same execution | skip (no image surface over video); break played | same as D1 | same as D1 | skip (no overlay surface); break played |
| UC-23 Third-party ad whose media runs longer than declared | Timing | each ad ended at its declared duration; the next starts on time | same | same | same | same |

Per R3, "skip the opportunity" is always a valid outcome and not a
failure: when no candidate has a renderable form on the target
device, the Player declines the slot and continues with the primary
content uninterrupted. The same continuity guarantee holds at
runtime: an option whose resource fails its first request is not
satisfiable, and the Player moves to the next option (per R5.9); if an
accepted ad fails after it has begun rendering — a decode error, a
mid-ad network loss — or its candidate is malformed, the Player aborts
that ad; when nothing of the attempt was rendered, the
attempt produced no ad and R20.1 governs what follows, and otherwise
the primary content continues uninterrupted (per R1.4). An ad that
degrades the primary content while it plays is ended the same way
(per R1.6).

## Scenarios

### Out of scope

The following scenarios are deliberately not covered by this document:

- **Server-side ad insertion / stitching (SSAI / SSR)** — the
  foundation phase covers client-side ad rendering only.
- **Post-roll slots** — candidate for a future phase.
- **Ads rendered outside the video surface** (menu, home-screen,
  screen saver and companion ads) are out of scope for this
  specification: see OOS-9 in [`03-requirements.md`](03-requirements.md).

### UC-01 — Slot at start of session (pre-roll)

**Scenario:** The user starts playback of a piece of content. The
Publisher has declared an ad opportunity at the beginning of the
playback session, before the primary content begins. A linear ad is
presented; when it completes, the primary content starts playing.
The underlying DASH mechanism — `InsertPresentation` or
`ReplacePresentation` — is a Publisher decision per content type
(VOD vs live) captured in
[`05-dash-linear-interfaces.md`](05-dash-linear-interfaces.md). Each
use case below references the industry-standard term where applicable
(pre-roll, mid-roll, etc.) so external readers find their bearings.

**Publisher intent:**
- Linear forms allowed (the ad takes over the screen).
- Non-linear forms not allowed for this slot — the Publisher
  wants a clean handoff from ad to primary content.
- Maximum slot duration is bounded.

**Ad response:**
- One or more candidates eligible for this slot.
- Each candidate carries a video form. Every device class renders a
  linear video ad on its one decoder, and a linear candidate carries
  no image or HTML form as a fallback. Each ad has its own intrinsic
  duration declared by the ADS; the actual rendered stream length
  governs R4 enforcement, and an ad that would overrun the cap is
  played and cut at the cap (R4.2).
- The candidates appear in document order across the slot, and the
  presentation options within a candidate appear in document order.

**Expected behavior per device class:**

#### D1

- **Player decision:** reads the Publisher's slot rules
  (linear-only, bounded duration). Selects the first
  renderable candidate following document order, and renders its
  first satisfiable option (video form) on one of the decoders. R4 is
  enforced at playback (the Player stops at the slot cap if the
  rendered stream length reaches it). The extra decoder and overlay
  surfaces are not exercised here because the slot is linear-only.
- **What the user sees:** the session starts. Before the primary
  content begins, the user sees a full-screen ad of bounded
  duration. When the ad completes, the primary content starts from
  its first frame.

#### D2

- **Player decision:** same as D1. The absence of non-video overlay
  capability does not change behavior here because the slot is
  linear-only.
- **What the user sees:** same as D1.

#### D3

- **Player decision:** selects the first renderable
  candidate following document order. Plays the candidate's video
  form on the single decoder, then reuses the same decoder for the
  primary content. This is feasible because a linear ad and the
  primary content do not need to play concurrently — they are
  sequential. R4 is enforced at playback.
- **What the user sees:** same as D1 and D2 — a full-screen ad
  before the primary content starts.

#### D4

- **Player decision:** same as D3.
- **What the user sees:** same as D3.

#### D5

- **Player decision:** same as D3. Linear ads are sequential, not
  concurrent; they do not need overlay capability or a second
  decoder.
- **What the user sees:** same as D3.

### UC-02 — Mid-content slot (mid-roll)

**Scenario:** While the user is watching the primary content, the
Publisher has declared an ad opportunity at a chosen point inside
the primary timeline. A linear ad is presented at the slot position;
on completion, primary content resumes. Whether the slot consumes a
bounded span of the primary timeline (`ReplacePresentation`) or
leaves it intact and resumes at the same point
(`InsertPresentation`) is a Publisher decision captured in
[`05-dash-linear-interfaces.md`](05-dash-linear-interfaces.md).

**Publisher intent:**
- Linear forms allowed: the ad takes over the screen, replacing a
  bounded span of primary content.
- Non-linear forms not allowed for this slot.
- Maximum slot duration is bounded.

**Ad response:**
- One or more candidates eligible for this slot.
- Each candidate carries a video form. Every device class renders a
  linear video ad on its one decoder, and a linear candidate carries
  no image or HTML form as a fallback. Each ad has its own intrinsic
  duration declared by the ADS; the actual rendered stream length
  governs R4 enforcement, and an ad that would overrun the cap is
  played and cut at the cap (R4.2).

**Expected behavior per device class:**

#### D1

- **Player decision:** reads the Publisher's slot rules at the
  slot position. Selects the first renderable candidate
  following document order, and renders its video form on one of the
  decoders. Transitions playback from primary to ad and back. The
  second decoder may be used to pre-buffer the ad while the first
  finishes the last frames of primary, but this is a Player
  implementation detail with no impact on the Publisher's rules.
  R4 is enforced at playback.
- **What the user sees:** while watching the primary content,
  playback transitions to a full-screen ad of bounded duration,
  then transitions back to the primary content at (or near) the
  slot position.

#### D2

- **Player decision:** same as D1. Slot rules are device-agnostic;
  the Publisher does not declare different rules for D2 than for
  D1. The second decoder may be used to pre-buffer the ad, same as
  on D1.
- **What the user sees:** same as D1 — a clean mid-content slot.
  No overlay is shown; this device cannot composite non-video
  content on top of video, but linear ads do not need that
  capability.

#### D3

- **Player decision:** selects the first renderable
  candidate following document order. Plays the candidate's video
  form on the single decoder, sequentially with the primary content
  (primary stops, ad plays, primary resumes). R4 is enforced at
  playback.
- **What the user sees:** same as D1 and D2.

#### D4

- **Player decision:** same as D3.
- **What the user sees:** same as D3.

#### D5

- **Player decision:** same as D3.
- **What the user sees:** same as D3.

**Trick-play variant (playback speed != 1x):** the viewer is watching
at 1.5x or 2x when the mid-content slot triggers. The ad renders at the
same speed as the primary content (per R19), so its wall-clock time on
screen is `duration / playback_speed` — a 10 s ad played at 2x occupies
5 s of wall-clock. The slot cap (R4) and the beacon schedule (R13)
operate on the presentation timeline, not on wall-clock, so neither
changes with the playback speed.

### UC-03 — Coexisting overlay

**Scenario:** The Publisher has declared an ad opportunity that
runs *on top of* the primary content without interrupting it. The
primary continues to play; an overlay is composited over it for a
bounded duration, then disappears. This is the central scenario for
non-linear ads and the one where the heterogeneity of devices
matters most: per R3, the Player walks the candidate's presentation
options in document order and renders the first option (form +
layout) it can satisfy.

**Publisher intent:**
- Non-linear forms allowed.
- Allowed layouts for this slot are restricted to a subset declared
  by the Publisher (e.g. `overlay-lower-third`, `overlay-corner`,
  `squeezeback-l-shape-upper-left`, `squeezeback-double-box`).
  `squeezeback-double-box` may or may not be in the allowed set; this
  matters for the D2 sub-section.
- Maximum overlay duration is bounded.
- At most one overlay is on screen at a time (R22); the slot declares
  no concurrency limit of its own.

**Ad response:**
- One or more candidates eligible for this slot.
- Each candidate carries multiple renderable presentation options —
  typically a video form, an image form, and an HTML form — as an
  ordered list, where document order is the preference order.
- The ADS is unaware of the device class; it returns the same
  multi-option candidates for every viewer.
- A candidate's presentation option MAY be a partial-screen layout.
  Two distinct partial-screen layouts can appear, and they are modelled
  differently:
  - **L-shape / squeezeback (the "L-box")**: a layout with **two
    on-screen elements** — a single full-frame ad creative in the
    background and the shrunk primary content composited on top of it
    (the "L" is the band of the full-frame creative that stays visible
    around the shrunk primary content, commonly the side and / or
    bottom). The ad creative is one URL the ADS supplies (image, video,
    or web/HTML) and **always** occupies the whole frame; there is no
    separate third filler element, because the ad creative is itself the
    background (per R27). The media type of the full-frame ad creative
    determines which device class can composite the layout: a **video**
    creative needs two concurrent decoders (the background creative plus
    the shrunk primary content); an **image / HTML** creative needs one
    decoder (the shrunk primary content) plus an image / HTML surface for
    the background.
  - **Side-by-side / double-box**: a layout with **three on-screen
    elements**: the shrunk primary content and the ad sit next to each
    other in two separate boxes, and the two together leave bands /
    margins uncovered, so a third **background element** (a still image,
    never a video and never a web/HTML surface) fills the uncovered
    region (per R26). The media type of the ad determines which device
    class can composite it: a video ad needs two decoders (the primary
    content plus the ad video) plus an image surface for the background;
    an image / HTML ad needs one decoder (the primary content) plus an
    image / HTML surface for the ad and an image surface for the
    background.

**Expected behavior per device class:**

#### D1

- **Player decision:** reads Publisher slot rules (allowed
  layouts, duration cap). Selects a candidate whose
  presentation options conform to the allowed layouts and are
  renderable on this device, following document order.
  For the selected candidate, per R3, walks the presentation options
  in document order and renders the first option (form + layout) it
  can satisfy. On D1 every form is renderable, so the choice follows
  document order. Composes the chosen form on top of the primary content
  using HTML/CSS layout primitives (per R10). R4 (the duration cap)
  is enforced at playback: the overlay is removed when the rendered
  display reaches the cap.
- **What the user sees:** the primary content keeps playing
  uninterrupted. At the configured position, an overlay appears on
  top of the primary content for the declared duration, then
  disappears. The user sees the highest-fidelity form available
  (typically the HTML or video rendering).

#### D2

- **Player decision:** selects a candidate whose presentation
  options conform to the allowed layouts and are renderable on this
  device, following document order. For the selected candidate, walks
  the presentation options in document order. The video form
  can be composited on top of the primary using the second decoder
  — this *is* possible on D2 (the device cannot composite non-video
  content on top of video, but it can composite video on video).
  If the candidate's highest-priority form is video, the Player
  picks it and renders it as an overlay on top of the primary using
  the second decoder. If the candidate offers only HTML or image
  forms, those are not renderable (D2 cannot composite non-video
  surfaces on top of video); side-by-side remains an option if the
  Publisher allows it (the video form placed in a non-overlapping
  screen region). Per R3, "decline the opportunity" is a valid
  graceful fallback if nothing renders.
- **What the user sees:** the typical case is a video overlay
  composited on top of the primary content for the declared
  duration. Alternative outcomes: side-by-side (primary shrinks
  to one side, ad video plays in the other) if the first satisfiable
  presentation option is a video form in a side-by-side layout;
  nothing, if neither overlay-video nor side-by-side is
  satisfiable for any candidate. The primary content keeps playing
  in all cases.

#### D3

- **Player decision:** selects a candidate following document order.
  For the selected candidate, walks the presentation options in
  document order and (per R3) skips the video form because rendering
  it concurrently with the primary would require a second decoder
  this device lacks. Picks the HTML form (or the image form, if HTML
  is unavailable for that candidate). Renders the chosen form via the
  HTML/CSS layer on top of the primary content.
- **What the user sees:** the primary content plays without
  interruption. At the configured position, an overlay appears on
  top of the primary content, rendered via HTML or as a static
  image, for the declared duration, then disappears.

#### D4

- **Player decision:** selects a candidate following document order.
  For the selected candidate, walks the presentation options in
  document order: skips the HTML form
  (this device cannot render HTML on top of video), skips the
  video form (this device has only one decoder), picks the image
  form (which it can render via the image overlay surface). If the
  only renderable form on the selected candidate is HTML or video,
  per R3 the candidate is skipped and the Player tries the next
  one; if no candidate has a renderable form, the Player declines
  the opportunity entirely.
- **What the user sees:** the primary content plays uninterrupted.
  At the configured position, a static image banner appears on top
  of the primary content for the declared duration, then
  disappears. The user does not see the HTML version even though
  the ADS returned one — that is invisible to the user and to the
  Publisher's rules.

#### D5

- **Player decision:** reads slot rules. For each candidate, walks
  the presentation options and finds none renderable: HTML needs an HTML overlay
  surface, image needs an image overlay surface, video needs a
  second decoder for concurrent rendering — the device has none of
  these. Side-by-side is also unavailable on D5 because it
  requires a second decoder. Per R3, the Player declines the
  opportunity entirely and continues with the primary content
  uninterrupted.
- **What the user sees:** nothing. The primary content keeps
  playing without interruption. No overlay is rendered.

**Playback speed:** if the primary content plays at a speed other than
1x when the overlay triggers, the overlay renders at that same speed and
its wall-clock on-screen time is `duration / playback_speed` (per R19);
the duration cap (R4) and the beacon schedule (R13) stay on the
presentation timeline.

**Audio:** the window does not allow the ad's audio, so on every class
the programme's audio keeps playing under the overlay and the ad is
silent (per R41.3).

**Verification:** the candidate carries one verification resource. D1
runs the vendor's SDK and hands it the resource, the creative's
identifier when the candidate carries one, and the overlay's region
(per R44.3, R23.2); a Player that runs no SDK renders the same overlay
and ignores the resource. D5 skips the candidate as above.

**Degradation:** on D2 the video overlay makes the primary content drop
below its expected frame rate. The Player ends the overlay, fires the
failure beacon the candidate carries, and the programme continues
(per R1.6, R42).

**Dismissal:** when the slot is dismissible and the viewer dismisses the
overlay, the Player fires the dismissal beacon the candidate carries,
and no beacon scheduled after it (per R35, R42).

### UC-04 — Hybrid linear + concurrent overlay

**Scenario:** The Publisher has declared a mid-content slot
where the ad experience is hybrid: a linear ad takes over the
screen *and* a non-linear overlay is composited on top of it
during the same break. The two portions belong to the same break
but are independently selected.

**Publisher intent:**
- Linear forms allowed for the take-over portion.
- Non-linear forms allowed concurrently with the linear ad, with
  a restricted layout set (e.g. `overlay-lower-third` only — no
  squeezeback on top
  of a linear ad).
- The overlay window declares that it is composited **on top** of the
  linear break (R40.5). The composition is intended, and the
  declaration is what says so: without it a Player of this
  specification plays the break and presents the overlay only over the
  primary content (R40.4).
- Maximum break duration is bounded.

**Ad response:**
- A linear candidate (or several, in document order) for the take-over
  portion of the break.
- A non-linear candidate (or several, in document order) for the
  overlay portion. Non-linear candidates carry multiple
  renderable presentation options.
- The two responses are independent: the ADS does not
  cross-reference one against the other.

**Expected behavior per device class:**

#### D1

- **Player decision:** reads slot rules — linear allowed, overlay
  declared on top of it with a restricted layout set.
  Validates linear candidates against the linear rules and overlay
  candidates against the overlay rules independently. Selects one
  of each. Plays the linear ad while compositing the overlay on
  top — using a second decoder for the overlay video form, or an
  HTML surface for the HTML form, both available on D1.
- **What the user sees:** a linear ad plays full-screen, and
  during the linear ad a banner overlay is rendered on top of it
  (e.g. branding tied to the same campaign or a different brand
  entirely, depending on what the ADS returns for each portion).

#### D2

- **Player decision:** the linear portion is satisfied normally
  (one decoder for the linear ad). The overlay portion: if the
  overlay candidate has a video form, the Player can composite it
  on top of the linear ad using the second decoder — this is
  exactly the video-on-video case D2 supports. If the overlay
  candidate only offers HTML or image forms, those cannot be
  composited (D2 does not support non-video overlays on top of
  video), and the overlay portion is declined per R3 while the
  linear ad still plays. Side-by-side does not apply during a
  linear ad take-over.
- **What the user sees:**
  - Overlay candidate has video form: a linear ad plays full-screen
    with a smaller video overlay composited on top of it (e.g.
    branding tied to the campaign) for the declared duration.
  - Overlay candidate has only HTML/image forms: D2 cannot composite
    non-video surfaces on top of video, so the overlay portion is
    declined per R5/R3 while the linear ad still plays. The user sees
    a full-screen linear ad of bounded duration with no overlay on
    top; on completion, primary content resumes.

#### D3

- **Player decision:** for an L-shape / squeezeback option, the layout
  composes two elements — the full-frame ad creative in the background
  and the shrunk primary content on top of it — per R27 (a layout /
  presentation option per R5). The device can satisfy it only when it
  can composite both under the decoder-and-surface budget of R27.3. When
  the full-frame ad creative is an image or HTML surface, this is one
  decoder for the shrunk primary content plus an image / HTML surface for
  the background creative, which a single-decoder image/HTML-capable
  device (D3) can satisfy; if the full-frame ad creative is **video** the
  layout needs two concurrent decoders and is not satisfiable on D3. A
  separate HTML or image overlay *on top of* the linear ad's video is
  **also satisfiable**, and for the same arithmetic. During an
  alternative presentation the base specification does not run two
  presentations at once — it changes which access engine outputs
  media: *"For the duration of the alternative media presentation, the
  alternative access engine outputs media to the media engine, while
  the main client will be paused or be in a listen mode"*, and an
  access engine in listen mode *"does not output media to the media
  engine"* (ISO/IEC 23009-1:2026 §4.2). The linear ad occupies the one
  decoder the primary content has just stopped using. The budget is one
  decoder plus one overlay surface — the same budget declared
  satisfiable for the L-shape in the sentence above — and D3 has
  both.
- **What the user sees:** either the L-shape (the shrunk primary content
  composited on top of a full-frame image / HTML ad creative that fills
  the rest of the frame) if that option is offered and satisfiable, or —
  if only a top-of-video overlay option exists — a full-screen linear ad
  with an image or HTML overlay composited on top of it.

#### D4

- **Player decision:** same reasoning as D3, except this device
  cannot render HTML. An L-shape / squeezeback option (two elements
  per R27, a layout / presentation option per R5) is satisfiable when
  the full-frame ad creative is an **image** (one decoder for the shrunk
  primary content plus an image surface for the background creative); an
  HTML full-frame creative is not (D4 cannot render HTML), and a video
  full-frame creative is not (it would need two decoders). A separate
  **image** overlay *on top of* the linear ad's video is satisfiable on
  the same arithmetic as D3 — the linear ad holds the one decoder the
  primary content released (§4.2), leaving one image surface free. An
  **HTML** overlay is declined, and for a real device property rather
  than a decoder count: D4 does not render HTML on top of video.
- **What the user sees:** either the L-shape (the shrunk primary content
  composited on top of a full-frame image ad creative that fills the
  rest of the frame) if that option is offered and satisfiable, or — if
  only a top-of-video overlay option exists — a full-screen linear ad
  with an image overlay composited on top of it, or no overlay at all
  when the only option offered is an HTML one.

#### D5

- **Player decision:** the linear portion plays normally. The
  overlay portion is declined (no overlay capability of any kind).
- **What the user sees:** a linear ad full-screen, no overlay on
  top.

**Notes / open questions:**
- Resolved: cross-portion linkage is out of scope (OOS-8). The
  Publisher declares no constraint between the linear and the
  overlay portion, and exclusivity between them is obtained from
  the ADS, which already owns competitive separation (R2). The
  reasoning, including why the APS is not the answer either, is in
  ADR 0016.
- ~~Whether D3 / D4 must always decline the overlay portion of a
  hybrid break.~~ **Answered**: they must not. The question assumed a
  budget of two decoders where the base specification uses one; the
  device classes above now state the correct arithmetic, and the
  reasoning is recorded in ADR 0012.

### UC-05 — Pause-triggered ad

**Scenario:** A window is defined during which, if the user pauses,
an overlay ad is allowed. The window starts at a specified time and
ends at a specified time. Outside the window, pause does not trigger
any overlay. While the window is active and the user is paused, the
overlay is composited on top of the paused primary frame; when the
user resumes playback, the overlay is dismissed and the primary
content continues from the paused position.

**Publisher intent:**
- Define a window of validity (start time, end time) during which
  a pause by the user permits an overlay ad. Outside the window,
  pause permits no overlay.
- The overlay, when permitted, appears on top of the paused
  primary frame.
- Allowed layouts typically include full-screen image, HTML, and
  possibly video over the paused frame.
- No maximum display duration: a pause slot has no declared duration
  for a cap to bound, and the viewer ends it by resuming (R4, R31).

**Ad response:**
- Candidates with one or more renderable presentation options (image,
  HTML; optionally video), as an ordered list whose document order is
  the preference order, for the pause-triggered slot.

**Expected behavior per device class:**

#### D1

- **Player decision:** if the user pauses inside the
  Publisher-declared window of validity, the Player applies the
  slot rules and selects a renderable candidate following document
  order. For the selected candidate, per R3,
  walks the presentation options in document order. Because the primary is paused
  (no concurrent decoding needed for the primary), even
  single-decoder devices can render a video form here — but on D1
  the second decoder is also available. Renders the chosen form on
  top of the paused primary frame. When the user resumes playback,
  dismisses the overlay. If the user pauses outside the window of
  validity, no overlay is shown.
- **What the user sees:** the user pauses playback. The paused
  frame remains on screen, and an overlay ad appears on top of it
  (typically the highest-fidelity form available — HTML, image, or
  video over the paused frame). When the user resumes playback,
  the overlay is dismissed and playback continues from the paused
  position.

#### D2

- **Player decision:** the primary is paused, which leaves the
  primary decoder holding the paused frame. The second decoder is
  free to render an ad video on top of the paused frame — this is
  the video-on-video case D2 supports. If the pause-ad candidate
  has a video form, the Player picks it and renders it as an
  overlay. If the candidate only offers HTML or image forms, those
  cannot be composited (D2 does not support non-video overlays);
  per R3, the Player declines the pause-ad opportunity.
- **What the user sees:**
  - Candidate has video form → an ad video plays on top of the
    paused frame for the declared duration, dismissed on resume.
  - Candidate has only HTML/image forms → nothing; the paused
    frame stays on screen until the user resumes.

#### D3

- **Player decision:** selects a candidate following document order.
  Walks the presentation options in document order. The video form would need a decoder, and the
  primary's decoder is currently holding the paused frame. The
  Player MAY re-task it: releasing the primary content and restoring
  it at the suspended position is a pause (R37). The image and HTML
  forms are renderable on top of the paused frame via the HTML/CSS
  layer without touching the decoder. This walk-through takes the
  conservative route and picks the highest form that needs no
  decoder — HTML, or image if HTML is not available for the selected
  candidate — which is one conformant choice among two.
- **What the user sees:** an HTML or image overlay on top of the
  paused frame, dismissed on resume.

#### D4

- **Player decision:** same logic as D3, but HTML is not
  renderable on this device. Walks the presentation options in document order and picks the image form.
  If the only renderable form is HTML or video, per R3 the
  candidate is skipped and the Player tries the next one; if no
  candidate has a renderable form, the Player declines the
  pause-ad opportunity.
- **What the user sees:** a static image overlay on top of the
  paused frame, dismissed on resume.

#### D5

- **Player decision:** no overlay capability of any kind. Per R3,
  declines the pause-ad opportunity entirely.
- **What the user sees:** nothing. The paused frame stays on
  screen until the user resumes; no ad is rendered.

**Live-content variant (presentation-time freeze):** the content is
live and the viewer pauses inside the pause-ad window. The Player's
presentation time freezes inside the window while the live edge keeps
advancing in wall-clock time; the window is anchored to the frozen
presentation time, so the pause-ad stays admissible for as long as the
viewer remains paused (per R25.1). On resume the pause-ad is dismissed
(per R16). If the Player then jumps to the live edge, that jump is a
Player action after the resume, outside the pause-ad window. This
variant applies across device classes on top of each class's D1–D5
rendering behavior above.

**`repeat` variant (one image candidate):** the resolution document
carries a single image candidate with a declared duration of 30 s
(R19.3) and beacons at 0, 15 and 30 s of its presentation, and declares
`repeat` (R32.1); the viewer stays paused for 70 s. The image has no
media timeline of its own, so the Player times it on one that starts
when the image is first rendered and advances with the wall clock while
it is on screen (R16.3). The candidate is presented in three passes,
starting at 0, 30 and 60 s of the pause; each pass is a new
presentation of the candidate, and its beacons fire again, measured
from the start of that pass. The viewer resumes 10 s into the third
pass: the image is removed (R16.1), and of that pass only the beacon at
0 s has fired (R13.3). This applies on every class that renders an
image pause ad (D1, D3, D4); D2 and D5 skip the opportunity, as above.

**Notes / open questions:**
- Resolved: the Player may resolve a pause opportunity ahead of the
  pause, within an offset the Publisher declares or, when it declares
  none, the base specification's default of 60 seconds before the
  window starts, and the resolution declares how long it keeps (R36). The latency-versus-freshness
  trade-off belongs to the APS, which chooses it per resolution.
- Resolved: a single-decoder device (D3, D4) may re-task the decoder
  to play a video form, because a pause is what the viewer
  experiences and not how the Player achieves it (R37). A Player
  that leaves the primary content and restores it at the position it
  was suspended at has paused. The device classes above describe the
  conservative choice, which remains conformant; it is no longer the
  only one.
- Resolved: D2 has video-on-video composition capability (see
  Device classes), so on D2 the pause-ad's video form is the
  renderable option; non-video forms (HTML/image) remain
  non-renderable on D2 in this scenario.

### UC-06 — Multi-ad break

**Scenario:** The Publisher has declared a mid-content slot that
is filled by several ads played back-to-back, with no primary
content between them. After the last ad in the sequence, the
primary content resumes.

**Publisher intent:**
- Linear forms allowed.
- Maximum total break duration is bounded; the Publisher does
  not prescribe how many ads fit inside, only that the sum cannot
  exceed the cap.

**Ad response:**
- The Publisher declares the break with a duration cap. How many
  ads run inside is an ADS-only decision — the Publisher does not
  express a preference on N. The ADS optimises for revenue across
  the slot by applying its competitive separation, frequency
  capping, and ordering logic.
- An ordered sequence of N candidates that together fill the break.
- Each candidate has its own duration.

**Expected behavior per device class:**

#### D1

- **Player decision:** reads slot rules. Plays each candidate in
  order, switching the decoder source between ads. The second
  decoder may be used to pre-buffer ad N+1 while ad N is playing,
  but this is a Player implementation detail. R4 is enforced at
  playback: when the cumulative sequence duration reaches the break
  cap, the Player stops, even if the in-progress ad has not
  finished.
- **What the user sees:** a break plays as a sequence of N ads
  back-to-back, with no primary content between them. After the
  last ad, the primary content resumes.

#### D2

- **Player decision:** same as D1. The break is linear-only, so
  the absence of non-video overlay capability does not change
  behavior.
- **What the user sees:** same as D1.

#### D3

- **Player decision:** same logic as D1, but the single decoder is
  reused sequentially across the ads and the primary content. No
  pre-buffering of ad N+1 while ad N plays — the device does not
  have a second decoder for that.
- **What the user sees:** same as D1.

#### D4

- **Player decision:** same as D3.
- **What the user sees:** same as D3.

#### D5

- **Player decision:** same as D3.
- **What the user sees:** same as D3.

**Notes:**
- The Player's behaviour when the sequence's total duration exceeds
  the Publisher's declared cap is governed by **R4** in
  [`03-requirements.md`](03-requirements.md): the cap is Publisher-declared
  and the Player enforces it by cutting at the cap, even mid-ad. This
  default applies to UC-06's multi-ad break the same way it applies
  to single-ad slots. Alternative overflow policies (skip the break
  entirely, trim-clean to the previous ad boundary, fail-closed) are
  not the default and would have to be opt-in policies declared by
  the Publisher on the slot — out of scope for the foundation
  phase.

### UC-07 — Legacy Player encounters new constructs

**Scenario:** A Player implementation that predates this proposal
receives a manifest that uses the new SGAI mechanisms — for example,
a non-linear ad opportunity declared via a new event type, or a
modified presentation construct. The legacy Player has no awareness
of the new semantics. This is the cross-cutting backward-
compatibility scenario that any of UC-01..UC-06 may degrade to when
the viewer's Player predates the proposal.

**Publisher intent:** the Publisher has declared an ad
opportunity (any of UC-01..UC-06) intending it to be honored where
possible. The legacy Player cannot honor it.

**Ad response:** not exercised in this scenario. The legacy Player
never reaches the APS resolution step (and the ADS is never
consulted) because it does not recognize the construct that would
trigger the request.

**Expected behavior** of the **Legacy Player** (uniform across device
classes D1..D5; a Player of this specification facing the same
constructs is UC-17's subject):

- **Player decision:** the Player encounters an unrecognized event
  type or construct in the manifest. Under the base rules for
  unrecognised constructs the legacy Player skips the unknown construct
  and continues playing the primary content as if it were not present
  (R1 places every construct where this holds; DR-8). The new proposal
  achieves this by expressing all new mechanisms via MPEG-DASH 6th
  edition extension points whose normative semantics already let a
  non-conforming Player ignore them silently. The legacy Player's
  own behaviour is therefore always skip-and-continue; it has no
  knowledge of the SGAI construct and cannot do anything else.

  What the legacy Player skips depends on what the **Publisher**
  authored for the opportunity, and the Publisher's choice is
  **content-dependent**:

  - **Live / real-time content** → the Publisher MAY author a
    **standard linear break by replacement** over the same span as the
    SGAI window, and declare on the window that it **supersedes** the
    break (R40). Live content cannot be held to *insert* a break —
    the base forbids the insertion event on a dynamic MPD (*"The event
    shall not appear if the MPD type is "dynamic""*, §5.16.3) — but a
    replacement does not hold it: *"This event can be used with both
    static and dynamic MPDs"* (§5.16.4), and while it plays the main
    presentation's playhead keeps moving, so playback returns to the
    live timeline when it ends. A replacement over a stretch of the
    programme is how a linear ad already runs in live. The legacy
    Player skips the SGAI window and plays the replacement break; a
    Player of this specification presents the window and executes the
    break only when the window presents no ad (UC-17). Without that
    break authored, the opportunity is an expected loss on the legacy
    Player, which keeps playing the live edge.
  - **Non-live / VOD content** → the Publisher MAY (and SHOULD, where
    monetising the opportunity matters) author a **standard linear
    break** over the same span as the SGAI window, using only baseline
    MPEG-DASH 6th edition constructs that a legacy Player already
    renders, and declare on the window that it **supersedes** the break
    (R40). The legacy Player skips the SGAI window it does not
    understand and plays the standard break it does understand, so the
    opportunity is still monetised instead of lost. A Player of this
    specification presents the window and does not execute the break,
    and executes the break after all when the window presents no ad
    (UC-17). Because VOD is not bound to a live edge, inserting a
    standard break costs no real content.

  The Publisher cannot detect a viewer's Player version from the
  manifest (see Notes), so the standard-break fallback, where it is
  authored, is authored unconditionally. The supersede declaration is
  what keeps a
  Player of this specification from presenting both the break and the
  non-linear ad; without it, that Player plays the break and presents
  the window only over the primary content (R40.4).
- **What the user sees:**
  - No standard-break fallback authored → the primary content plays
    uninterrupted, no ad is rendered, and no error surfaces.
  - A standard-break fallback authored → the legacy Player plays the
    standard linear break (the fallback the Publisher authored), then
    resumes the primary content — where it was, on VOD with an
    insertion, or at the live timeline, on a replacement; no error
    surfaces.

Behavior does not vary across device classes because the
graceful-degradation outcome depends on Player version and on what the
Publisher authored, not on device hardware capabilities. A device with
rich rendering caps running a legacy Player produces the same outcome
as a worst-case device running a legacy Player. What the content type
decides is which break can be authored: a replacement in live, an
insertion or a replacement on VOD.

**Notes:**
- This scenario is the cornerstone of the proposal's extensibility
  contract. Any new construct that the proposal introduces MUST be
  expressible via extension points that produce this outcome on
  legacy Players. New mechanisms that would require a fork of
  MPEG-DASH semantics, or that would error on legacy Players, are
  out of scope (R1).
- The Publisher cannot detect from the manifest whether a viewer's
  Player is legacy or current. An opportunity with no fallback authored
  that falls through to UC-07 is therefore an expected loss, not an
  error. The Publisher MAY avoid the loss by authoring a standard
  linear break as the legacy fallback (using baseline constructs a
  legacy Player renders: a replacement in live, an insertion or a
  replacement on VOD) and declaring that the SGAI window supersedes
  it: a Player of this
  specification takes the SGAI path and a legacy Player plays the
  standard break, so the opportunity is monetised in both cases.

### UC-08 — Overlay window crosses a pause-ad window

**Scenario:** An overlay (per UC-03) is being shown to the viewer
when the viewer pauses primary playback, and the pause occurs
inside a Publisher-declared pause-ad window (per UC-05). The
pause-ad takes priority over the overlay (per R17): while the
viewer is paused, the pause-ad form is rendered and the overlay
is suspended. The pause-ad form MAY be fullscreen or a partial
overlay over the paused primary frame (per R21); either way it is
the only ad surface visible during the pause and the coexisting
overlay is suspended (R17 / R22). On resume, the pause-ad is
dismissed (per R16) and the overlay continues if its slot window is
still active; the overlay terminates naturally when its window
expires (per R4).

**Publisher intent:**
- An overlay slot (per UC-03) is active at some moment.
- A pause-ad window (per UC-05) overlaps in time with the overlay
  slot.
- The viewer pauses primary playback while the overlay is on
  screen, inside the pause-ad window.

**Ad response:**
- The overlay candidate was already supplied (the ADS decided it
  and the APS presented it) per the UC-03 flow.
- On pause-ad trigger, the Player resolves the APS again for the
  pause-ad slot (which consults the ADS) per the UC-05 flow. No
  construct lets the overlay candidate double as the pause-ad
  candidate. The resolution contract is the same as UC-05.

**Expected behavior per device class:**

#### D1

- **Player decision:** the overlay is currently rendered (per
  UC-03 / D1). When the viewer pauses inside the pause-ad window,
  the Player suspends the overlay rendering (per R17.1) and
  resolves the pause-ad opportunity per UC-05 / D1. The pause-ad
  form is composed on top of the paused primary frame, taking
  priority over the overlay surface. On resume the Player
  dismisses the pause-ad (per R16) and restores the overlay if
  its slot window is still active (per R17.2). The overlay
  continues from where it was suspended — its slot window clock
  followed the primary timeline and froze during the pause. The
  overlay terminates when its declared window expires (per R4),
  not because of the pause.
- **What the user sees:** the overlay is visible while playback
  advances. The viewer pauses; the overlay disappears and a
  pause-ad form (typically the highest-fidelity available: HTML,
  image, or video over the paused frame) takes its place. The
  pause-ad may fill the whole screen or appear as a partial overlay
  over the paused frame (per R21); in the partial case the paused
  frame stays visible around it, but the original overlay is still
  suspended. On resume, the pause-ad disappears and, if the overlay
  slot window is still active, the original overlay reappears and
  continues until its declared window expires.

#### D2

- **Player decision:** identical to D1 in the pause/resume
  sequencing per R17. The pause-ad rendering follows UC-05 / D2
  rules: if the pause-ad candidate offers a video form, the
  second decoder composites it on top of the paused frame; if the
  candidate offers only HTML or image forms, per R3 the Player
  declines the pause-ad gracefully and the paused frame stays on
  screen until resume. In either case the overlay is suspended
  during the pause (per R17.1). On resume the Player dismisses
  the pause-ad (per R16) and restores the overlay if its slot
  window is still active (per R17.2). The overlay continues from
  where it was suspended — its slot window clock followed the
  primary timeline and froze during the pause. The overlay
  terminates when its declared window expires (per R4), not
  because of the pause.
- **What the user sees:** overlay (video, side-by-side, or other
  D2-renderable form) is visible during play. The viewer pauses;
  if a video pause-ad is available, it replaces the overlay on
  the paused frame; otherwise the paused frame stays clean until
  resume. On resume, if the overlay slot window is still active,
  the overlay reappears and continues until its declared window
  expires.

#### D3

- **Player decision:** the overlay is rendered via the HTML/CSS
  layer (per UC-03 / D3). On pause, the Player suspends the
  overlay rendering (per R17.1) and resolves the pause-ad per
  UC-05 / D3: HTML or image form, composited on top of the
  paused frame. The pause-ad takes priority over the overlay
  surface. On resume the Player dismisses the pause-ad (per R16)
  and restores the overlay if its slot window is still active
  (per R17.2). The overlay re-renders on the HTML/CSS layer from
  where it was suspended — its slot window clock followed the
  primary timeline and froze during the pause. The overlay
  terminates when its declared window expires (per R4), not
  because of the pause.
- **What the user sees:** overlay (HTML or image) is visible
  during play. The viewer pauses; the pause-ad takes its place.
  On resume, if the overlay slot window is still active, the
  original overlay reappears and continues until its declared
  window expires.

#### D4

- **Player decision:** the overlay was an image (per UC-03 / D4).
  On pause, the Player suspends the image overlay (per R17.1) and
  resolves the pause-ad per UC-05 / D4: only image forms are
  renderable. The image pause-ad takes priority over the overlay
  surface. On resume the Player dismisses the pause-ad (per R16)
  and restores the image overlay if its slot window is still
  active (per R17.2). The overlay continues from where it was
  suspended — its slot window clock followed the primary timeline
  and froze during the pause. The overlay terminates when its
  declared window expires (per R4), not because of the pause.
- **What the user sees:** image overlay is visible during play.
  On pause, the pause-ad image takes its place. On resume, if the
  overlay slot window is still active, the original image overlay
  reappears and continues until its declared window expires.

#### D5

- **Player decision:** the overlay was declined per UC-03 / D5
  (the device has no overlay surface, no second decoder). The
  pause-ad is also declined per UC-05 / D5 for the same reasons.
  Since neither surface renders, the R17 priority is moot: there
  is no overlay to suspend and no pause-ad to take priority. The
  viewer's pause and resume have no ad-related effect. Per R3,
  both opportunities are declined gracefully.
- **What the user sees:** primary content plays uninterrupted; on
  pause, the paused frame stays clean; on resume, primary
  continues. No ad is rendered at any point.

### UC-09 — One ad, ordered presentation options, resolved across device classes

**Scenario:** A single non-linear ad candidate is presented for an
overlay slot. The candidate carries several presentation options as
an **ordered list** in the resolution document; per R5, document
order IS the preference order. The ADS emits the **same** ordered
list to every viewer, and the Publisher declares **one
device-agnostic allowed-layout set** for the slot. There is no
per-device-class variant anywhere in the manifest or the resolution
document. The per-device-class outcome is not authored upstream — it
**emerges Player-side** when each device walks the ordered options
(R5.1 / R5.6) and renders the first one it can satisfy against its
own capability and the Publisher's allowed layouts, skipping to the
next when an option fails (R5.3). This use case is the worked
example of that emergence.

In this scenario the Player discloses nothing about its device on the
resolution request, so no actor upstream of it holds a device view. R5
admits the other division of labour equally: UC-13 shows the same ad,
with the same options, resolved by an APS that received the Player's
declared capabilities (R29) and emitted a single option — and every
device class lands on the same rendered result. Neither case is
canonical; they exercise R5 differently.

**Publisher intent:**
- Non-linear forms allowed.
- One **device-agnostic** allowed-layout set for the slot, including
  `squeezeback-double-box-background`, `squeezeback-l-shape-upper-left`,
  `overlay-lower-third`, and the `linear` full-screen takeover. The Publisher does NOT declare a different
  layout set per device class: in this scenario neither the ADS nor the
  APS holds a view of the device, so capability is resolved entirely at
  the Player (R5 / R5.4).
- For the side-by-side layout, an advertiser-supplied background element
  fills the uncovered bands (R26). For the L-shape / squeezeback, the
  single ad creative is itself the full-frame background (R27).
- Maximum slot / overlay duration is bounded (R4).

**Ad response:**
- One candidate, carrying four presentation options as an **ordered
  list** (document order is the preference order, R5.1). In
  document order:
  1. **Side-by-side / double-box with a video ad + advertiser
     background** — three on-screen elements: the shrunk primary
     content, the ad video, and an advertiser-supplied background
     element (an image here) filling the bands the two boxes leave
     uncovered (R26). Compositing it needs **two concurrent video
     decoders** (primary content + ad video) **plus an image surface**
     for the background (R26.3).
  2. **L-shape / squeezeback (L-box) with an image full-frame ad
     creative** — two on-screen elements: a single image ad creative
     occupying the full frame in the background, and the shrunk primary
     content composited on top of it (the "L" is the band of the image
     creative that stays visible around the shrunk primary content)
     (R27). The full-frame ad creative is an image, so compositing it
     needs **one video decoder** (the shrunk primary content) **plus an
     image surface** for the full-frame background creative.
  3. **Image banner overlay** — a static image composited on top of
     the primary content. Needs **one video decoder** (the primary
     content) **plus an image overlay surface**.
  4. **Full-screen takeover video** — a linear-style video ad that
     replaces the primary content for the slot, played sequentially
     (primary stops, ad plays, primary resumes). Needs only **one
     video decoder**, reused across ad and primary content; no overlay
     surface and no second decoder.
- The ADS is unaware of the device class; it returns this same
  ordered list for every viewer.
- The advertiser allowed all four formats for this ad, in this order of
  preference, so the four options are the formats it allowed (R5.8).
- The L-shape image option (2) carries its own impression beacon, so
  the ADS learns which format each device showed: D3 and D4 fire it,
  and D1, D2 and D5 do not (R13.6).

**Expected behavior per device class:**

#### D1

- **Player decision:** walks the options in document order (R5.1 /
  R5.6). Option 1 (side-by-side video + background) requires two
  decoders plus an image surface for the background — D1 has both, and
  side-by-side is in the Publisher's allowed set, so the **first**
  option already satisfies form + layout. The Player renders it and
  stops walking.
- **What the user sees:** the primary content shrinks into one box,
  the ad video plays in the other, and the advertiser's background
  image fills the bands around them.

#### D2

- **Player decision:** walks the options in document order. Option 1
  (side-by-side video + **image** background) — D2 has the two
  decoders for the two videos, but the **background is an image
  element**, and D2 **cannot composite non-video content** on top of
  / alongside video (R26.3): the option fails on its third element.
  Option 2 (L-box with an **image** full-frame ad creative) — needs an
  image surface D2 lacks (the full-frame background creative is
  non-video, R27.3): fails. Option 3 (image banner
  overlay) — needs an image surface: fails. Option 4 (full-screen
  takeover video) — a single decoder reused sequentially, no overlay
  surface, no concurrent composition: **satisfiable**. The Player
  renders option 4.
- **What the user sees:** a full-screen video ad of bounded duration
  replaces the primary content; on completion the primary content
  resumes. Note this is the instructive case: D2 has two decoders yet
  still lands on the takeover, because every earlier option needs a
  non-video surface (the background or the image ad) that D2 cannot
  composite.

#### D3

- **Player decision:** walks the options in document order. Option 1
  (side-by-side video + background) — needs **two** decoders (primary
  + ad video); D3 has one: fails (R26.3). Option 2 (L-box with an
  image full-frame ad creative) — needs **one** decoder for the shrunk
  primary content plus an image surface for the full-frame background
  creative; D3 has both: **satisfiable** (R27.3). The Player renders
  option 2.
- **What the user sees:** the primary content shrinks into one region
  composited on top of the image ad creative that fills the whole frame
  (the L-shape / squeezeback); the band of the ad creative visible
  around the shrunk primary content forms the "L". Both elements are
  present per R27.

#### D4

- **Player decision:** walks the options in document order. Option 1
  — two decoders: fails. Option 2 (L-box with an **image** full-frame
  ad creative) — one decoder for the shrunk primary content plus an
  image surface for the full-frame background creative; D4 can render
  images together with video, so: **satisfiable** (R27.3). The Player
  renders option 2. (Had option 2's full-frame ad creative been HTML,
  D4 — which cannot render HTML — would have skipped it and fallen to
  option 3, the image banner overlay.)
- **What the user sees:** same as D3 — the primary content shrinks into
  one region composited on top of the image ad creative that fills the
  whole frame (the L-shape / squeezeback).

#### D5

- **Player decision:** walks the options in document order. Option 1
  — two decoders plus an image surface: fails on both counts. Option 2
  — an image surface for the full-frame ad creative: fails (no
  compositing capability of any kind). Option 3 — image overlay surface:
  fails. Option 4
  (full-screen takeover video) — a single decoder reused
  sequentially, no overlay surface required: **satisfiable**. The
  Player renders option 4.
- **What the user sees:** a full-screen video ad of bounded duration
  replaces the primary content; on completion the primary content
  resumes. Same outcome as D2, reached for a different reason (D5 has
  no overlay capability at all; D2 has it for video only).

**What this demonstrates:** the per-device-class outcome was authored
**once**, as a single ordered list emitted identically to every
viewer, with the Publisher declaring **one device-agnostic
allowed-layout set**. No actor upstream of the Player declared a
per-device-class layout. The five classes land on three different
layouts (D1 → side-by-side, D3 / D4 → L-shape, D2 / D5 → full-screen
takeover) purely because each Player walked the same ordered options
and rendered the first one its hardware could satisfy. This directly
answers the WG chair's question (cross-ref A3) — *"shouldn't the
Publisher declare layouts per device class?"* — by showing that the
positional ordered fallback (R5) plus the Publisher's single
device-agnostic allowed-layout set already produce the correct
per-class layout, without the Publisher (or the ADS or the APS)
holding a device-class matrix (R5.4). The element-count / element-type
reasoning is what makes D2 (two decoders, video-only surfaces) land
differently from D1 (two decoders plus image/HTML surfaces), and what
makes D3 / D4 (one decoder plus image surfaces) land on the L-shape
rather than the side-by-side. The two layouts are modelled
differently: the side-by-side here is a **three-element** layout
(primary content + ad + background element, R26) carrying a **video**
ad, which needs two decoders plus an image surface for the background —
out of reach for D3 / D4; the L-shape is a **two-element** layout
(a full-frame ad creative + the shrunk primary content on top, R27)
carrying an **image** full-frame creative, which needs one decoder plus
one image surface — within reach for D3 / D4.

**Notes:**
- The instructive contrast is D2: it owns the two decoders the
  side-by-side video needs, yet declines option 1 because the **third
  element** — the background element, an image here — is a non-video
  surface D2 cannot composite (R26.3). This shows the rule is
  element-**type**, not just element-**count**.
- D5 and D2 share the outcome (full-screen takeover) but for different
  reasons; the ordered fallback reaches the same last-resort option by
  two different paths.
- **When a resource does not load.** If the image of option 2 answers
  its first request with a 404, D3 and D4 treat option 2 as not
  satisfiable and walk on (R5.9): option 3, the image banner, renders.
  The candidate is not lost, and the failure beacon does not fire,
  because an option rendered (R42.1). Had option 3 failed too, D4 would
  have reached option 4 and rendered it on its single decoder.

### UC-10 — Side-by-side / double-box (three-element layout, R26 illustration)

**Scenario:** The Publisher has declared an overlay slot whose allowed
layouts include **`squeezeback-double-box`** and
**`squeezeback-double-box-background`**. A candidate is
presented whose chosen presentation option is the side-by-side: the
shrunk primary content sits next to the ad on a 16:9 screen, and the
two boxes together leave bands / margins uncovered. Per R26 a third
element, a **background element** (a still image, never a video and
never a web/HTML surface), MAY fill the uncovered region; in this worked
example the advertiser supplies an image background. This use case is the worked
illustration of R26 itself: a layout that puts **three on-screen
elements** in play (primary content, ad, background) and the
device-class reasoning that follows from the element count and type.

**Publisher intent:**
- Non-linear forms allowed; the allowed-layout set includes
  `squeezeback-double-box` and `squeezeback-double-box-background`
  (R12.2): the first token is the case with no background, the second
  the case with an advertiser background.
- An advertiser-supplied background element MAY brand the uncovered
  region (R26); the Publisher does not supply a background. When the
  advertiser supplies none, the uncovered region renders as black
  (R26.1).
- Maximum overlay duration is bounded (R4).

**Ad response:**
- A candidate whose selected presentation option is the side-by-side
  layout. The option pairs the ad **form** (video, image, or HTML per
  R15) with the side-by-side **layout**.
- The background fill is carried as a **composition attribute of the
  slot / layout**, NOT as one of the candidate's alternative
  presentation options (R26.1). Two background cases are exercised:
  - **Advertiser background supplied** — the advertiser's creative
    brands / takes over the region between the two boxes (the IAB
    "Double Box Video + Background" model). The Player composites it as
    the third element (R26.1).
  - **No advertiser background** — the uncovered region renders as
    black (R26.1).

**Expected behavior per device class:**

#### D1

- **Player decision:** the side-by-side is in the allowed set and the
  device can composite three elements. If the ad form is **video**, D1
  uses two decoders (primary + ad video) plus an image surface for the
  background (R26.3). If the ad form is an **image or HTML** surface,
  D1 uses one decoder for the primary content plus an image / HTML
  surface for the ad and an image surface for the background. Either way
  the side-by-side renders with the third-element background.
- **What the user sees:** the primary content shrinks into one box,
  the ad plays / displays in the other, and the advertiser's background
  image fills the bands around the two boxes.

#### D2

- **Player decision:** D2 can composite **video on video** but cannot
  composite **non-video** surfaces alongside / on top of video. The
  side-by-side's third element — the background image — is a non-video
  surface (R26.3). Even when the ad form is video (the two decoders are
  available for the two videos), the background-image element cannot be
  composited on D2, so the side-by-side option is **not satisfiable**
  on D2. Per R5.3 the Player skips it and falls through to the next
  presentation option (or declines per R3).
- **What the user sees:** the side-by-side is not rendered on D2;
  whatever the next satisfiable option is takes its place (or nothing,
  if none renders). The three-element background is the blocker, not
  the decoder count.

#### D3

- **Player decision:** if the ad form is **image or HTML**, the
  side-by-side needs **one** decoder (the primary content) plus an image
  / HTML surface for the ad and an image surface for the background; D3
  has both, so it is **satisfiable** (R26.3). If the ad form is **video**, the
  side-by-side needs **two** decoders (primary + ad video), which D3
  lacks: not satisfiable, the Player skips to the next option per R5.6.
- **What the user sees:** for an image / HTML ad, the primary content
  shrinks into one box, the image / HTML ad displays in the other, and
  the background image fills the bands around them. For a video ad on
  D3, the side-by-side is skipped.

#### D4

- **Player decision:** same reasoning as D3 restricted to the image
  case — D4 cannot render HTML. An **image** ad in the side-by-side
  needs one decoder (the primary content) plus image surfaces for the
  ad and the background; D4 has them, so it is **satisfiable** (R26.3).
  A **video** ad (two decoders) or an **HTML** ad (no HTML surface) is
  not satisfiable; the Player skips to the next option per R5.6.
- **What the user sees:** for an image ad, the primary content shrinks
  into one box, the image ad displays in the other, and the background
  image fills the bands around them. For a video or HTML ad, the
  side-by-side is skipped.

#### D5

- **Player decision:** D5 has no overlay capability of any kind — no
  image surface, no HTML surface, and only one decoder. The
  side-by-side needs at minimum one decoder plus an image surface for
  the ad and for the background; D5 cannot composite any non-video
  surface, so the side-by-side is **not satisfiable** regardless of the
  ad form. Per R5.3 / R3 the Player skips it and falls through (or
  declines the opportunity).
- **What the user sees:** the side-by-side is not rendered on D5; the
  next satisfiable option takes its place, or nothing if none renders.

**Notes:**
- The background element is a **composition attribute of the layout**
  (R26.1), not a fourth presentation option. The Player does not "walk"
  it the way it walks the ordered presentation options; it composites
  it as part of rendering the side-by-side once that layout is chosen.
- The element **type** matters as much as the count (R26.3): D2 owns
  the decoders a side-by-side video needs but still cannot render it,
  because the background element (an image here) is a non-video surface
  D2 cannot composite. The L-shape / squeezeback (the L-box, UC-09
  option 2) is defined in R27 as its own layout: two elements (a
  full-frame ad creative with the shrunk primary content on top), with
  its own decoder-and-surface budget (R27.3).

### UC-11 — ClickThrough

**Scenario:** An ad (linear or non-linear) is presented in a slot. Its
resolution document carries the ad's ClickThrough URL together with one
or more associated click-tracking URLs. The viewer activates the click
— a select on a CTV remote, a tap on mobile. At the moment of
activation the Player opens (or hands off) the ClickThrough destination
and fires the associated click-tracking (per R28.2). The activation is
a user-input event: the click carries no presentation time and fires
only when the viewer acts, never on the timeline.

**Publisher intent:**
- The slot permits an ad whose creative may carry a ClickThrough. No
  Publisher-side configuration beyond permitting the ad — the
  ClickThrough travels with the ad, not with the slot.

**Ad response:**
- A candidate whose resolution document declares the ClickThrough URL
  and its associated click-tracking URL(s) in the normative carrier
  (per R28.1).

**Expected behavior:**
- On activation the Player opens the ClickThrough destination and fires
  every associated click-tracking URL once. This is the interoperability
  point of the use case: because the carrier is normative, every Player
  conformant to this specification reads the same two fields and fires
  the click identically (R28.2).
- The click-tracking fires on activation. This is separate from the
  timeline tracking beacons (impression, quartiles) of R13 / R6, which
  the Player schedules by presentation time through the callback scheme;
  the click has no presentation time.

**Device classes:** the outcome depends on the device's input mechanism
(remote select, tap), not on its decoder or overlay budget. D1–D5 read
the ClickThrough carrier and fire the click-tracking identically;
device class does not change the behavior.

**Backward compatibility:** a legacy Player predating SGAI renders the
ad but does not activate the click, because it ignores the unknown
carrier (per R1) — the click is simply inert, connecting to UC-07.

### UC-12 — Overlapping same-family windows with fallback

**Scenario:** Two overlay windows of the same family overlap in time in
the primary `MPD`. The Player takes the first overlapping window it
encounters and resolves its resolution document. If it cannot access
that resolution document — the APS does not respond, the request fails
at the transport level, or the response carries a final HTTP status
other than `200` — it falls through to the second window as a backup.
If the first window produces an ad, the second is ignored; the two are
never served concurrently (per R20.1). **An attempt that produces no ad
is a failed execution, whatever its shape**: a `200` carrying a
resolution document with no candidates (R30) is a well-formed answer
and still a failed execution in the base specification's sense
(§5.16.2.2.6), so the second window is attempted exactly as it would be
after a transport failure.

**Publisher intent:**
- Two overlapping opportunity windows of the same family are declared in
  the primary `MPD`, forming a primary-plus-fallback chain, not two
  concurrent opportunities.

**Ad response:**
- Each window resolves independently to its own resolution document via
  its own event URL / APS. The fallback window's resolution document is
  fetched only if the first window fails to resolve.

**Expected behavior:**
- The Player selects the first overlapping window and attempts to
  resolve it. When that attempt produces an ad it serves that window
  and does not touch the second. When it produces none — for any
  reason, including a well-formed document carrying no candidates — it
  attempts the second (per R20.1). Whichever
  window is served, the forms inside its resolution document are then
  sequenced per R14: R20 selects which window is served; R14 sequences
  the forms within the chosen window.
- **The four paths this scenario admits:**
  1. The first window answers with a resolution document carrying no
     candidates, and the second answers with one carrying an ad. The
     first attempt produced no ad, so it failed (R20.1, R30), the
     second is attempted, and the viewer sees the fallback window's ad.
     Nothing distinguishes this path, from the Player's side, from one
     where the first window could not be reached at all.
  2. Both windows answer with documents carrying no candidates. Both
     attempts failed, the chain is exhausted, and the Player continues
     with the primary content — *"If no event can be successfully
     executed, the playback continues uninterrupted"*.
  3. Neither window can be accessed and no further fallback is
     declared. The chain is exhausted with no resolution document
     obtained, so no candidate was ever accepted. The Player skips the
     opportunity and continues with the primary content: applying this
     specification never breaks primary-content playback, and an
     opportunity that cannot be honoured is skipped (DP-3).
  4. The first window answers with a document whose only candidate is a
     video overlay, and the second with one carrying an image overlay.
     A device that can render the video overlay serves the first
     window. A device that cannot render any candidate of the first
     document has not produced an ad either: that attempt is a failed
     execution too (R5.3, R20.1; *"The playback of the alternative
     presentation cannot start"*, §5.16.2.2.6), so it attempts the
     second window and the viewer sees the image overlay. The
     opportunity is given up only after both were tried (DP-3).

**Device classes:** window selection itself is device-agnostic: D1–D5
select and fall back identically. The device class decides which
candidates are renderable, and therefore, in path 4, whether the first
window produces an ad or the Player falls through to the second. D1
and D2, which can composite a second video, serve the first window's
video overlay. D3 and D4, with a single decoder but able to render
images over video, cannot render the first window's only candidate and
serve the second window's image overlay. D5 can render neither, so both
attempts fail and it continues with the primary content.

### UC-13 — One ad, Player-declared capabilities, resolved by the APS to a single option

**Scenario:** The same single non-linear ad candidate as UC-09 is
presented for an overlay slot, with the same four presentation options
available at the ADS and the same device-agnostic allowed-layout set
declared by the Publisher. What differs is where the capability check
is resolved: the Player attaches the capability parameters it declares
to the resolution request (R29), and the APS resolves against them,
emitting a resolution document whose candidate carries **exactly one**
presentation option — the one the APS computed as renderable on that
device. The Player renders that option, or skips the candidate when its
own check fails (R5.3).

UC-09 shows the same ad with the Player disclosing nothing and the APS
emitting the full ordered list. The two cases exercise R5 differently
and neither is canonical; the D4 row below is this same APS behaving as
UC-09 describes, because that is what a Player that declares nothing
leaves it able to do.

**Publisher intent:**
- Non-linear forms allowed.
- The same single **device-agnostic** allowed-layout set as UC-09 —
  `squeezeback-double-box-background`, `squeezeback-l-shape-upper-left`,
  `overlay-lower-third`, and the `linear` full-screen takeover. The Publisher declares no per-device-class variant.
- Maximum slot / overlay duration is bounded (R4).

**Ad response:**
- The ADS's decision carries the same four presentation options as
  UC-09, in the same order:
  1. **Side-by-side / double-box with a video ad + advertiser
     background** — two concurrent video decoders plus an image surface
     for the background element (R26, R26.3).
  2. **L-shape / squeezeback with an image full-frame ad creative** —
     one video decoder for the shrunk primary content plus one image
     surface for the full-frame creative (R27, R27.3).
  3. **Image banner overlay** — one video decoder plus an image overlay
     surface.
  4. **Full-screen takeover video** — one video decoder reused across
     ad and primary content; no overlay surface, no concurrent
     composition.
- The APS emits a resolution document per resolution request. Where the
  request carried capability parameters, the APS omits the options
  those parameters rule out and emits the first surviving option alone;
  where the request carried none, it emits all four. In both directions
  the options the APS does emit carry the order the ADS gave them,
  without reordering (R5.1).
- The parameters carry **capability axes** — how many video decoders
  the device can run concurrently, and what kinds of surface it can
  composite on top of video — and it is the APS that derives from them
  which presentation option can be served (R29.1).

**Expected behavior per device class:**

#### D1

- **Player decision:** declares its full capability set on the
  resolution request — two or more concurrent video decoders, image and
  HTML surfaces over video. The APS finds option 1 satisfiable on that
  declaration and emits it alone. The Player checks the option it
  received against its own capability and the Publisher's allowed
  layouts (R5.6), it passes, and the Player renders it.
- **What the user sees:** the primary content shrinks into one box, the
  ad video plays in the other, and the advertiser's background image
  fills the bands around them. The same rendered result as UC-09 on D1.

#### D2

- **Player decision:** declares two concurrent video decoders and **no
  non-video compositing surface**. The APS rules out option 1 on its
  third element — the background is an image element D2 cannot
  composite (R26.3) — and options 2 and 3 for the same reason, both
  needing an image surface. Option 4 survives on a single decoder
  reused sequentially, and the APS emits it alone. The Player checks it
  and renders it.
- **What the user sees:** a full-screen video ad of bounded duration,
  after which the primary content resumes. The same rendered result as
  UC-09 on D2.

#### D3

- **Player decision:** declares one video decoder and an image surface,
  and **omits** the HTML-surface axis, whose value it cannot determine
  when it issues the request. It omits that parameter entirely rather
  than sending it empty or with a placeholder (R29.3). The APS treats
  the omitted axis as undetermined (R29.7), and this implementation
  resolves an undetermined axis conservatively: it emits no option that
  depends on it. Option 1 needs a second decoder and is ruled out;
  option 2 needs one decoder plus one image surface, depends on no
  undetermined axis, and survives. The APS emits it alone; the Player
  checks it and renders it.
- **What the user sees:** the primary content shrinks into one region
  and the image ad creative occupies the full frame behind it, the
  visible band of the creative forming the "L". The same rendered
  result as UC-09 on D3.

#### D4

- **Player decision:** declares **nothing**. Sending a reserved
  parameter is optional, and a Player conformant to this specification
  may send none (R29.2).
  The APS receives no device information and must still produce
  candidates (R29.5), so it narrows nothing and emits all four options
  in the ADS's order — the resolution document UC-09 describes. The
  Player walks them in document order (R5.1 / R5.6): option 1 needs a
  second decoder and fails; option 2 needs one decoder plus one image
  surface, which D4 has. The Player renders option 2 and stops walking.
- **What the user sees:** the same as D3 — the primary content shrinks
  into one region with the image ad creative full-frame behind it. The
  same rendered result as UC-09 on D4.

#### D5

- **Player decision:** declares one video decoder and **no overlay
  surface of any kind**. The APS rules out options 1, 2 and 3, each of
  which needs a surface D5 lacks. Option 4 survives — one decoder
  reused sequentially, no overlay surface — and the APS emits it alone.
  The Player checks it and renders it.
- **What the user sees:** a full-screen video ad of bounded duration,
  after which the primary content resumes. The same rendered result as
  UC-09 on D5.

**What this demonstrates:** every device class lands on the rendered
result it lands on in UC-09 — D1 on the side-by-side, D2 and D5 on the
full-screen takeover, D3 and D4 on the L-shape — from the same ad, the
same four options and the same Publisher declaration. What moved is
where the capability check was resolved: in UC-09 the APS emits every
option and each Player selects among them; here each Player declares
and the APS selects. The viewer-visible outcome is identical, which is
what makes these two divisions of one responsibility rather than two
behaviours to choose between.

D4 is where that stops being incidental. A Player that declares nothing
leaves the APS unable to narrow, and an APS that cannot narrow emits
the full ordered list — so the document UC-09 describes is what this
same APS produces when it is told nothing. UC-09 is not a different
design reached by a different route; it is this one, addressed by a
silent Player.

**Notes:**
- **Declaring does not delegate the Player's check.** No presentation
  option reaches the screen without passing the Player's own capability
  check (R5), and that holds for an option the APS computed from the
  Player's own declaration. If the device's state changed between the
  request and the render, or the APS derived the wrong option, the
  Player skips the candidate and falls through (R5.3).
  Declaring narrows what arrives; it does not make what arrives
  authoritative.
- **A single option does not require a declaration.** R5 admits a
  candidate carrying exactly one option whether or not anything was
  declared: an APS that wants the choice to sit with it sends one, and
  the Player renders it or skips the candidate. What a declaration
  changes is the basis on which the APS chose that option, not what the
  Player does with it.
- **The capability axes are the parameters of R29.1.** The Player sends
  each axis on its own, never a class name; the APS reads the class, if
  it needs one, from the combination (R3).
- **The policy for an undetermined axis is the APS's, not this
  specification's.** The APS in this scenario resolves an undetermined
  axis conservatively. One that assumed the most capable case would
  emit a different option on D3 and would be equally conformant
  (R29.7). What does not vary is that the Player checks whatever
  arrives before rendering it.

### UC-14 — A non-linear ad over a replacement that is not advertising

**Scenario:** The Publisher replaces a span of the primary timeline
with content that is **not an ad** — a regional blackout slate, with
its own audio — and wants an overlay ad shown during it. The
replacement is a presentation of its own, with its own `MPD`, and the
overlay opportunity window is declared **there**, over the slate's own
timeline (R40.6). The primary timeline carries no window over the
blacked-out span, because the primary content cannot know what the
replacement contains (R40.2).

The base specification does not treat its replacement tool as an
advertising mechanism. §5.16.1 describes it as *"the ability to switch
between two independent Media Presentations, for applications such as
pre-roll and mid-roll advertisement, **as well as blackouts**, during a
live streaming session"*, and the Advanced Linear profile repeats the
pair: *"alternate content use cases, such as server guided
advertisement insertion **and blackouts**"* (§8.13.1).

**This specification does not specify blackouts.** The blackout is here
because it is the clearest demonstration that the surface underneath a
non-linear ad need not be an ad, which is a property of the base
mechanism this specification inherits and must not contradict.

**Publisher intent:**
- A `ReplacePresentation` event over the blacked-out span, resolving
  to the Publisher's own slate rather than to an ad decision. Its
  maximum duration is optional: a blackout whose end is not known in
  advance declares none, and the slate then runs until it terminates
  (§5.16.5, R4.8).
- An overlay opportunity window in the **slate's** `MPD`, with a
  device-agnostic allowed-layout set and a bounded maximum duration
  (R4).

**Ad response:** the slate's overlay window resolves normally through
the APS and yields an ad candidate with image and HTML presentation
options. The replacement resolves to the Publisher's slate and involves
no ADS, no APS and no ad candidate.

**Expected behavior per device class:** the Player executes the
replacement with its base semantics and processes the slate's own
window over the slate's content (R40.4, R40.6). The budget is that of
the hybrid break of UC-04: during any alternative presentation only one
access engine outputs media (§4.2), so the slate occupies the one
decoder the primary content released, exactly as a linear ad would.

- **D1** — overlay composited on top of the slate, on a second decoder
  for a video form or on an image / HTML surface for the others.
- **D2** — a video overlay composites on the second decoder; image and
  HTML forms are declined, because D2 composites no non-video surface
  over video.
- **D3** — image or HTML overlay composited over the slate: one
  decoder plus one surface, which D3 has.
- **D4** — image overlay composited; an HTML one declined, because D4
  does not render HTML over video.
- **D5** — declined: no overlay capability of any kind.
- **Legacy Player** — plays the slate, ignores the window it does not
  recognise (UC-07): the blackout holds and no ad is shown.

**A window on the primary timeline over the same span.** If the
Publisher also declared an overlay window on the primary timeline
covering the blacked-out span:

- **Declaring nothing**, the window is presented only over the primary
  content (R40.4). A Player of this specification executes the
  replacement as the base specification defines and composites nothing
  from that window over the slate; a form already on screen when the
  slate begins is suspended, and resumes when the slate ends if the
  window is still open (R40.4).
- **Declaring on top**, the window is composited over the slate
  (R40.5), with the device behaviour above. That is the Publisher's
  explicit choice to put an ad from the primary timeline over the
  replacement, whatever the replacement contains.
- **Declaring supersede** is written for a break that is an ad: a
  Player of this specification would present the overlay over the
  primary content and not execute the replacement (R40.3), showing the
  programme the Publisher blacked out. The Player cannot see that the
  replacement is a blackout, which is why the declaration is the
  Publisher's.

**What this demonstrates:** the device behaviour does not depend on
what the underlying presentation *depicts*. A Player cannot observe
whether the video it is decoding is an advertisement, a blackout slate
or primary content, so no conformance rule can be written against that
distinction. What R40 turns on instead is which presentation declared
the window and whether an alternative presentation is active, and a
Player observes both.

**Notes:**
- **Only one portion is an ad.** The overlay carries the tracking,
  the ClickThrough carrier (R28) and the slot cap (R4); the
  replacement carries none of them, because it is not an ad and no ADS
  or APS took part in producing it. What the two portions share is the
  screen, not the contract.
- **Nothing here specifies the blackout.** How the Publisher decides to
  black out, what the slate contains and how rights are enforced are
  outside this specification. The event and the slate are the
  Publisher's, declared with the base specification's own construct.

### UC-15 — Publisher-restricted layouts forwarded to the APS

**Scenario:** A non-linear overlay slot where the Publisher restricts
the layouts it accepts, and the Player forwards that restriction to the
APS on the resolution request (R38). The ads chosen upstream are
already inside the Publisher's set; the Player still checks what it
receives before rendering.

**Publisher intent:**
- Non-linear forms allowed, but **only** `overlay-lower-third` and
  `squeezeback-l-shape-upper-left` in the slot's `@allowedLayouts`.
  No side-by-side, no full-screen takeover: the Publisher does not want
  the primary content interrupted or halved on this slot.
- Maximum slot / overlay duration is bounded (R4).

**Ad response:**
- The Player sends the declared set, unchanged, on the resolution
  request (R38.2), next to any capability parameters it declares
  (R29).
- The ADS has the same four options as UC-09. The APS removes the two
  whose layout is outside the set it received (side-by-side and
  full-screen takeover, R38.4) and, from what remains, the ones the
  device's declared capabilities rule out (R29). It emits the
  survivors in the ADS's order (R5.1).

**Expected behavior per device class:**

- **D1** — the APS emits the L-shape image option and the lower-third
  image banner; the Player checks the first against its capability and
  the Publisher's set (R5.6), and renders the L-shape.
- **D2** — no non-video surface over video, so neither allowed layout
  is renderable. The APS emits no candidate for this device, and the
  Player skips the slot and continues the primary content (R3). The
  full-screen takeover it could have played is not offered, because the
  Publisher excluded it.
- **D3 / D4** — L-shape image option, emitted first and rendered.
- **D5** — no overlay surface; no allowed layout is renderable. Skip
  (graceful).

**A non-conforming APS:** if an APS ignored the forwarded set and
returned the full-screen takeover first, the Player would find that
option outside the Publisher's `@allowedLayouts`, discard it without
rendering (R5.6), and move to the next option in document order.
Forwarding the set moves the choice upstream; it does not move the
check.

**What this demonstrates:** the Publisher's restriction reaches the
party that picks the ad, so fewer unusable options travel to the
Player, and the Player's own check stays as the guarantee.

### UC-16 — Custom overlay inside a Publisher region (optional)

**Scenario:** An overlay slot admits the optional `custom` layout
(R39) and bounds where it may go. The APS places the overlay by
coordinates; the Player checks them before rendering.

**Publisher intent:**
- `@allowedLayouts` lists `custom` and `overlay-lower-third`.
- A custom region on the slot: x 60%, y 5%, width 35%, height 30% — the
  upper-right area, where the content's own graphics never go.
- Maximum overlay duration bounded (R4).

**Ad response:**
- The Player sends the allowed layouts and the region on the resolution
  request (R38.2, R39.3).
- The APS returns two options, in order, both image forms: a `custom`
  overlay at x 65%, y 8%, width 25%, height 20% (inside the region,
  smaller than it), and a `overlay-lower-third` fallback.

**Expected behavior:**
- **A Player that supports `custom`** checks that the rectangle lies
  inside the region (R39.5), and renders the overlay there.
- **A Player that does not support `custom`** treats that option as not
  renderable and renders the lower-third instead — which is why the APS
  offered a fallback. Both Players are conformant (R39.1).
- **D2** composites no non-video surface over video, so neither image
  option is renderable and it skips the slot. **D5** has no overlay
  surface and skips the slot, as in every overlay case.

**A rectangle outside the region:** if an APS returned x 50%, width 40%
(reaching 90% but starting left of the region's 60%), the Player would
discard it without rendering (R39.5) and move to the next option.

### UC-17 — A non-linear ad supersedes a linear break, which stays as the fallback

**Scenario:** A VOD mid-content opportunity at which the Publisher
prefers a non-linear ad, so the programme keeps playing, and keeps a
standard linear break for every case in which the non-linear ad cannot
be shown. The Publisher authors both over the same span: a linear
insertion event (`InsertPresentation`) carrying the break, and an
overlay opportunity window whose span contains the event's
presentation time and which declares that it **supersedes** the event
(R40).

**Publisher intent:**
- A linear break of at most 30 s, declared with the base
  specification's own insertion event.
- An overlay window over the same span, maximum duration 30 s (R4),
  allowed layouts `squeezeback-l-shape-upper-left` and
  `overlay-lower-third`, declaring supersede.

**Ad response:**
- The overlay window resolves through the APS to one candidate with two
  options in order: an L-shape with an **image** full-frame creative,
  then an **HTML** lower-third banner.
- The break, when it is executed, resolves through its own request to
  linear candidates, as in UC-02.

**Expected behavior per device class:** the Player resolves the
window, ahead of the break when early resolution applies (R36),
sending the window's two allowed layouts, unchanged, on the resolution
request (R38.2); the break is executed only when the window presents
no ad (R40.3).

- **D1** — renders the L-shape. The break is not executed; the
  programme plays in the shrunk region and returns to full screen when
  the window ends.
- **D2** — composites no non-video surface over video, so neither
  option is renderable and the window presents no ad. The Player
  executes the break: a full-screen linear break of at most 30 s, then
  the programme resumes where it was paused.
- **D3** — renders the L-shape (one decoder for the shrunk programme,
  one image surface for the creative, R27). The break is not executed.
- **D4** — renders the L-shape, whose creative is an image. The break
  is not executed.
- **D5** — no overlay surface; the window presents no ad and the Player
  executes the break.
- **Legacy Player** — does not recognise the window and plays the
  break (UC-07).

**When the window fails to resolve** — the APS does not answer, answers
with an error or an unparsable body, or returns a resolution document
with no candidates (R20.1) — every device class executes the break, as
the base specification defines it.

**What this demonstrates:** one declaration settles, for every Player,
which of two ads covering the same span is shown. No Player presents
both; a Player of this specification presents the non-linear ad where
it can and the break where it cannot, and a legacy Player presents the
break. Without the declaration a Player of this specification would
execute the break and present the overlay only over the primary content
around it (R40.4).

### UC-18 — A squeezeback with the ad's audio, during a lull in a sports broadcast

**Scenario:** A live sports broadcast reaches a lull — a stoppage, a
break in play — and the Publisher opens an overlay window in which a
squeezeback becomes the viewer's focus and the ad's audio may replace
the programme's. The IAB guidelines name this case: *"audio is usually
requested when there is a lull in sports content and the squeeze back
becomes the user's focus"*. Everywhere else the default holds and the
ad is silent (R41.3).

**Publisher intent:**
- An overlay window over the lull, maximum duration 30 s (R4), allowed
  layout `squeezeback-l-shape-upper-left`, declaring that the ad's
  audio is allowed (R41.2).

**Ad response:**
- The Player sends the allowance on the resolution request (R41.5). The
  APS returns one candidate with two options in order: an L-shape with
  a **video** full-frame creative that declares its audio (R41.3), then
  an L-shape with an **image** full-frame creative that declares none.

**Expected behavior per device class:**

- **D1** — on a device that can render the ad's audio in place of the
  programme's while the programme keeps playing, renders option 1: the
  programme plays shrunk and silent, the ad's audio is heard at the
  viewer's volume, and the programme's audio returns when the option
  ends, whether it completed, reached the cap or was dismissed (R41.4,
  R41.7). On a device that cannot switch the audio, option 1 is not
  satisfiable (R41.6) and the Player renders option 2, silent, with the
  programme's audio.
- **D2** — option 1 needs two decoders, which D2 has; it renders it
  when the device can switch the audio. Otherwise option 2 needs an
  image surface D2 cannot composite over video, and the window presents
  no ad.
- **D3**, **D4** — option 1 needs a second decoder; the Player renders
  option 2, silent, with the programme's audio.
- **D5** — no overlay surface; the window presents no ad.

**What this demonstrates:** an ad sold with audio is never rendered
without it: the Player falls to the next option instead (R41.6).

### UC-19 — The UC-09 candidate on a device whose protected playback admits one decoder

**Scenario:** The UC-09 candidate, unchanged, reaches a device that runs
two video decoders when the primary content is unprotected and only one
when it is protected, because its secure decode path admits no second
decoder. The primary content is protected.

**Publisher intent and ad response:** as in UC-09.

**Expected behavior:** the Player declares and checks the capability it
has in this session, with the primary content protected: one video
decoder, with image and HTML surfaces (R29.10). It walks the options as
D3 does and renders option 2, the L-shape with an image full-frame
creative. On the same device with unprotected primary content it walks
them as D1 does and renders option 1. A Player that relied on the
nominal two decoders would start option 1, degrade the primary content,
and have to end the ad (R1.6).

**What this demonstrates:** the device class is the one the device has
in the session, not the one on its datasheet.

### UC-20 — One ad carrying AdChoices disclosure, on three devices

**Scenario:** An ad is sold with AdChoices, the industry programme for
interest-based advertising, and reaches three devices. The Publisher
presents it on a service that has to let the viewer see that it is an
ad and why it was shown to them (R48).

**Publisher intent:** a mid-content linear break, as in UC-02.

**Ad response:**
- One candidate, a video ad. Its disclosure information names the
  programme (AdChoices), a visual indicator (the AdChoices icon, an
  image), the destination URL of the advertiser's AdChoices page, the
  party on whose behalf the ad is shown, and the label "Ad" (R48.1). The
  APS carries it from the ADS's decision (R48.2).

**Expected behavior:**
- **A web player** (D1-like, with a pointer) renders the icon over the
  ad. A click opens the destination URL.
- **A Smart TV** (D3 or D4) renders the icon over the ad. There is no
  pointer: a button on the remote shows the destination URL on screen,
  where the viewer can read it or open it on another device.
- **A set-top box that cannot render images over video** (D5) does not
  fetch the icon (R48.3). It shows its own native "Ad" indicator with
  the label, and a remote button shows the destination URL on screen.

All three conform: each makes the information available by the means
its device has (R48.3).

**What this demonstrates:** the disclosure is data, not a picture. A
device that cannot draw the icon still has what it needs to meet the
obligation the icon exists for.

### UC-21 — A VOD viewer rewinds over an overlay window, and seeks into it

**Scenario:** A VOD programme carries an overlay opportunity window from
10:00 to 10:30, maximum duration 30 s (R4). The window resolves to three
image candidates of 10 s each, A, B and C, presented in sequence (R14);
the resolution document declares no validity of its own (R36.4). The viewer watches
the window, rewinds to 09:50 and watches it again. Another viewer seeks
straight to 10:15.

**Publisher intent:** the window, written three ways in turn:

1. declaring nothing beyond its cap;
2. declared once-per-session (R34.1);
3. declaring that a late execution starts with an offset (R34.9).

**Expected behavior:** the same on every device class that renders an
image overlay (D1, D3, D4); D2 and D5 skip the window, as in UC-03.

- **Declaring nothing — the rewind.** Playback reaching 10:00 again is a
  new execution (R34.6). The Player resolves again, because the earlier
  resolution was usable only for its own execution (R34.6, R36.4), and
  the APS may return other ads. The new execution has its own cap, and
  fires every beacon of what it presents. A
  dismissal the viewer made the first time (R35) does not carry over: it
  belonged to the earlier execution.
- **Once-per-session — the rewind.** The first execution consumed the
  window when A began rendering (R34.3). At the second entry the Player
  leaves the programme uninterrupted and fires nothing (R34.1).
- **Once-per-session — a seek over the window.** A viewer who seeks from
  09:55 to 10:40 crosses the window without an ad beginning to render;
  the window is not consumed, and a later rewind into it presents it
  (R34.1).
- **Declaring nothing — the seek to 10:15.** A late execution (R34.9).
  The Player presents the sequence from A; the window ends at 10:30, so
  B is cut there, 5 s in, and C is not presented (R40).
- **Declaring the offset — the seek to 10:15.** The point of the sequence
  15 s from its start is 5 s into B. A is not presented; B is presented
  from its 5th second, and its beacons timed before that second do not
  fire (R34.9); C follows and ends with the window.

**What this demonstrates:** returning to a window is what the base
specification makes it for its own events — a new execution, resolved
anew — and the two declarations the base offers its events, executing
once and starting with an offset, are what a Publisher writes to depart
from that.

### UC-22 — A linear mid-roll inside an overlay window, with no relation declared

**Scenario:** A VOD programme carries an overlay opportunity window from
20:00 to 21:00, maximum duration 60 s (R4), resolved to two image
candidates of 30 s each, A and B. At
20:20 the programme carries an inherited linear insertion
(`InsertPresentation`, UC-02) of 30 s. The window declares no relation
to it (R40.1).

**Publisher intent:** an overlay over the programme and a linear break
inside its span, each presented on its own.

**Expected behavior:** on every device class that renders the overlay
(D1, D3, D4; D2 and D5 skip it, as in UC-03):

- **20:00–20:20.** The window's execution begins: A is presented.
- **20:20, the break.** The Player executes the insertion with its base
  semantics (R40.4). A is suspended 20 s in; nothing of the window is
  presented over the break and none of its beacons fire. The 30 s of
  the break do not accrue against the window's cap (R4.11).
- **The programme returns at 20:20**, inside the window's range: an
  insertion resumes the programme where it stopped (`RT = PRTA`,
  §5.16.2.2, Table 57). The Player resumes the same execution: A from
  its 20th second, then B, until the window ends or the cap is reached.
  It does not resolve again and, had the window been declared
  once-per-session, would not count it a second time (R40.4).
- **A replacement instead of an insertion.** With a 30 s
  `ReplacePresentation` at 20:20, the programme returns at 20:50, still
  inside the window: A resumes from its 20th second, and the window ends
  at 21:00 with A's last 10 s, so B is not presented. Had the
  replacement ended after 21:00, the programme would return outside the
  window and the execution would have ended.
- **Legacy Player** — plays the break and ignores the window (UC-07).

**What this demonstrates:** coming back from a linear event is not
entering the window. The Player made that cut, and the same execution
continues; what starts a new execution is the viewer moving the playhead
(UC-21).

### UC-23 — A third-party ad whose media runs longer than declared

**Scenario:** A VOD programme carries an inherited linear insertion at
10:00 (`InsertPresentation`, UC-02), maximum duration 30 s (R4),
resolved to a List MPD of two 15 s ads, A and B. A's third-party encode
declares 2 s segments that are 2.2 s long, so its media runs about 1.5 s
past its declared 15 s.

**Publisher intent:** a 30 s break of two 15 s ads, whatever the ad
media does.

**Expected behavior:** on every device class (D1–D5):
- **0–15 s of the break.** A is presented; its beacons fire on its
  declared schedule. At 15 s A ends (R4.5); its surplus media is not
  shown.
- **15–30 s.** B starts at 15 s, from its beginning, and plays whole;
  the cap is not reached early.
- **The programme returns at 10:00** (`RT = PRTA`, Table 57).
- **The same candidate as the video option of an overlay** (D1, D2;
  D3–D5 select an image option or skip, as in UC-03): removed at its
  declared duration.
- **Legacy Player** — executes the break with its base semantics
  (§5.16) and ends A at its declared duration, as its Period ends.

**What this demonstrates:** a declared duration is a promise the Player
keeps for the ad, so a defective encode costs its own surplus and
nothing of the ads after it.
