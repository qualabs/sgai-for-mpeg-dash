# Glossary

Defines the technical terminology used across this body of documents.
Terms appear in the order they're first introduced in `01-intro.md`
through `08-dash-extension-rules.md`.

- **SGAI (Server-Guided Ad Insertion)**: pattern where the ad decision
  is made server-side (by an Ad Decision Server) rather than by the
  client. The MPD carries event references; when the playhead reaches
  one, the Player resolves a URL (served by the Ad Presentation
  Server) that returns a document describing the ad(s) to render.
  Reduces client-side stitching fragmentation and centralises
  inventory control.
- **Linear ad**: ad whose form takes over the primary content
  surface during a slot. The generic timing positions of a linear ad
  are pre-roll, mid-roll, and post-roll; the positions this edition
  supports are enumerated in R12 of
  [`03-requirements.md`](03-requirements.md) (post-roll is out of scope
  for this edition). The Player switches its rendering source from the
  main timeline to the ad timeline and back.
- **Non-linear ad**: ad that *coexists* with the primary content; it
  does not interrupt playback. Rendered as an overlay or as a
  side-by-side composition.
- **Anchored (non-linear window)**: what a non-linear ad is tied to on
  the timeline while it is shown. An overlay or squeezeback window is
  anchored to the media-time range it declares; a pause window is
  anchored to a viewer pause that happens inside its range. See R40 in
  [`03-requirements.md`](03-requirements.md).
- **Execution (of an opportunity window)**: one presentation of a
  window, begun each time the playhead enters its range (R34.6) or, for
  a pause window, by a qualifying pause; the base specification's term
  for an event (§5.16.2.2). An execution that begins after the window's
  start is a late execution (R34.9). See R34 in
  [`03-requirements.md`](03-requirements.md).
- **Overlay**: umbrella term for any non-linear ad surface (a surface
  composited on top of the primary content, or a squeezeback that
  shrinks the primary content to share the frame). The concrete ad
  types and visual placements are defined and maintained by the IAB;
  this spec references the IAB definitions normatively and does NOT
  introduce new ones. The subset this edition supports is enumerated in
  R12 of [`03-requirements.md`](03-requirements.md): overlay (corner /
  bug, lower-third), squeezeback (L-shape, side-by-side /
  double-box), and pause-ad. R12 is the authoritative edition-scoped
  list; the IAB CTV Ad Format Guidelines remain the authoritative
  source for the definitions themselves: "Ad Format Guidelines for
  Digital Video and CTV" v2.0 (final, 2026-07-22), `v2.0.md` at commit
  `1c3cfa68c11d` (2026-06-22), lines 58-70:
  https://github.com/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/blob/1c3cfa68c11db238de1ca91691a6d713c8b54a93/v2.0.md
- **MPEG-DASH 6th edition**: revision of ISO/IEC 23009-1 that
  introduced the `InsertPresentation` and `ReplacePresentation`
  constructs for linear SGAI.
- **Base specification**: MPEG-DASH 6th edition (ISO/IEC 23009-1),
  the standard this specification extends. "Base" is used when the
  point is that a rule comes from that standard and not from this one.
- **MPD (Media Presentation Description) / Manifest**: the XML
  document a DASH player consumes to play media. It describes
  Periods, AdaptationSets, Representations and (with 6th edition)
  ad-related events.
- **ListMPD**: the resolution document returned by the APS in the
  6th edition linear SGAI flow. The `InsertPresentation` /
  `ReplacePresentation` event in the main MPD points to a URL; that
  URL (served by the APS) returns a `ListMPD` describing the ad
  presentation. The APS derives the `ListMPD` from the decision
  document the ADS produced. The presentation options an ad offers appear in the
  ListMPD; when an ad offers more than one they appear as an ordered
  list whose document order is the Player's preference order (R5).
- **Capability parameter**: one of the closed set of parameters R29
  reserves (R29.1), which the Player MAY attach to the resolution
  request to state one capability axis of its device. Its rules are in
  R29; the device classes are combinations of these axes (R3).
- **Presentation option**: a (form + layout) pairing offered for an
  ad candidate. A candidate carries one or more; when it carries
  several they appear as an ordered list and document order is the
  preference order the Player follows. A candidate carrying exactly one
  leaves the choice with the APS (R5).
- **InsertPresentation** *(DASH 6th ed, §5.16.3)*: signals an
  Alternative MPD Insertion event — the alternative Media Presentation
  is *"inserted in the media time of the Main Presentation, i.e.
  time-shift the part of the Main Presentation which is played after
  the alternative Media Presentation"* (§5.16.1). The base
  specification names no content type for it: *"A **key use case** for
  this is advertisement"* (§5.16.1), which is one use among others it
  lists, blackouts included. **This specification uses it for
  splice-style ad insertion**, and that is a use of the construct, not
  its definition.
- **ReplacePresentation** *(DASH 6th ed, §5.16.4)*: signals an
  Alternative MPD Replace event — the alternative Media Presentation
  *"may replace a portion of the main Media Presentation. In this case,
  the main Media Presentation is not being output, but its media time
  progresses at the same speed as the currently playing alternative
  Media Presentation"* (§5.16.1). **This specification uses it for
  break-style ads**; the construct itself carries no such restriction,
  and UC-14 exercises a replacement that is not advertising at all.
  Neither this nor InsertPresentation tells a Player whether its
  alternative presentation is an ad; how a non-linear window relates to
  either is declared on the window (R40).
- **ADS (Ad Decision Server)**: external server that decides which
  ads to serve for a given slot and responds with a **decision
  document** — typically VAST (IAB), though the ADS is not bound to
  VAST and MAY emit another format. Owns targeting, frequency
  capping, brand safety filtering, fill-rate logic, ordering, and any
  business-side decisioning, plus authority over the tracking
  schedule. Does NOT convert its output into the MPD-native / SGAI
  resolution document (that is the APS), and is not responsible for
  enforcing the Publisher's MPD-level constraints.
- **APS (Ad Presentation Server)**: external server that sits between
  the Player and the ADS. Exposes the endpoint the Player resolves
  (referenced by the Publisher in the MPD event `@uri`), calls the
  ADS, and **converts whatever the ADS emits — VAST (IAB) or any
  other decision format — into the MPD-native / SGAI resolution
  document** the Player understands (`ListMPD` or single-period
  alternative MPD for linear, the overlay resolution document for
  non-linear). Translating any ADS output into the resolution
  document this spec defines is the APS's responsibility; the
  conversion itself is not defined by this spec. Translates the
  ADS-declared tracking events into DASH callback events. Not the
  ad-decisioning authority and not the constraint enforcer — a
  translation / presentation layer (decision document in, resolution
  document out).
- **Player (Video Player)**: client-side component that reads the
  MPD, queries the APS, validates the response against the MPD
  constraints, selects the ad, and composes it on screen. It is the
  enforcer of the Publisher's policy.
- **Publisher**: the entity that owns the primary content and the
  viewer's screen. Declares ad opportunities in the MPD (where in
  the timeline, what kind of slot, what layouts are allowed, what
  duration constraints apply). (Previously named
  "Broadcaster / Content Owner".)
- **IAB CTV Ad Format Guidelines**: IAB Tech Lab's "Ad Format
  Guidelines for Digital Video and CTV" v2.0 (final, 2026-07-22), pinned
  as under **Overlay**: the ad types, placements and spatial bounds this
  proposal defers to instead of redefining its own layout system. R10
  of this proposal explicitly aligns with it.
- **SCTE-35**: ANSI/SCTE digital program insertion cueing standard;
  the markers that signal where ad opportunities exist in a stream.
  The current prototype consumes SCTE-35 markers (via Morpheus) and
  turns them into DASH dynamic events.
- **SVTA (Streaming Video Technology Alliance)**: industry consortium
  that hosts working groups on video tech topics. The Advertisement
  WG is the venue where this proposal is being incubated outside of
  The industry WG and MPEG.
- **DASH-IF (DASH Industry Forum)**: industry body responsible for
  guidelines and interop on top of the MPEG-DASH base spec. Adjacent
  to the SVTA Ads WG for our purposes.
- **MPEG WG (more precisely the MPEG Systems WG that hosts DASH)**:
  the formal standards body where MPEG-DASH itself is maintained.
  Chair: an MPEG-DASH contributor.
- **Brand safety**: the requirement that the actual creative shown to
  a viewer satisfies the Publisher's policy on prohibited content.
  In the AI-generated-ads pipeline that the prototype experiments
  with, brand safety becomes an explicit pipeline stage (prompt-level
  guardrails plus post-generation content classification) rather than
  a property of a curated ad pool.
- **Foreign-namespace open content** *(DASH §5.2.1)*: DASH's normative
  extension mechanism allowing XML elements and attributes from non-
  DASH namespaces under any DASH container, via the
  `<xs:any namespace='##other' processContents='lax'/>` declaration on
  every container in the MPD schema. Legacy clients remove such
  elements, and a baseline child nested inside one carries no legacy
  guarantee (DR-3 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
- **ImportedMPD** *(DASH 6th ed)*: DASH element that imports an
  external MPD by URI from a parent (typically a ListMPD-level
  `<Period>`). §5.3.2.6 binds the imported document to the SPS
  profile (DR-1 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
- **Interoperability Point URI** *(DASH 6th ed, §8.1)*: the URI of a
  set of restrictions defined outside the base document, declared in
  `MPD@profiles`. §8.1 recommends that such external definitions be
  called Interoperability Points rather than profiles, and makes the
  owner of the URI responsible for their semantics. Required when a
  custom delivery format is introduced for AdaptationSet /
  Representation carriage (DR-4 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
- **Single-Period Static (SPS) profile** *(DASH 6th ed, §8.15)*: DASH
  profile constraining the document to a single Period and inheriting
  §7.3 verbatim, which limits every Representation's `@mimeType` to
  the IETF RFC 4337 registry (`video/mp4`, `audio/mp4`,
  `application/mp4`). All MPDs reached via `<ImportedMPD>` are bound
  to SPS (DR-1 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
- **Sub-MPD**: an MPD reached via `<ImportedMPD>` from a parent
  ListMPD or primary MPD. SPS-conformant by construction (DR-1 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
- **Primary content**: the programme the viewer chose to watch — the
  film, the episode, the live channel — as distinct from any ad. It is
  what the MPD describes before any SGAI construct is added, and what
  the Player is playing when it reaches an ad opportunity. This
  specification uses the term wherever a rule has to say which of the
  two timelines it governs, because "the content" alone is ambiguous
  once ads are in the manifest.
- **Resolution document**: the document an Ad Presentation Server
  returns when a Player resolves an ad opportunity's URL, describing
  the ad or ads to render and how. In this specification it is the
  only thing the Player ever reads about an ad: the Player never talks
  to an Ad Decision Server, so whatever format the decision arrived in
  (typically VAST, though the ADS is not bound to it) has already been
  converted by the APS into this document. For linear ads the
  resolution document is a `ListMPD` (DASH 6th ed, §8.14).
- **Document order**: the order in which elements appear in the
  document as written, which is the order an XML parser reports them
  in. This specification relies on it wherever a list expresses a
  preference: the first candidate in document order is the most
  preferred, and nothing outside the document carries that ranking.
- **Legacy Player**: a Player conforming to MPEG-DASH 6th edition that
  does not implement this specification. It is the reader every
  extension in this specification has to survive: a legacy Player
  encountering the new constructs ignores them, under the base
  standard's own rules for unrecognised elements and attributes, and
  keeps playing the primary content. It is a class of implementation
  and not a mode — no Player announces itself as legacy, and nothing
  in this specification can oblige one.
- **Spec document** *(scope label)*: the parenthesised scope on a
  conformance criterion — `(spec document)` — marking a criterion that
  binds **this specification's own text** rather than an actor at
  runtime. A criterion labelled for an actor says what a Publisher, an
  ADS, an APS or a Player must do while the system runs; one labelled
  `spec document` says what this document must or must not contain, and
  its conformance is checked by reading the specification rather than
  by observing a session. The distinction matters because the two are
  verified by different people at different moments: an implementer
  answers for the first, an editor for the second.
