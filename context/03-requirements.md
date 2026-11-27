# Requirements

> R2 anchors on the four-actor model defined in
> [`02-actors.md`](02-actors.md). Use cases that exercise these
> requirements across device classes and ad opportunity types live in
> [`04-use-cases.md`](04-use-cases.md).

The requirements below govern the design of the proposal. They are
grouped into functional, governance / non-functional, and
out-of-scope. Each numbered requirement is referenced later in design
discussions; any design choice that conflicts with one must explicitly
state the conflict and the justification. This section mirrors the
working doc verbatim.

## How requirements are written

This specification defines three interfaces: what the Publisher writes in
the MPD, the request the Player sends the APS, and the resolution document
the APS returns. The "Interfaces" section lists every element of each, and
the criterion that defines it.

1. The meaning of an element is written once, in a criterion held by the
   party that writes the element (the Publisher, the APS, or the
   specification document; for the request, the Player), including its
   effect, with the strength of the obligation it states. Every other
   criterion, and every use case, cites it by identifier and does not
   restate it.
2. A criterion on what an actor does is written only when it does not
   follow from the meaning of what the document carries: an order, a
   fallback, what to do when something fails, is missing, does not
   conform or arrives late, a device limit, a computation, when something
   happens, a chain between actors, or a guarantee of interoperability
   that has to be stated to hold.
3. Identifiers are stable. A criterion that is merged into another, or
   withdrawn, keeps its identifier out of use, and the "Retired
   identifiers" table says where its content went.

Inside each requirement, the criteria on the document come first and the
criteria on behaviour after them.

## Interfaces

Each table is an index: one row per element, and the criterion that
defines its meaning. The meaning is in the criterion and nowhere here.

### I-MPD — what the Publisher writes in the MPD

| Element | Defined in |
|---|---|
| Family of a non-linear window | R40.9 |
| Media-time range of an overlay or squeezeback window | R40.9 |
| Range of a pause window | R31.1 |
| Maximum duration of an overlay or pause slot | R4.1 |
| `@maxDuration` of an inherited linear event | R4.8 |
| A maximum duration of zero | R4.7 |
| `@clip` of an inherited linear replacement | R4.6 |
| Timeline the cap is measured on | R4.11 |
| The cap on a pause slot | R31.2 |
| `@allowedLayouts`, declared | R38.1 |
| `@allowedLayouts`, absent | R38.1 |
| Layout token vocabulary | R12.2 |
| Composition each layout token denotes | R12.5 |
| Custom region | R39.2 |
| Once-per-session declaration | R34.1 |
| When a once-per-session window is consumed | R34.4 |
| Earliest-resolution offset: value, anchor and default | R36.1 |
| Ad-audio allowance | R41.2 |
| Relation to the inherited linear events: what each relation means | R40.9 |
| Relation to the inherited linear events: optional, at most one, pause only on top | R40.1 |
| Windows declared in an alternative presentation's `MPD` | R40.2 |
| One `EventStream` per family and Period | R20.2 |
| `PlayList` metric request (`Metrics`) | R33.4 |
| `@skipAfter` of an inherited linear event | R35.8 |
| `@executeOnce` and an execution that produces no ad | R34.4 |
| Executions of an overlay or squeezeback window | R34.6 |
| Late execution: default and start-with-offset | R34.9 |

`EventStream@value` on an SGAI scheme has no meaning this file defines:
[`06-naming-and-namespaces.md`](06-naming-and-namespaces.md) fixes it.

### I-REQ — the request the Player sends the APS

| Element | Defined in |
|---|---|
| Event URL the request is sent to | R18.1 |
| Transport: query parameters, not the MPD URL-parameter template | R29.1 |
| `sgai-video-decoders` | R29.1 |
| `sgai-image-over-video` | R29.1 |
| `sgai-html-over-video` | R29.1 |
| `sgai-custom-layout` | R29.1 |
| `sgai-ad-audio` | R29.1 |
| `sgai-allowed-layouts` | R29.1 |
| `sgai-custom-region` | R29.1 |
| `sgai-ad-audio-allowed` | R29.1 |
| Which parameters are optional | R29.2 |
| An absent capability parameter | R29.7 |
| A parameter with no value is omitted | R29.3 |
| Vendor prefix on a non-reserved parameter | R29.4 |
| A capability value is the device's real capability in the session | R29.10 |
| Device class (derived from the parameters; does not travel) | R3.1 |

### I-RES — the resolution document the APS returns

| Element | Defined in |
|---|---|
| Family of the document against the slot's | R20.4 |
| A document with no candidates | R30.1 |
| Order of the candidates | R7.1 |
| Presentation options of a candidate, and their order | R5.1 |
| What the options represent | R5.8 |
| An option's `@layout` and ad-type metadata | R12.3 |
| Creative form and `mimeType` | R15.2 |
| URL of a non-AV asset | R24.1 |
| Declared duration of a form | R19.3 |
| Rectangle of a `custom` option | R39.4 |
| Background of a double-box | R26.1 |
| Creative of an L-shape and of the frame | R27.1 |
| Audio declared on an option | R41.3 |
| Carrier of time-bound beacons | R13.1 |
| Time anchor and firing of time-bound beacons | R13.1 |
| Scope of a beacon's `@id` | R6.5 |
| Beacons attached to an option or to the candidate | R13.6 |
| Occurrence beacons | R42.1 |
| Viewability beacons | R47.1 |
| ClickThrough carrier and its click-tracking | R28.1 |
| Click-tracking fired when the ClickThrough is activated | R28.1 |
| The ClickThrough destination, on activation | R28.1 |
| Whether the slot is dismissible | R35.1 |
| Delay before the slot is dismissible | R35.2 |
| Behaviour when pause candidates are exhausted: declaration and default | R32.1 |
| What `repeat`, `request-again` and `stop` mean | R32.1 |
| How long the resolution remains usable | R36.4 |
| Application metadata (`AdSystem`, `AdTitle`) | R23.1 |
| Creative identifiers | R23.2 |
| Verification resources | R44.1 |
| Regulatory disclosure | R48.1 |

## Design principles

The following principles govern any decision made when authoring the
constructs of this specification. They are intentionally generic;
concrete requirements that follow are constrained by them.

- **DP-1. Keep It Simple — information must not be redundant.**
  Between a simple structure and a more complex one that can
  introduce unnecessary errors, the simpler one is always preferred.
  A construct MUST NOT carry information that is already determined
  by its own context — its element name and namespace, the parent
  construct that contains it, or another attribute on the same
  construct. Redundancy invites contradiction; contradiction invites
  silent bugs.
- **DP-1.1. No "future flexibility" placeholders.** A construct
  MUST NOT be introduced "just in case a future edition relaxes
  it". Constructs whose only admissible value matches the
  construct's default OR is fixed by another rule
  MUST NOT exist in the spec. The argument "we might want this
  attribute later" is explicitly rejected — good ideas for the
  future stay in the future, they do not enter the spec
  speculatively. Less is more.
- **DP-1.2. Single source of truth.** When the same value or
  relationship appears in multiple places in the spec or in a
  generated MPD, exactly ONE declaration is canonical and the
  others MUST be derived from it (computed at runtime by the
  implementer, not duplicated in the markup). Duplicating a
  value across attributes invites silent drift when one is
  modified and the other forgotten. Two declarations the base
  specification itself provides, and reconciles by its own rule, are
  not a duplication under this principle; the base rule is adopted
  (R1.5). A Linked Period's `@duration` and its Imported Period's
  `Period@duration` are such a pair: DASH §5.3.2.6.3 step 3)d)iii keeps
  the smaller of the two.
- **DP-2. Obligations are positive.** When the spec states what an
  actor MUST do, it states the positive obligation — the action,
  the construct, the value. The spec does NOT enumerate
  prohibitions. The space of "what is forbidden" is unbounded;
  declaring it exhaustively is impossible and a long list of
  "MUST NOT" items invites confusion and silent gaps. Instead,
  the positive obligation defines the contract; anything outside
  the positive obligation is implicitly out of scope. What
  changes is which side of the line the obligation sits on, not
  whether there is one: the normative modal stays. (For
  example: instead of saying "the Player MUST NOT fire tracking
  beacons after the slot end," say "the Player MUST fire
  tracking beacons within the slot window.")
- **DP-3. Maximize the ad opportunity, never at the cost of
  playback.** When a design choice affects how fully an ad
  opportunity can be used, prefer the option that uses it most —
  subordinate always to one hard invariant: applying this
  specification MUST NEVER break primary-content playback, so when
  an opportunity cannot be honoured, graceful skip-and-continue is
  mandatory. The first consequence: **an opportunity is given up only
  after every way of filling it that the manifest declares has been
  tried.** When one fails — the resolution yields nothing, or the
  device can render none of its candidates — the next overlapping
  window or the declared fallback is attempted (R20.1, R40.3) before
  the Player continues with the primary content.
  This invariant is not this specification's invention. The
  base specification states it for its own execution model — *"If no
  event can be successfully executed, the playback continues
  uninterrupted"* (§5.16.2.2.5), and *"A failed execution results in
  smooth continued playback of the main media presentation"*
  (§5.16.2.2.6) — and what this principle does is extend the same
  guarantee to the constructs added here. Which ads fill the
  opportunity, and the revenue they yield, are the ADS's concern, not
  this specification's.
- **DP-4. What can identify the viewer is optional to send, and says so.**
  Information about the device or the viewer that the Player originates
  and discloses to another actor — a capability, a measurement, a
  determination it makes — MUST be optional for the Player to send, and
  the specification MUST carry a privacy note where it defines that
  information, stating what it discloses. Executing an instruction the
  resolution document carries, such as firing a beacon whose URL the APS
  wrote complete (OOS-10), is not information the Player originates.

## Requirements

Requirement numbers are **stable identifiers, not positional ones**:
a requirement's number never changes once assigned. The requirements
below are grouped into thematic sub-sections for navigation; within
each sub-section they appear in ascending numeric order, so numbers
are deliberately non-contiguous within a section. Cross-references
throughout the spec are by number ("per R13", "see R20"), never by
position, so a requirement keeps its meaning regardless of where it
sits.

### Core invariants (read first)

The requirements below are grouped into thematic sub-sections, but a
handful are foundational: they depend on nothing else in the set, and
everything else is built on top of them. A reader new to the spec can
start from these, then drop into the full text. Each is defined in full
in the section noted below; the numbers are stable identifiers, not
positions.

| Req | Core invariant (one line) |
|---|---|
| R1 | SGAI extends MPEG-DASH 6th edition without breaking it; a legacy Player ignores the new constructs and keeps playing, and where the base already answers a question its answer wins. |
| R2 | Four actors, fixed roles: the Publisher declares, the ADS decides, the APS converts, the Player validates and renders. |
| R4 | The Publisher declares a maximum on every overlay and pause slot; the Player enforces it even mid-ad, and what it bounds depends on the family. An inherited linear event keeps the base rule: its maximum is optional and unbounded when absent. |
| R5 | Candidates carry one or more renderable options in preference order; the Player renders the first its device can satisfy, and a single-option candidate leaves the choice with the APS. |
| R11 | Independent of VAST, and covers what a VAST-based ADS expresses. |
| R12 | A fixed, closed set of IAB ad types (linear, overlay, squeezeback, pause-ad); nothing else is in scope. |
| R18 | The Player-visible interface is specified, including what the Player sends on the resolution request; the APS-to-ADS and ADS-side APIs are out of scope. |
| R22 | At most one non-linear ad form is active on screen at any instant. |
| R35 | The viewer may dismiss a whole ad slot; on overlay and pause the APS declares whether that is allowed and after how many seconds, and a linear slot follows the base specification's own skip declaration and its default. |
| R36 | An overlay or pause opportunity may be resolved ahead of time, within the offset the Publisher declares or 60 seconds when it declares none, and the APS declares how long that resolution keeps. |
| R37 | A pause is what the viewer experiences; any mechanism that suspends the content and resumes it where it stopped is one. |
| R38 | When a non-linear slot declares its allowed layouts, the Player forwards them to the APS and still checks what comes back; a slot that declares none admits only its own family's layouts. |
| R39 | An optional `custom` overlay layout: the APS places the overlay in a rectangle given in percent of the video, inside a region the Publisher may bound. |
| R40 | A non-linear window is presented only over the presentation that declares it, unless the Publisher declares on it that it supersedes the linear event it overlaps or is composited on top of it. |

### Contract foundations

Requirements that fix what the proposal extends and the contract it
must respect — the MPEG-DASH baseline, the actor responsibilities,
and the boundaries of what this spec does and does not define.

- **R1. MPEG-DASH 6th edition compliance and graceful degradation.**
  *Gist: SGAI extends MPEG-DASH 6th edition without breaking it; a Player that does not implement the new constructs ignores them and keeps playing the primary content, and where the base specification already answers a question, its answer is the one adopted.*

  The solution MUST extend MPEG-DASH 6th edition without breaking
  existing semantics. Backward compatibility is mandatory, and it is a
  property of the document rather than an obligation on a Player this
  specification cannot bind (DR-8, ADR 0009): every new construct
  introduced by this proposal MUST be placed at an MPEG-DASH 6th
  edition extension point whose base semantics let a Player that does
  not implement this specification ignore it and continue playing the
  primary content uninterrupted. The expected behavior of a legacy
  Player encountering the new constructs is captured as **UC-07**
  in [`04-use-cases.md`](04-use-cases.md).

  **Conformance criteria** (runtime + document-level):
  - **R1.1** (spec document): Every SGAI construct introduced by this
    proposal MUST sit at an extension point where removing it, as a
    Player that does not implement this specification does under the
    base rules for unrecognised elements and attributes (§5.2.1),
    leaves a valid MPD whose primary content plays uninterrupted.
  - **R1.2** (Publisher / spec document): Every new SGAI construct
    introduced by this proposal MUST be expressed using one of the
    extension points enumerated in
    [`08-dash-extension-rules.md`](./08-dash-extension-rules.md):
    foreign-namespace open content (§5.2.1, DR-2 / DR-3),
    application-level Event Streams (§5.10), or vendor descriptor
    schemes (§5.8.4.8 / §5.8.4.9). New constructs MUST NOT be
    introduced by paths that violate the §5.3.2.6 / §8.15 / §7.3 /
    RFC 4337 chain when reached via `<ImportedMPD>` (DR-1) or by
    inline AdaptationSet / Representation under a ListMPD-level
    Period (DR-5). Annex F (DR-4) is admissible only when (a) the
    construct genuinely requires DASH segment-delivery semantics
    for a non-ISO-BMFF format, and (b) the spec is willing to
    publish a new Interoperability Point URI. The enumeration governs
    constructs added to a document a Player that does not implement
    this specification reads. The non-linear resolution document
    (DR-10) and the reserved parameters of the resolution request
    (R29) are reached only through a construct at one of those
    extension points, and are outside the enumeration.
  - **R1.3** (Publisher / spec document): The specification MUST NOT alter
    or override the semantics of any pre-existing MPEG-DASH 6th
    edition construct.
  - **R1.5** (spec document): Where the base specification already
    defines a behaviour, a default or a construct for a question this
    specification has to answer, the base specification's answer takes
    precedence: this specification adopts it and cites it. It defines
    its own answer only where the base specification gives none, and
    declares that answer as an extension. A decision that departs from
    the base answer anyway is an exception recorded with its reason.
    ADR 0006 records the principle.
  - **R1.4** (Player): When rendering an accepted ad fails at runtime
    after it has begun (for example a decode error, or a mid-ad network
    loss), or its candidate is malformed, the Player MUST abort that ad.
    A resource of an option that fails on its first request is not a
    runtime failure: R5.9 governs it. When the attempt ends with no candidate rendered, it produced
    no ad and R20.1 governs what follows; otherwise the Player MUST
    continue playing the primary content uninterrupted. A candidate that
    began rendering and was then aborted counts as rendered: the Player
    continues with the primary content, and R20.1 does not apply. This matches
    what the base specification already requires of its own execution
    model (§5.16.2.2.6); the criterion states it for the constructs
    added here rather than introducing it.
  - **R1.6** (Player): When presenting a non-linear ad degrades the
    playback of the primary content — for example the primary content
    renders at a frame rate below the expected one, or its audio
    carries clicks — the Player MUST end that ad and treat it as a
    runtime failure under R1.4, firing its failure beacon when it
    carries one (R42). How the Player detects the degradation is the
    Player's own decision.
  - **R1.7** (Player): An insertion does not trigger itself again:
    resuming inside the same event's active interval is not entering it
    (MPEG-DASH 6th edition §5.16.2.2.1).

    Note: this looks obvious, and it is the intent of MPEG-DASH 6th
    edition. It is stated because the letter of that edition says
    otherwise: when an insertion ends, §5.16.2.2.5 step 1a resets the
    event queue, and the reset re-adds every event still active at the
    return point, so read literally an insertion with
    @executeOnce="false" would run again in a loop. Its informative
    Annex A.14.5 does not do this.

    Implementation note: every transition, into an ad and back to the
    primary content, is expected to be imperceptible: no black frames, no
    frozen frame, no visible gap. A Player achieves it by preparing the
    next presentation ahead of time (for example, preloading its first
    segments before the transition). MPEG-DASH 6th edition does not
    quantify this, and neither does this specification.
  - **R1.8** (Player): An event at the end of its Period still fires:
    an on-start event whose presentation time equals the end of its
    Period is dispatched when the presentation reaches that end.

    Note: this looks obvious. It is stated because MPEG-DASH 6th edition
    dispatches an on-start event at the presentation time of its media
    sample (Annex A.13.7), and at the very end of a Period there is no
    sample: the last frame starts slightly before it. Read literally, a
    Player could never fire such an event, and that is where the
    `complete` beacon of every ad converted from VAST falls.
  - **R1.9** (Player): When the alternative is a live presentation, the
    Player SHOULD start it at its live edge minus the same delay at which
    it was playing the primary content, so the viewer sees the
    alternative with the same latency as the main presentation.
    MPEG-DASH 6th edition says a live alternative "always starts at the
    live edge" (§5.16.2.2.6), with the live edge defined as wall-clock
    time NOW; no Player plays exactly at NOW, so each one picks a delay,
    and this criterion says which. Where that is not possible, the
    Player starts it as close to that point as it can.

- **R2. Honour the actor's responsibilities.**
  *Gist: Four actors with fixed roles: the Publisher declares constraints, the ADS decides which ads to serve, the APS converts that into the resolution document, and the Player validates and renders.*

  The design must
  enforce the separation defined in the Actors and Responsibilities
  section: the Publisher declares constraints, the ADS decides which
  ads to serve and emits its decision document, the APS converts that
  decision into the resolution document the Player reads, and the
  Player validates and renders. New mechanisms must be expressible within this contract.

  **Conformance criteria** (runtime + document-level):
  - **R2.1** (Publisher): Constraints applicable to an ad slot
    (max duration, opt-in policies, layout templates) MUST be
    declared by the Publisher in the `MPD`, not inferred at
    runtime by the ADS, the APS, or the Player.
  - **R2.2** (ADS + APS): The ADS MUST decide which ads to serve and
    output them as its decision document — typically VAST, though the
    ADS is not bound to it. The APS MUST convert that output into the
    resolution document carrying the ad candidates. Enforcing the
    Publisher-declared constraints (e.g. the slot duration cap) is the
    Player's obligation under R2.3. This specification places no such
    obligation on the ADS, and on the APS only the layout and region
    constraints and the audio allowance the Player forwards on the
    resolution request (R38.4, R39.4, R41.5).
  - **R2.4** (spec document): Every new mechanism introduced by the
    specification MUST be expressible within the four-actor contract; any
    mechanism that would require an actor to take on a
    responsibility outside its role MUST be rejected or redesigned.
  - **R2.3** (Player): The Player MUST validate the candidates in
    the resolution document against Publisher-declared constraints
    and render only those that satisfy them.

- **R11. Independent of VAST, compatible with what VAST expresses.**
  *Gist: The spec never depends on VAST or any specific VAST version, and covers the ad behaviours a VAST-based ADS can express; VAST references are illustrative only.*

  The specification MUST NOT depend on any
  specific version of VAST or on VAST as a protocol. Examples that
  show interoperability with a specific VAST version are
  illustrative only — conformant implementations MUST be
  VAST-version-agnostic, and the spec MUST NOT impose VAST as a
  precondition for any actor.

  **Conformance criteria**:
  - **R11.1** (spec document): The normative chapters of the spec
    MUST NOT cite a specific VAST version as required.
  - **R11.3** (spec document): A normative statement MUST NOT require
    VAST, and MUST NOT describe an actor's behaviour in terms that
    only a VAST deployment satisfies. Naming VAST as the typical case
    is permitted where the same sentence states that the actor is not
    bound to it. Everything beyond a named typical case — a field
    mapping, a message example, a version — MUST be in an annex or in
    a non-normative note explicitly flagged as illustrative.
  - **R11.4** (spec document): The spec MUST cover the ad behaviours
    a VAST-based ADS can express, so that an APS fed by VAST can
    build a resolution document for each of them using only the
    semantics this spec defines. Independence from VAST is a
    constraint on what the spec cites, not a licence to leave
    uncovered what the deployed ecosystem already does.
  - **R11.5** (spec document): An annex SHOULD carry a worked
    example of an APS building a resolution document from a VAST
    response, because that is how the resolution document is
    produced in practice. The annex is illustrative: it constrains
    no implementation and defines no semantics.
  - **R11.2** (Player): A Player MUST be able to operate regardless
    of whether the ADS uses VAST. The Player never talks to the ADS
    directly; it reads only the resolution document the APS produces.
    This spec starts from the resolution document — the conversion
    from the ADS's decision format (VAST or otherwise) into the
    resolution document is performed by the APS and is NOT defined by
    this spec. The ADS-side protocol (VAST or otherwise) is internal
    to the ADS / APS pair, not the spec's Player-facing contract.

- **R18. The APS-to-ADS and ADS-side API contracts are not defined by this spec.**
  *Gist: The spec defines only the Player-visible interface; the APS-to-ADS and ADS-side APIs are out of scope and agreed bilaterally.*

  This specification does NOT define the URL syntax, parameter
  names, request payload, response payload, or any other aspect
  of the APS-to-ADS API, nor of the ADS-side API. The specification
  documents only the **Player-visible interface** — the MPD event
  URL referenced by the Publisher (which resolves to the APS), and
  the resolution document the APS returns (`ListMPD` or
  single-period alternative MPD). It does NOT define (a) the
  request/GET used to obtain the ADS's decision document, nor (b)
  the format of that decision document (VAST or otherwise). It
  treats the APS internal contract (how the APS invokes the ADS,
  obtains its decision document, and converts it, the decisioning
  inputs, frequency-cap signals) as opaque, agreed bilaterally
  out-of-band.

  **Conformance criteria** (document-level):
  - **R18.1** (spec document): The specification documents the
    MPD event URL pattern (Player-visible input, served by the APS)
    and the resolution document format (Player-visible output,
    produced by the APS).
  - **R18.2** (Publisher / APS / ADS): The APS-to-ADS contract for ad
    decisioning invocation is established and maintained by those
    parties directly, outside this specification. The Publisher's
    arrangement with the APS for the event URL remains bilateral,
    except for the parameters this specification defines on the
    Player's resolution request (R29).

- **R29. Player-declared capability parameters on the resolution request.**
  *Gist: The Player MAY attach reserved capability parameters — inputs about the device, not conclusions about what can be served — to the resolution request it sends the APS; the set is closed and enumerated here, each parameter is optional except what the slot itself declares (R38, R39, R41), and one the Player cannot or will not populate is omitted rather than sent empty.*

  This specification defines a closed set of **reserved parameters** that
  a Player attaches to the resolution request it issues against the
  MPD event URL (R29.1). Which capability parameters travel is the
  Player's decision, taken at runtime; no declaration by the Publisher,
  the APS or the ADS is required before a Player sends them. The slot
  parameters travel when the slot declares their value.

  Each capability parameter states one capability axis of the device, and the
  Player sends the axes separately: there is no parameter that names a
  device class. The device classes are combinations of these axes, and
  R3 defines them.

  *Informative note:* the values describe the device, so whoever
  implements the Player for a given device is expected to fix them for
  that device, adjusted only where the session changes them (R29.10).

  **Conformance criteria** (runtime + document-level):
  - **R29.1** (spec document): The reserved parameters are those of the
    two tables below, and no others. They are carried as query
    parameters on the resolution request; they are defined here and are
    NOT expressed through the MPD-declared URL-parameter template
    mechanism of MPEG-DASH 6th edition, whose contents are declared by
    the content author.

    The **capability parameters** are each an **input about the
    device** — what the device, or the Player on it, can do — and not a
    conclusion about which ad experiences can be served; deriving the
    second from the first is the APS's.

    | Parameter | Values | Meaning |
    |---|---|---|
    | `sgai-video-decoders` | `1`, `2`, `3` | How many video streams the device can decode and composite at once, the primary content included. `3` means three or more. A second video over the primary content, or beside it, needs `2` or more. |
    | `sgai-image-over-video` | `1`, `0` | Whether the device can composite an image together with playing video: over it, or around it as in a squeezeback. No image format is named. |
    | `sgai-html-over-video` | `1`, `0` | Whether the device can composite HTML together with playing video, in the same sense. |
    | `sgai-custom-layout` | `1`, `0` | Whether the Player supports the optional `custom` layout (R39). |
    | `sgai-ad-audio` | `1`, `0` | Whether the device can render an ad's audio in place of the primary content's audio while the primary video keeps playing. It is the capability R41.6 checks an option against. |

    Codec support is not an axis (OOS-12).

    *Privacy note:* the capability parameters describe the device, and
    each one adds to the information that can single out a device or a
    viewer (fingerprinting). Whether a Player sends them is subject to
    the privacy and personal-data policies that apply to whoever deploys
    it; this specification requires none of them (DP-4).

    The **slot parameters** each carry a value the slot declares in the
    `MPD`, so that the APS answers within what the Publisher allows.

    | Parameter | Value | Meaning |
    |---|---|---|
    | `sgai-allowed-layouts` | The slot's declared allowed layouts (R38.1), unchanged. | The layouts the APS may return an option in (R38.4). |
    | `sgai-custom-region` | The slot's declared custom region (R39.2), unchanged. | The region a `custom` option's rectangle lies in (R39.4). |
    | `sgai-ad-audio-allowed` | `1`: the slot declares the ad-audio allowance (R41.2). | The APS may return an option that declares its audio (R41.5). |
  - **R29.2** (Player): Sending a capability parameter is OPTIONAL. A
    Player conformant to this specification MAY send all of them, some
    of them, or none. A slot parameter is sent when the slot declares
    its value, as R38.2, R39.3 and R41.5 require, and not otherwise.
  - **R29.3** (Player): When the Player has no value for a reserved
    parameter, or does not disclose its value, the Player MUST omit that
    parameter entirely rather than send it with an empty or placeholder
    value.
  - **R29.4** (Player): A parameter that is not one of the reserved names
    MUST carry a vendor-specific prefix, so that reserved names added in
    a later edition cannot collide with it.
  - **R29.5** (APS): The APS MUST tolerate the absence of any reserved
    parameter and MUST be able to produce ad candidates without receiving
    any of them. An APS that requires a parameter in order to answer
    would make R29.2 unattainable for the Player.
  - **R29.7** (spec document): A capability parameter absent from the
    resolution request means its value is **undetermined** — the
    Player did not determine it, or did not disclose it. Absence does
    NOT assert that the device lacks the capability. This
    specification does not define how an APS resolves an undetermined
    value; that is the APS's decision, and two APSs that resolve it
    differently are both conformant.

    *Informative note:* an APS that does not know a capability can
    return every option the advertiser allowed and leave the choice to
    the Player's check (R5.6), which keeps every device that could
    render one of them.
  - **R29.10** (Player): The capability the Player declares on the
    resolution request, and the one it checks options against (R5.6),
    is assumed to be the device's real capability in that session, with
    the primary content as it is being played. Getting it right in every
    situation — with or without content protection, on a secure decode
    path, while the output is routed to an external device — is the
    responsibility of the Player, or of whoever implements it. A device
    that can run a second decoder only while the primary content is
    unprotected MUST NOT declare, or rely on, that decoder while the
    primary content is protected.

### Opportunity declaration

Requirements that define what the Publisher and the IAB declare about
an ad opportunity before any ad is selected — the slot cap, the
admissible ad-type vocabulary, and the admissible creative carriers.

- **R4. Publisher-declared max slot duration, Player-enforced.**
  *Gist: The Publisher declares a maximum on every overlay and pause slot, and the Player enforces the maximum a slot declares, cutting mid-ad rather than overrunning; what it bounds depends on the family, an inherited linear event keeps the base rule that an absent maximum is unbounded, and the ADS is not responsible for it.*

  The Publisher declares a maximum on each ad slot. On the non-linear
  slots this specification defines the declaration is required; on an
  inherited linear slot (start-of-session, mid-content, multi-ad break)
  it is the base specification's own maximum, which the base
  specification makes optional (R4.8). The ADS may return one or more ad
  candidates to fill that slot, but the ADS is **not** responsible for
  respecting the cap. The Player enforces it, stopping at the bound
  even when the stop falls mid-ad (R4.2). R4 is a concrete instance of
  R2 — Publisher declares the constraint, Player enforces it, ADS does
  not.

  Overflow policies other than stopping at the bound — skip the break
  entirely, trim clean at the previous ad boundary, fail closed — are
  out of scope for the default semantics and would have to be
  expressible by the Publisher as an opt-in on the slot. One such
  policy already exists and is not ours to invent: `@clip` decides
  what a late start does to a replacement slot, and it is described
  below with the rest of the family behaviour.

  **What the cap bounds is not the same in every family, because the
  base specification makes it so.** On an inherited linear slot the cap
  is `AlternativeMPDEventType@maxDuration`, *"expressed in units of
  `EventStream@timescale`"* (§5.16.5), and what it bounds differs
  between the two linear operations:

  - **Replacement** (`ReplacePresentation`) — the cap bounds **until
    when**. `@clip`, whose default is `"true"`, makes the alternative
    presentation *"terminate at the latest at time PRT + APDmax"*,
    the end the Publisher scheduled, whatever time the event actually
    fired. Starting late therefore shortens the ad instead of moving
    the end. With `@clip="false"` it terminates at `PRTA + APDmax` and
    the slot ends later than scheduled.
  - **Insertion** (`InsertPresentation`) — the cap bounds **how
    long**. `@clip` does not exist on the insertion event, and could
    not: insertion stops the primary timeline and resumes it at
    `RT = PRTA` (§5.16.2.2, Table 57), so there is no scheduled end to
    preserve and starting late displaces nothing.

  The asymmetry is not an exception granted to one construct. It
  follows from the two operations being different: replacement runs
  against a timeline that keeps moving underneath it, and insertion
  stops that timeline. A cap that meant the same thing in both would
  be wrong in one of them.

  On the non-linear families this specification defines there is no
  `PRT` / `PRTA` model to preserve an end against, and the cap bounds
  the cumulative duration of what the slot presents (R4.2) —
  with one exception. A **pause** slot has no declared duration for a
  cap to bound: the viewer decides how long it lasts, and R31 states
  what follows from that.

  So "the cap" names one Publisher declaration and two things it can
  bound. The criteria below are written against that: R4.4 and R4.5
  hold in every family, R4.1 in the families this specification
  defines, R4.2 is the cumulative-duration rule, and
  R4.6 is what replaces it where the base specification bounds an end
  instead.

  **Conformance criteria** (runtime):
  - **R4.1** (Publisher): The Publisher MUST declare a maximum
    duration on every overlay and pause slot defined in the `MPD`. On
    an inherited linear event the maximum is the base specification's
    `@maxDuration`, which the Publisher MAY omit (R4.8). The maximum is
    the bound the slot's presentation does not pass: a slot MUST NOT
    extend beyond what its cap bounds for its family, regardless of ADS
    metadata or candidate count — a cumulative duration (R4.2), the
    scheduled end of a replacement (R4.6), and nothing on a pause slot
    (R31.2).
  - **R4.4** (ADS): The ADS is NOT required to respect the cap when
    selecting candidates; a conformance check on the ADS MUST NOT
    fail solely because the cumulative duration of its returned
    candidates exceeds the cap.
  - **R4.6** (spec document): On an inherited linear replacement slot
    the cap bounds the scheduled end, under the base specification's
    clip semantics (`@clip`, default `"true"`): the presentation MUST
    end no later than the scheduled end of the slot, and a late start
    shortens it rather than moving that end. An event declaring
    `@clip="false"` ends at `PRTA + APDmax`, later than the scheduled
    end — the base specification moving the bound, not the Player
    exceeding it. Insertion has no `@clip` and falls under R4.2.
  - **R4.7** (Publisher + Player): A declared cap of zero means the
    opportunity does not fire. The base specification states it
    directly — *"If the value of `@maxDuration` is zero, the event is
    not executed"* (§5.16.5) — and this specification adds nothing to
    it: a zero cap is not a very short slot.
  - **R4.8** (spec document): R4.1 requires a cap on the slots this
    specification defines and on no inherited linear event. For those
    the base answer stands (R1.5): an absent `@maxDuration` *"is
    assumed to be infinity, in which case the current presentation
    resumes only when the alternative presentation terminates"*
    (§5.16.5). An alternative presentation need not be an ad — the
    base specification names blackouts beside advertising (§5.16.1)
    and a Player cannot tell the two apart (R40) — and a blackout with
    no known end is written exactly that way. Requiring a cap there
    would make a Player of this specification refuse the blackout and
    show the programme the Publisher had blacked out. On an overlay or
    pause slot every declaration is an advertising opportunity, and a
    missing cap costs a slot that sells nothing, which the Publisher
    sees and fixes with one attribute.
  - **R4.11** (spec document): The cap MUST be computed on the
    presentation timeline, the timeline every form's declared duration
    is on (R19.3). An interval during which the presentation timeline
    does not advance MUST NOT accrue against the cap, and the interval
    during which a form is suspended — during a viewer pause (R17.1), or
    while an inherited linear event is executed (R40.4) — MUST NOT accrue
    against it either, so a suspended form resumes with the remaining
    cap it had when it was suspended.
  - **R4.12** (Player): In normal playback an event counts as executed
    at its scheduled time (PRTA = PRT, MPEG-DASH 6th edition
    §5.16.2.2.1 step 4). The delay that @clip subtracts is only the one
    the base names: a join, a seek, or a previous alternative still
    playing.

    Implementation note: a real Player always executes an event slightly
    after its scheduled time, by the latency of the loop that detects it
    (a few to a few hundred milliseconds). That latency is an
    implementation tolerance, not a late start: it MUST NOT shorten the
    ad. Otherwise an 8 s ad started 1 ms late is cut at 7.999 s and its
    complete beacon never fires.
  - **R4.2** (Player): Where the cap bounds cumulative duration — an
    overlay slot, a sequence of non-linear candidates (R7.1), and linear
    insertion — the Player MUST stop rendering once the cumulative
    duration of the accepted candidates would exceed it, even if the
    stop falls mid-ad. A candidate whose declared duration would push
    the cumulative duration past the cap is played and stopped at the
    cap, as the base specification does for an insertion (Table 57): a
    declared duration is not a reason to drop a candidate.
  - **R4.5** (Player): When the media of an accepted candidate runs
    longer than its declared duration (R19.3) — a third-party encode
    whose segments are longer than its MPD states — the Player MUST end
    the candidate at its declared duration and MUST NOT present the
    media past it, as the base specification ends a Representation at
    the end of its Period (§5.3.5.1). The next candidate, or the primary
    content, starts at that point; the cap (R4.2, R4.6) and the beacon
    schedule (R13.1) are computed on declared durations and are not
    moved by the excess. A form with no media timeline (image, HTML)
    cannot run longer and is outside this criterion.
  - **R4.9** (Player): The cap and a candidate's declared duration are
    stated in different timebases — the cap in the units of the parent
    `<EventStream>@timescale`, a candidate's duration as an ISO 8601
    `xs:duration`. The Player MUST convert the candidate's duration
    into the cap's timescale before comparing the two, and MUST round
    the converted value **up** to the next whole unit of that
    timescale. A candidate whose converted duration equals the cap
    exactly is admitted.
  - **R4.10** (Player): An overlay or pause slot declaration carrying
    no maximum duration is not a slot this specification defines
    (R4.1). The Player MUST NOT present ads from such a slot and MUST
    continue with the primary content. Reading the absence as an
    unbounded default is not admissible: it would make R4's
    Player-side enforcement inert for exactly the slots whose
    declaration is defective. An inherited linear event with no maximum
    is outside this criterion: the Player executes it with its base
    semantics (R4.8).

    A Publisher who wants non-linear advertising with no fixed end
    writes it as a chain of bounded slots — N slots of X seconds along
    the primary content — which this specification already allows and
    which needs no new construct. Keeping an unbounded slot would buy no capability
    the chain does not already give, and would cost every
    cap-dependent requirement a second reading for a shape almost
    nobody authors. ADR 0015 records the decision and what it
    deliberately does not change about the pause family (R31); ADR
    0020 records why inherited linear events are outside it.

- **R31. A pause opportunity window bounds where, not how long.**
  *Gist: The window marks the region of the primary timeline in which a viewer pause triggers a resolution request; the duration of the resulting slot is set by the viewer and is unknown in advance.*

  A pause opportunity window declares a region of the primary
  timeline. A viewer pause that begins inside that region triggers the
  resolution request; the window does not schedule a presentation and
  does not predict one. How long the resulting slot lasts is
  determined entirely by the viewer and is unbounded and unknowable
  when the document is authored.

  Every other slot family this specification defines has a duration
  the Publisher can declare. A pause slot does not. Requirements
  written on the assumption of a declared duration — the slot cap (R4)
  among them — do not bound a pause slot: the viewer bounds it.

  **Conformance criteria** (runtime):
  - **R31.1** (spec document): A viewer pause that begins inside a
    pause opportunity window MUST trigger a resolution request for that
    window, and a pause that begins outside every such window MUST NOT
    trigger one.
  - **R31.2** (Publisher + Player): The Publisher-declared slot cap
    (R4) MUST NOT be interpreted as bounding the duration of a pause
    slot. R4's cap bounds an end on a replacement slot and a
    cumulative duration elsewhere; on a pause slot it bounds neither,
    because there is no authored duration for it to bound.

- **R12. Ad types and formats supported by this edition.**
  *Gist: This edition supports a fixed, closed set of IAB ad types (linear, overlay, squeezeback, pause-ad); anything not listed, or rendered off the video surface, is out of scope.*

  Ad types and
  their visual templates are defined and maintained by the IAB. This
  specification references those definitions normatively; it does not
  introduce new ad-type categories or new visual templates. On top of
  that principle, this edition supports an explicit, closed subset of
  the IAB catalogue. The ad types and visual placements enumerated below
  are the complete set that a conformant Publisher, APS, and Player
  handle under this edition. Each entry names the IAB ad type it maps to
  (identifier in `code`) and, where the IAB type has named visual
  placements, the placement.

  The enumeration is edition-scoped by design. An IAB ad type or visual
  placement that is not listed below is out of scope for this edition,
  and an ad type or placement that the IAB publishes later does NOT
  enter scope automatically; widening the set requires a new edition of
  this specification. This is a deliberate per-edition snapshot, not a
  runtime limitation to work around.

  **Supported ad types and placements** (all rendered on or within the
  video surface):

  - **Linear** (IAB *Linear Ad*, `linear`): a full-viewport ad that
    takes over the primary content surface for the slot. Supported
    timing positions are pre-roll, mid-roll, and multi-ad breaks (two
    or more linear ads presented back-to-back within one slot).
    A full-screen takeover is the `linear` full-viewport
    rendering offered as a fallback presentation option for a candidate
    whose richer non-linear options are not renderable on the device
    (see UC-09 in [`04-use-cases.md`](04-use-cases.md)); it is a
    placement of the `linear` type, not a separate ad type.
  - **Overlay** (IAB *Overlay*, `overlay`): a non-linear surface
    composited on top of the primary content, which keeps playing. Its
    named visual placements are corner / bug (`overlay-corner`, IAB
    *Corner Overlay*) and lower-third (`overlay-lower-third`, IAB
    *Lower Third Overlay*); a plain image or HTML overlay with no named
    placement is the base `overlay` type. Which corner an
    `overlay-corner` occupies is not a token and not this
    specification's business: the Player composites the creative over
    primary content it does not transform, so the corner follows from
    the creative and is rendered with HTML5 / CSS (R10.1, R10.3).
  - **Squeezeback** (IAB *Squeezeback*, `squeezeback`): a non-linear
    layout in which the primary content is shrunk to share the frame
    with the ad. Supported placements: two L-shapes
    (`squeezeback-l-shape-upper-left`, `squeezeback-l-shape-upper-right`,
    IAB *L-Shape*), two double-boxes (`squeezeback-double-box`, IAB
    *Double Box Video*; `squeezeback-double-box-background`, IAB *Double
    Box Video + Background*) and a frame (`squeezeback-frame`, IAB
    *Frame*). The region each one leaves for the primary content is
    given by R12.5.

    **The token carries the geometry because nothing else does.** The
    Player shrinks and repositions the primary content here, which it
    does for no other ad form, so it needs the region before it
    composes. The creative arrives as an underlay whose cutout shows
    the region to a viewer, but a hole in an image is not a rectangle a
    Player can compute with, and the IAB guidelines define no field
    that carries one. Two orientations of an L-shape are therefore two
    tokens and not one token plus an orientation: they are two
    compositions. ADR 0014 records this, including why it does not
    reopen R10.2 — what is enumerated is which composition is in play,
    not where something sits inside it.
  - **Pause-ad** (IAB *Pause Ad*, `pause`): a non-linear surface shown
    over the paused primary frame. Its two visual placements are
    **fullscreen** (`pause-fullscreen`), occupying the entire screen
    surface, and **partial overlay** (`pause-partial`), composited over
    the paused primary frame which remains visible underneath (see
    R21). Unlike `overlay`, the bare `pause` type is **not** an
    admissible layout value: every pause ad is one surface or the
    other, so a declaration naming neither would leave R21's choice
    undetermined. The two placements are separate for the reason
    Overlay's and Squeezeback's are — R21 makes the surface a property
    of the layout the Player selects, and a Publisher can only admit
    one and exclude the other if the two are distinguishable in
    `@allowedLayouts`.

  **Out of scope: ads outside the video surface.** The supported set
  above is closed. Ads the application renders outside the video
  surface are excluded by OOS-9.

  Reference: IAB Tech Lab, "Ad Format Guidelines for Digital Video
  and CTV" v2.0 (final, 2026-07-22), `v2.0.md` at commit `1c3cfa68c11d`
  (2026-06-22): "CTV Ad Portfolio", lines 58-70.
  https://github.com/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/blob/1c3cfa68c11db238de1ca91691a6d713c8b54a93/v2.0.md

  **Conformance criteria**:
  - **R12.1** (spec document): The accepted ad-type and visual-placement
    values are exactly those enumerated in this requirement, each mapped
    to its IAB definition, plus the optional `custom` overlay layout of
    R39, which is the one value with no IAB counterpart. The spec MUST
    NOT accept a value outside the enumeration, and MUST cite the IAB
    source for the values it accepts.
  - **R12.2** (Publisher): Publishers declaring allowed layouts MUST use
    only these tokens, which are the complete list: `linear`, `overlay`,
    `overlay-corner`, `overlay-lower-third`,
    `squeezeback-l-shape-upper-left`, `squeezeback-l-shape-upper-right`,
    `squeezeback-double-box`, `squeezeback-double-box-background`,
    `squeezeback-frame`, `pause-fullscreen`, `pause-partial`, and the
    optional `custom` (R39).
    Every token except `custom` names one IAB ad type or visual
    placement; the IAB catalogue holds many more, and none of them is
    admissible. The bare `squeezeback` and `pause` are not tokens,
    because neither says which composition the Player builds.
    Publisher-private layout names MUST NOT appear in the
    allowed-layouts declaration on the slot either.
  - **R12.3** (APS): The ad-type set originates in the ADS's decision.
    The APS MUST NOT emit, in the resolution document, form metadata
    for an ad type or visual placement outside the enumerated set.
    Conformance is checked against the APS's resolution document, not
    against the ADS's internal decision document.
  - **R12.4** (spec document): Each enumerated layout implies the
    spatial bound declared by the IAB CTV Ad Format Guidelines for that
    layout (e.g. Corner Overlay no more than 25% of the frame, v2.0
    line 136; Squeezeback L-Shape primary content 60% of the frame, v2.0
    line 121). The spec
    inherits these bounds by normative reference rather than
    re-declaring them MPD-side; no dimensional attribute is introduced
    on the slot declaration. See
    `../.project/decisions/0001-defer-to-iab-ctv-for-spatial-caps.md`.
  - **R12.5** (spec document): Each layout token denotes a composition,
    and an option rendered with a token MUST be composed as the token
    denotes:

    - `overlay`, `overlay-corner`, `overlay-lower-third` and `custom`
      (R39): the creative is composited over primary content that is not
      transformed;
    - the squeezeback tokens: the primary content is shrunk into the
      region the table below gives, and the ad occupies the rest of the
      frame as R26 and R27 state;
    - `pause-fullscreen`: the pause-ad occupies the entire screen
      surface; `pause-partial`: it is composited over the paused primary
      frame, which remains visible underneath (R21);
    - `linear`: the ad takes over the primary content surface for the
      slot.

    Each rectangle is x, y, width, height in percent of the video
    viewport, origin top-left, as R39.2's region.

    | Token | Primary content | Ad | IAB type |
    |---|---|---|---|
    | `squeezeback-l-shape-upper-left` | 0, 0, 77.46, 77.46 | the rest of the frame: across the bottom and up the right edge | *L-Shape* (see R27) |
    | `squeezeback-l-shape-upper-right` | 22.54, 0, 77.46, 77.46 | the rest of the frame: across the bottom and up the left edge | *L-Shape* (see R27) |
    | `squeezeback-double-box` | 0, 25, 50, 50 | 50, 25, 50, 50; no background | *Double Box Video* (see R26) |
    | `squeezeback-double-box-background` | 0, 25, 50, 50 | 50, 25, 50, 50, over an advertiser-branded background | *Double Box Video + Background* (see R26) |
    | `squeezeback-frame` | 11.27, 11.27, 77.46, 77.46 | the rest of the frame, on every side | *Frame* (see R27) |

    Where each value comes from: the IAB guidelines give the L-Shape and
    the Frame as content taking 60% of the 1920 × 1080 screen, and each
    box of the Double Box Video as 25% (v2.0, line 121); they say
    neither area nor side, and give no coordinates. The share is read as
    area with the frame's aspect ratio kept: a side of √0.60 = 77.46% for
    the L-shape and the frame, and √0.25 = 50% for each box. The position
    is the one the token names and the placement the guidelines describe
    (line 125): the L-shape at its named corner (100 − 77.46 = 22.54 for
    the right one), the frame centred ((100 − 77.46) / 2 = 11.27), the
    two boxes side by side, one in each half, centred vertically
    ((100 − 50) / 2 = 25).

    Reference: IAB Tech Lab, "Ad Format Guidelines for Digital Video
    and CTV" v2.0 (final, 2026-07-22), `v2.0.md` at commit `1c3cfa68c11d`
    (2026-06-22): "Squeezeback", lines 120, 121 and 125.
    https://github.com/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/blob/1c3cfa68c11db238de1ca91691a6d713c8b54a93/v2.0.md

    Note: the example videos of the IAB's CTV Ad Portfolio page
    (https://iabtechlab.com/standards/ctv-ad-portfolio/, 1920 × 1080) are
    illustrative, not normative. Measured, they give the area reading:
    the L-Shape's content is about 1473 × 828 at (0, 0), about 59% of
    the area; the Double Box's boxes are about 960 × 535, centred
    vertically, one in each half, about 24.8% each.

    Note: the Frame example measures about 1390 × 781, centred, about 52%
    of the area, against the 60% of the guidelines' text. This
    specification follows the text.

- **R15. Admissible creative carrier formats.**
  *Gist: Ad creatives come in exactly three carrier formats: video, image, and HTML.*

  The admissible ad-creative carrier formats for this edition are
  exactly three: **video** (carried per the MPEG-DASH 6th edition
  baseline mp4 constraints — see DR-1 in
  [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)),
  **image** (concrete formats defined by IAB ad templates), and
  **HTML** (`text/html`, which MAY contain inline `<script>` per
  HTML5 semantics; the script runs under the device's HTML
  capability contract, not as a separate carrier).

  **Conformance criteria**:
  - **R15.1** (spec document): The specification MUST enumerate
    this exact admissible set wherever creative carrier types are
    discussed; new carrier types MUST NOT be added in annexes,
    examples, or implementation notes.
  - **R15.2** (APS + Publisher): Ad candidates in the resolution
    document the APS produces (carrying the creatives the ADS
    selected) and forms declared by the Publisher MUST carry a
    creative whose mimeType falls under one of the three admissible
    categories defined above. The admissible set originates in the
    ADS's decision; conformance is checked against the APS's
    resolution document and the Publisher's declaration, not against
    the ADS's internal decision document.
  - **R15.3** (Player): The Player MAY skip a candidate whose
    creative carrier mimeType is not in the admissible set; such
    a candidate signals a non-conformant ADS, APS, or Publisher.

### Selection and ordering

Requirements that govern how the Player chooses among candidates and
in what order it presents them: device-aware selection and honouring
the order the resolution document declares.

- **R5. Device-aware ad selection.**
  *Gist: Each candidate carries one or more renderable presentation options in preference order and the Player renders the first one its device can satisfy, skipping candidates with none; an APS that wants the choice to sit with it sends exactly one.*

  The Player is the authority on what its own device can render: no
  presentation option reaches the screen without passing the Player's
  capability check. This specification therefore requires no
  device-class matrix and no per-Player capability view at the ADS or
  the APS, and an implementation whose APS does hold one is equally
  conformant; the Player's check is unchanged. Ad candidates in the
  resolution document the Player reads carry one or more
  **renderable presentation options**, each a **form (video, image,
  HTML) together with its layout**. The options appear as an
  **ordered list — document order IS the preference order; there is
  no separate priority or ranking attribute** (R5.1). The Player renders
  the **first presentation option whose form and layout its device
  can satisfy**, and skips a candidate with no satisfiable option,
  falling through to the next candidate and continuing with the primary
  content only once every candidate is exhausted (R5.3). R5 is a concrete
  instance of R2 — Player owns
  the responsibility the ADS and APS do not have — and a direct
  contributor to R3.

  **Several options and a single option are equally admissible; which
  one fits depends on what the advertiser allows (R5.8).** A candidate
  that carries more than one resolves on devices the ADS and the APS know
  nothing about, which is what makes a single decision serve a
  heterogeneous population. An implementation that does not want the Player choosing
  among options sends a single option, and the Player then renders that
  one or skips the candidate — that is the path to take when the decision
  is meant to sit upstream. When a candidate carries one option, that
  choice was made by the APS, or by the ADS that returned a single option
  to the APS, and the responsibility for its suitability sits there.

  The resolution document MAY carry candidates with multiple
  presentation options (R5.1). The Player checks them against device
  capabilities and the layouts the slot admits (R5.6), **in document
  order, rendering the first that passes**; a candidate with none
  satisfiable is skipped (R5.3).

  **Conformance criteria** (runtime):
  - **R5.1** (APS): Each ad candidate in the resolution document the
    Player reads MUST carry one or more **renderable presentation
    options (each a form plus its layout) as an ordered list, where
    document order is the preference order**. How many options a
    candidate carries is the APS's decision: this specification sets
    no maximum, and no minimum beyond one. Conformance is checked
    against the APS's resolution document, which is the only artefact
    on the path to the Player that this specification defines. A
    candidate MAY carry several options, each pairing a form with an
    admissible layout, and they form a single list. The order is the
    preference: the option presented MUST be the **first one, in
    document order,** that satisfies R5.6 and R5.9.
  - **R5.4** (ADS + APS): This specification MUST NOT be read as
    obliging the ADS or the APS to maintain a device-class matrix or
    a per-Player capability view in order to produce candidates. An
    implementation that keeps one is conformant; one that does not is
    equally conformant.
  - **R5.8** (spec document): The advertiser is expected to allow only
    the formats it wants for its ad, and the ADS that serves the ad
    returns only those (R2). The presentation options of a
    candidate are therefore the formats the advertiser allowed, and
    that alone restricts what the Player can choose from: the Player
    never renders a format that is not among the candidate's options.
    The options are ordered by the advertiser's preference, and the
    Player takes the first one its device can render (R5.6). An
    advertiser that wants one specific format allows only that one,
    and the candidate carries a single option.
  - **R5.3** (Player): A candidate none of whose options satisfies R5.6
    and R5.9 MUST be skipped, and the Player falls through to the next
    candidate in document order (R7.1). When the candidates are
    exhausted and none was rendered, the attempt produced no ad and
    R20.1 governs what follows; when at least one was rendered, the
    Player MUST continue with the primary content.
  - **R5.6** (Player): The Player MUST check each option against (a)
    device capabilities — it MUST NOT attempt to render an ad form
    (video, image, HTML) its device cannot render — and (b) the layouts
    the slot admits: the declared allowed layouts, or those R38.1 admits
    when none is declared. An option that fails either MUST NOT be
    rendered, and the Player moves to the next option in document order
    (R5.1). Forwarding the allowed layouts to the APS (R38.2) does not
    remove check (b).
  - **R5.9** (Player): The first request the Player makes for each
    resource an option references decides whether that option is
    satisfiable. When that request fails — a final HTTP status outside
    the 2xx range, a network error, or no response within a time the
    Player chooses — the option is not satisfiable, and the Player MUST
    move to the next option in document order, as R5.6 requires for an
    option that fails a check. Only the first request for each resource
    governs this; a failure after the option has begun rendering is a
    runtime failure under R1.4. This specification fixes no timeout
    value. When no option of the candidate renders and at least one
    failed under this criterion, R42 governs the failure beacon.

- **R7. Respect the order of the resolution document.**
  *Gist: The Player plays candidates in the order the resolution document declares, only dropping (never reordering) ones it cannot render; one that would exceed the slot cap is played and cut at the cap, as the base specification does.*

  When the resolution document
  the APS returns contains more than one ad (e.g. a `ListMPD`
  with multiple `<Period>` entries), the order it declares is the order
  of presentation (R7.1). A candidate with no renderable form for the
  device is skipped (R5.3), which is not a rearrangement. Ad
  selection and ordering happen upstream of the Player (R2); the
  order the resolution document carries is the one the Player honours.

  A candidate whose declared duration would push the cumulative slot
  duration past the cap is not dropped: the Player plays it and stops
  at the cap. The base specification does the same for an insertion —
  *"For insertion events, APDA = min(APD, APDmax)."* (Table 57) — and
  R1.5 makes its answer ours. It is also the answer DP-3 asks for: part
  of an ad shown is part of the opportunity used, and a dropped ad
  leaves the rest of the slot empty.

  **Conformance criteria** (runtime):
  - **R7.1** (spec document): The order of the candidates in a
    resolution document, linear and non-linear alike, is their order of
    presentation: they MUST be presented in that order, each starting
    when the previous one ends, and MUST NOT be re-ordered,
    deduplicated or otherwise rearranged. A candidate skipped under
    R5.3 is not a rearrangement and occupies no time: the next one
    starts where the skipped one would have started.

- **R30. An unsold opportunity is expressed as a document, not as an error.**
  *Gist: A resolution that returned no ads is a well-formed resolution document carrying no candidates; an error response or an absent one means something else and is non-conforming.*

  When the APS resolves an opportunity and the ad decision carries no
  ads, it returns a resolution document that carries no candidates —
  not an error response and not an absent one. What the Player then
  does with that document is R20.1's: the attempt produced no ad, so it
  is a failed execution and the next overlapping window of the family
  is attempted. Where there is no further window, the primary content
  continues uninterrupted.

  This requirement is about **how the unsold opportunity is expressed**,
  not about what follows from it. Expressing it as a document rather
  than as an error is what lets an unfilled opportunity be reported as
  an unfilled opportunity, keeps the APS-to-Player contract free of
  error codes that mean two different things, and leaves the
  distinction visible to anyone auditing the exchange.

  **What "carrying no candidates" means.** The resolution document is
  **well-formed and complete**: it declares itself a resolution
  document and carries every element the syntax requires. What it does
  not carry is a single ad candidate. It is **not** an empty HTTP
  body, **not** a `204`, **not** a `404`, and **not** a document that
  fails to parse. The distinction is between *a document that says
  "nothing was sold"* and *no document at all*.

  **This case is already covered by MPEG-DASH, and the Player's
  behaviour here is DASH's own.** For a linear slot the resolution
  document is a `ListMPD`, and ISO/IEC 23009-1:2026 §5.16.2.2.6 lists
  *"Alternative MPD is a List MPD, and merge process resulted in no
  available media"* among the conditions under which the event's
  execution does not produce an alternative presentation, with the
  prescribed outcome: *"A failed execution results in smooth continued
  playback of the main media presentation."*

  The same clause places an event whose `@executeOnce` has already
  fired under the same heading — a case that is correct by design. In
  DASH that heading therefore means *"this event produced no
  alternative presentation this time"*, **not** *"something went
  wrong"*. Reading it as an error would be the mistake; reading it as a
  failed execution, which is what the base specification calls it, is
  what makes R20.1's fall-through follow.

  **The opportunity is not consumed.** The base specification counts
  executions, not attempts: `E.c` is *"Execution counter (number of
  times alternative MPD playback successfully started)"* (§5.16.2.2.2),
  and §5.16.2.2.6 NOTE 3 states that *"The counter E.c has not been
  incremented due to the failure, consequently if E.c = 0 the event can
  still be executed in the future even if the value of `@executeOnce`
  is `"true"`."* A slot that resolved to no ads therefore leaves the
  opportunity executable. This specification inherits that rule rather
  than restating it.

  **Conformance criteria** (runtime):
  - **R30.1** (APS): An opportunity that resolved with no ads MUST be
    expressed as a resolution document carrying no candidates, and MUST
    NOT be expressed as an error response or as a response without a
    body.
  - **R30.2** (Player): A resolution carrying no candidates MUST NOT
    count as an execution of the opportunity. Where the opportunity's
    event carries `@executeOnce="true"`, the event remains executable
    afterwards, per §5.16.2.2.2 and §5.16.2.2.6 NOTE 3.

### Presentation

Requirements that govern how ad forms appear on screen: device-class
support, the pause-ad lifecycle, pause-ad presentation surfaces,
playback speed, the live-content presentation-time freeze, and the
squeezeback layouts (side-by-side and L-shape).

- **R3. Support a diverse range of device capabilities.**
  *Gist: The design works across the full spread of target devices, from multi-decoder boxes with image and HTML overlays down to a single decoder with no overlay capability at all.*

  The
  solution must work across the heterogeneity of target devices in
  real CTV / streaming deployments — from devices that can render
  multiple concurrent video decoders plus image and HTML overlays on
  top of video, down to devices with a single video decoder and no
  overlay capability at all.

  The device classes are defined once, in R3.1; the use cases and every
  other document refer to them. The expected behaviour for each class
  and each ad opportunity is enumerated in the **Use Cases** section.

  **Conformance criteria** (runtime + document-level):
  - **R3.1** (spec document): A device class is a named combination of
    the first three capability parameters of R29.1, so the parameters
    tell every class apart by construction. The classes are the rows of
    this table, and this table is their only definition:

    | Class | `sgai-video-decoders` | `sgai-image-over-video` | `sgai-html-over-video` |
    |---|---|---|---|
    | D1 — top tier | `2` or `3` | `1` | `1` |
    | D2 | `2` | `0` | `0` |
    | D3 | `1` | `1` | `1` |
    | D4 | `1` | `1` | `0` |
    | D5 — worst case | `1` | `0` | `0` |

    No two rows overlap. A device whose combination is not in the table
    (two decoders with image and without HTML, for example) belongs to
    no named class; it declares its parameters the same way, and its
    behaviour follows from them as for any other. The specification
    MUST give, for each class, the expected behaviour for each ad
    opportunity type covered by the use cases.
  - **R3.2** (Player): A Player on any supported device class MUST
    produce a defined behaviour (render, fall back, or skip) for
    every ad opportunity type defined in the spec; undefined
    behaviour is non-conforming.

- **R16. Pause-ad lifecycle bound to pause state.**
  *Gist: A pause-ad exists only while playback is paused, and the Player dismisses it the instant the viewer resumes.*

  A pause-ad form, by definition, is admissible only while the
  primary content is paused. When the viewer resumes primary
  playback, the Player dismisses any active pause-ad form
  immediately; its beacons are R13.3's. The pause-ad's lifecycle is
  bounded by the pause-state interval. A pause ad with no media timeline
  of its own is timed on one the Player gives it, which advances while
  the ad is on screen even though the primary content is paused (R16.3).

  The presentation surface of a pause-ad form — fullscreen or partial
  overlay — is governed separately by R21. The presentation-time freeze
  that keeps a pause-ad admissible in live content is governed
  separately by R25; R16 governs the generic pause-ad lifecycle
  (admissible only in pause, dismissed on resume).

  **Conformance criteria** (runtime):
  - **R16.1** (Player): Upon a pause-to-play transition by the
    viewer, the Player MUST remove any rendered pause-ad form
    from the screen within one rendering frame and return to the
    primary content immediately, whether or not an ad is
    mid-presentation. The beacons of the dismissed pause-ad are R13.3's.
  - **R16.3** (Player): A pause ad with no media timeline of its own (an
    image, an HTML document) gets one from the Player: it starts at zero
    when the ad is first rendered and advances at the rate of the wall
    clock while the ad stays on screen, whatever the playback speed of
    the primary content. Its beacons (R13.1) and the dismissal delay
    (R35.2) are measured on the pause slot's timeline, which is one and
    continuous: it starts at zero when the slot's first ad begins
    rendering and runs on through the sequence of candidates (R7.1) and
    every pass of `repeat` (R32.1), each ad occupying a stretch of it
    that advances with its media or, with none, with the wall clock. An
    ad's beacons are measured from the start of its stretch; the
    dismissal delay, from the start of the slot.

- **R32. Exhausted pause-ad candidates while the viewer is still paused.**
  *Gist: When the pause-ad candidates run out and the pause continues, the APS declares which of three behaviours applies: repeat, request again, or stop.*

  Because a pause slot has no declared duration (R31), the candidates
  a resolution document carries may be exhausted while the viewer is
  still paused. This specification does not leave that state
  undefined, and R5.3's fall-through to primary content does not
  apply: the primary content is paused.

  The resolution document declares which of three behaviours applies
  (R32.1). The declaration belongs to the APS and not to the Publisher. A
  Publisher-declared limit on how many documents may be served would
  be answered by APS implementations returning defensively long
  candidate lists, since a single response would be their only
  opportunity — the constraint would produce the outcome it exists to
  prevent.

  `stop` is the default: it is what the viewer would see if this
  mechanism did not exist, and it is the behaviour every Player can
  perform.

  **Conformance criteria** (runtime):
  - **R32.1** (APS): A resolution document for a pause slot MUST
    declare which of three behaviours applies once its candidates are
    exhausted while the viewer is still paused:

    - **`repeat`** — the sequence is presented again from the start,
      for as long as the pause lasts; each pass is a new presentation of
      each candidate, and its beacons fire again;
    - **`request-again`** — a new resolution document is requested for
      the same pause;
    - **`stop`** — no further ad is presented; the paused primary frame
      is shown.

    A document that declares none means `stop`, and `stop` MUST then
    apply.
  - **R32.4** (spec document): Whether a second resolution request
    within one pause is the same opportunity or a new one is **out of
    scope**. The two readings are identical at the Player: it requests,
    it renders what arrives, and it stops on resume, in both. What
    differs is accounting between the APS and the ADS, which this
    specification does not observe (R18), so it is in no position to
    fix which reading is correct. What the specification does measure
    is **how much of the paused interval carried an ad** (R33), and
    that figure is the same however the requests are counted.
  - **R32.2** (Player): Under `request-again`, a resolution document
    carrying no candidates (R30) MUST be treated as `stop` for the
    remainder of that pause.

- **R34. A non-linear opportunity window is executed each time it is entered, and may be declared once-per-session.**
  *Gist: Every entry of the playhead into an overlay or squeezeback window is a new execution, resolved anew, and a late one starts from the first candidate unless the window declares the base specification's offset; the Publisher may declare that an overlay, squeezeback or pause window yields ads at most once in the session.*

  **A window is executed each time the playhead enters it.** The base
  specification answers this for its own events: *"An event is executed
  every time the playhead enters the active interval, including the case
  of join (tune-in) during the active interval or time-shifted operation
  moving the playhead to a position prior to EAP"* (§5.16.2.2.1), and
  *"The alternative MPD is resolved at each execution of the Event"*
  (§5.16.2.2.6). An overlay or squeezeback window occupies a range of the
  primary timeline as an event does, so its executions follow the same
  rule (R1.5): a viewer who rewinds over a window sees it presented again,
  possibly with other ads, and its beacons fire again. ADR 0023 records
  the decision.

  **An execution can begin late** — a join or a seek landing inside the
  window. The base specification calls this delayed execution (*"join and
  seek operation, as well as playback of a previous alternative
  presentation may have caused it to start at a delay"*, §5.16.2.2.6)
  and lets the event declare where its alternative presentation starts:
  *"By default, a static alternative Media Presentation starts from the
  beginning"*, and `@startWithOffset` makes it start at *"an offset …
  corresponding to the difference Δ between the presentation time of the
  event and the current playhead position"* (§5.16.4, Table 62). A window
  takes the same default and the same declaration. The base attribute
  belongs to the replacement and not to the insertion, and a window runs,
  as a replacement does, with the primary timeline advancing underneath
  it. ADR 0028 records the decision.

  **The base specification also bounds an event to a single execution**:
  `@executeOnce`, *"If true, if some of the media during the active
  interval of this event is played more than once, the event is executed
  only the first time this media time is traversed"* (§5.16.5.2, Table
  63). A Publisher who can bound a timeline opportunity to one execution
  can bound a window the same way. On an overlay or squeezeback window the
  base semantics carry over unchanged. A pause window is not executed by
  the playhead — its trigger is the viewer's pause (R31) — so for it the
  capability is stated in the terms the trigger has. ADR 0024 records the
  decision.

  **What consumes the window** follows the base specification's own
  counter rather than a new one. The execution counter counts executions
  whose playback *"successfully started"* (§5.16.2.2.2, Table 58), and a
  failed execution leaves the event executable even when it is bounded to
  one (§5.16.2.2.6, NOTE 3). An execution, or a pause, that produces no ad
  — no candidate, or none the device can satisfy — therefore does not
  consume the window.

  This requirement declares capabilities, not attribute names. The
  constructs that carry them are named under the rules of
  [`06-naming-and-namespaces.md`](./06-naming-and-namespaces.md).

  **Conformance criteria** (runtime):
  - **R34.1** (Publisher): The Publisher MAY declare an overlay,
    squeezeback or pause opportunity window as once-per-session. The
    declaration is optional; a window that does not carry it is executed
    each time the playhead enters it (R34.6), and a pause window that
    does not carry it yields a pause ad on every qualifying pause. The
    declaration means:

    - on an overlay or squeezeback window, once the window is consumed
      (R34.3), every later entry of the playhead into the window's range
      MUST leave the primary content uninterrupted and MUST fire none of
      the window's beacons;
    - on a pause window, at most one pause ad MUST be presented for that
      window for the duration of the session, and a later qualifying
      pause inside the same window MUST leave the primary content
      uninterrupted.
  - **R34.4** (spec document): The capability is the base specification's
    single-execution bound (`@executeOnce`, §5.16.5.2) applied to the
    windows this specification defines, with the base's counter: a window
    is consumed when an ad begins rendering, as `E.c` counts executions
    whose playback *"successfully started"* (§5.16.2.2.2). On an overlay
    or squeezeback window, which occupies the timeline, the base semantics
    carry over unchanged; on a pause window, whose trigger is the viewer,
    R34.1 and R34.3 state them in the trigger's terms.
  - **R34.6** (spec document): On an overlay or squeezeback window not
    declared once-per-session, every entry of the playhead into the
    window's range — playback reaching it, a join or a seek landing
    inside it, a seek back from beyond its end — is a new
    **execution** of the window. A seek whose origin and destination
    both lie inside the window's range is not an entry: the execution
    continues with the ad being presented, and no new resolution is
    requested. Each execution resolves the opportunity
    anew, as R36 defines, so its candidates may differ from those of an
    earlier execution, and MUST be presented as the first, with its own
    cap (R4) and its own beacons (R13, R42). A resolution obtained
    for an earlier execution is presented again only if it is still
    usable (R36.4).
  - **R34.9** (Publisher): The Publisher MAY declare, on an overlay or
    squeezeback window, that a late execution starts with an offset. An
    execution that begins after the window's start MUST present the
    sequence of candidates (R7.1) from its first candidate when the
    window does not declare it; when it does, the execution MUST begin
    at the point of the sequence that lies as far from its start as the
    execution lies from the window's start, and the candidates that end
    before that point are not presented. In both cases the execution
    ends no later than the window does (R40).
  - **R34.3** (Player): The Player MUST treat a window declared
    once-per-session as consumed when an ad from it **begins rendering**.
    An execution or a pause that resolves to no renderable candidate MUST
    leave the window available, and so does a playhead that crosses the
    window without an ad beginning to render — a seek over it, an empty
    resolution (R30).
  - **R34.10** (Player): A resolution that arrives after the window it
    was requested for has ended MUST NOT be presented; the Player
    discards it.

- **R35. The viewer may dismiss an ad slot, and the APS says whether and from when.**
  *Gist: The APS declares per overlay or pause slot whether the viewer may dismiss it and how many seconds must pass first, a linear slot follows the base specification's own skip declaration and its default, and dismissing ends the whole slot, never one ad inside it.*

  A viewer who wants their screen back is not the same viewer as one
  escaping an advertisement, and for a non-linear form the second
  motivation is weak — the primary content never stopped. The working
  group agreed on 2026-08-19 that a Player must be able to support a
  viewer-initiated dismissal. Its granularity and its timing are
  settled below.

  **The unit of dismissal is the slot.** A viewer dismisses the whole ad
  slot and never an individual ad inside it. Per-ad dismissal would make
  a viewer who wants their screen back dismiss the same surface several
  times in a row, which is a worse experience than the one it is meant
  to relieve.

  **Whether a slot may be dismissed at all, and how soon, are the APS's
  to declare.** They are properties of the advertising that was sold —
  an advertiser who bought guaranteed exposure and one who did not are
  the same slot to the Publisher — so they travel in the resolution
  document with the candidates, and not in the `MPD`.

  The declarations of R35.1 and R35.2 apply to **the two families this
  specification defines, overlay and pause**. A pause ad is dismissible
  on the same terms as an overlay: the viewer is already in control of
  when it ends by resuming (R25), and dismissal gives them the surface
  back without resuming.

  **A linear slot is the base specification's question, and its answer
  stands.** The base specification already declares whether and from
  when the rest of an alternative presentation may be skipped, and gives
  that declaration a default. Under R1.5 its answer is adopted whole,
  default included, so a linear slot on which nothing is declared is
  skippable as the base specification makes it (R35.8).

  **On overlay and pause, dismissal is granted, never assumed.** A slot
  of those families that nobody declared dismissible cannot be
  dismissed (R35.1), so whatever carries the declaration has to leave
  an undeclared slot non-dismissible. The base specification has no
  declaration for these families, so this default is this
  specification's own. The carrier is named under the rules of
  [`06-naming-and-namespaces.md`](./06-naming-and-namespaces.md), and
  ADR 0017 records the decision.

  **Conformance criteria** (runtime):
  - **R35.1** (APS): The APS MUST declare, for each overlay or pause
    slot it resolves, whether the viewer may dismiss it. A resolution document that does
    not declare it leaves the slot non-dismissible: the capability is
    granted and never assumed.
  - **R35.2** (APS): Where dismissal is allowed, the APS MUST declare
    the number of seconds that MUST elapse, from the moment the slot
    begins rendering, before the viewer may dismiss it. Before that
    delay has elapsed the slot MUST NOT be dismissible; once it has, the
    slot MUST be dismissible for as long as it is on screen. A declared
    delay of zero means the slot is dismissible immediately.
  - **R35.7** (spec document): How the dismissal is offered — a
    control, a gesture, a remote button — is out of scope. This
    specification states when it must be available and what it ends,
    and the market decides how it is presented.
  - **R35.8** (spec document): On a linear slot, the base
    specification's own skip declaration and its default MUST govern the
    slot, as the base specification defines them: where nothing is
    declared, the base default applies and the slot is
    skippable as the base specification makes it. R35.1's default does
    not apply to a linear slot. This is R1.5 applied: a Player of this
    specification and a base Player treat the same linear event the same
    way. The base specification has two skip controls — `@skipAfter` on
    the alternative-presentation events and `@skipAfter` in the service
    description's playback restrictions — and states no precedence
    between them when both apply to one ad; this specification adds
    none.
  - **R35.4** (Player): A dismissal ends the **whole slot**. The Player
    MUST stop presenting every ad of that slot and MUST NOT advance to
    another ad or another form within it. A dismissal is an outcome of
    the presentation, not a failure of it.
  - **R35.5** (Player): A dismissed slot does not shorten the primary
    content. Where the slot bounded a region of the primary timeline,
    the Player MUST continue from where the primary content stands, and
    MUST NOT compress or skip any part of it.

- **R36. A non-linear opportunity may be resolved ahead of time, and the resolution declares how long it keeps.**
  *Gist: The Publisher may declare how early a Player may resolve an overlay or pause opportunity, 60 seconds when it declares nothing, and the APS declares how long that resolution stays good; a stale one is resolved again.*

  The base specification already lets a Player resolve early on the
  primary timeline: an alternative-MPD event carries an earliest
  resolution time, computed from the event's presentation time minus a
  declared offset (§5.16.5), and the Player may fetch from that instant
  onward. Without the same capability for the non-linear families, the
  Player can only resolve at the moment the opportunity fires, and the
  viewer waits for the APS with the ad surface already due — and a
  window that opens only once its resolution has arrived loses, to
  that delay, part of the time the Publisher gave it.

  **The offset behaves as the base specification's, default included.**
  A window that declares no offset may be resolved up to 60 seconds
  ahead, exactly as a base event that declares none. The reason is the
  one ADR 0011 applies: a Player implementing this specification and a
  Player implementing the base specification behave the same on the
  same manifest. ADR 0018 records the decision.

  **For an overlay the mechanism carries over unchanged**, because an
  overlay window occupies a region of the primary timeline: the
  earliest resolution time is computed against the start of the window,
  exactly as the base specification computes it against an event's
  presentation time.

  **For a pause it cannot**, and the reason is not an oversight of this
  specification. A pause opportunity window bounds where and not when
  (R31): the trigger is the viewer, so there is no presentation time to
  subtract an offset from. Here the offset is computed against **the
  start of the opportunity window** — the moment the playhead enters
  the region in which a pause would produce an ad — which is a point on
  the timeline the Publisher does author.

  **Resolving early buys latency and spends freshness**, and that trade
  is not the same for every deployment. A resolution obtained when the
  playhead entered a half-hour window is half an hour old if the viewer
  pauses at its end: the targeting is stale and the advertiser's budget
  may be spent. So the resolution says how long it keeps, and the APS
  declares it because the APS is the only actor that knows how long its
  own decision stays good.

  That single mechanism covers the whole range rather than picking a
  point in it: a resolution declared to keep indefinitely is resolved
  once per window, and one declared to keep for no time at all is
  resolved at the moment of the pause. Both are positions a deployment
  may hold, and neither has to reopen this requirement.

  The constructs that carry the offset and how long a resolution keeps
  are named under the rules of
  [`06-naming-and-namespaces.md`](./06-naming-and-namespaces.md).

  **Conformance criteria** (runtime):
  - **R36.1** (Publisher): The Publisher MAY declare, on an overlay or
    pause opportunity window, how far ahead of it a Player may resolve.
    The offset — declared, or the default — is the earliest a resolution
    may be requested, measured from the start of the window: a
    resolution MUST NOT be requested earlier than the offset before the
    start of the window. On a pause window too the offset is measured
    from the start of the window, and never from the pause, which has no
    authored time (R31). A window that declares nothing may be resolved
    up to 60 seconds ahead, the base specification's default for early
    resolution. An offset of zero means the window may be resolved from
    its start, never before it. The offset bounds only how early a
    resolution may be requested; how fresh it must be when the
    opportunity fires is declared by the APS (R36.4): a resolution whose
    usable lifetime is zero is usable only if it arrives when the
    opportunity fires.
  - **R36.4** (APS): Where a resolution may have been obtained ahead of
    the opportunity, the APS MUST declare how long that resolution
    remains usable. Its candidates may be presented until then, and MUST
    NOT be presented once it has expired. A resolution document that does
    not declare it remains usable for the execution it was obtained for
    (R34.6).
  - **R36.7** (spec document): Resolving early is a permission and
    never an obligation. A Player that resolves only when the
    opportunity fires is conformant, whatever offset the window
    carries.
  - **R36.5** (Player): When the opportunity fires, the Player MUST
    check whether the resolution it holds is still usable. If it is
    not, the Player MUST request a new one. A re-resolution that yields
    no usable candidate MUST be treated as an empty resolution (R30).
  - **R36.8** (Player): When a pause opportunity is resolved after the
    pause, the Player MUST keep the paused primary frame on screen until
    an ad begins rendering, and MUST NOT cover it with a blank or loading
    surface. If no usable resolution arrives within a time the Player
    chooses, the pause continues with no ad, as for an empty resolution
    (R30).

- **R37. A pause is what the viewer experiences, not how the Player achieves it.**
  *Gist: Any mechanism that leaves the primary content suspended and resumes it where it was suspended is a pause; the specification does not prescribe how a Player implements one.*

  A device with a single video decoder cannot hold the paused frame and
  play an ad video at the same time. A Player on such a device may
  therefore leave the primary content — releasing its decoder, or
  tearing down its pipeline — present the ad, and afterwards restore
  the primary content at the position it was suspended at. Whether that
  counts as a pause decides whether a whole class of devices can
  present a video pause ad at all.

  **It counts.** A pause is a property of what the viewer perceives: the
  content stopped where they stopped it and continued from there. A
  Player that leaves the content and reloads it at the same position
  has produced exactly that experience, and this specification
  recognises it as a conformant way to pause.

  The reason for saying so rather than leaving it to implementers is
  that the alternative reading is available and costly. Read as a
  statement about mechanism, "pause" would exclude the devices that
  need the mechanism most, and it would do so silently — a Player would
  simply decline the video form and nobody would know why.

  **Conformance criteria** (runtime):
  - **R37.3** (spec document): This specification states no requirement
    about how a Player implements a pause, and a criterion elsewhere
    that appears to assume one mechanism is to be read as this
    requirement defines it.
  - **R37.1** (Player): A Player MAY implement a pause by any mechanism
    that suspends the primary content and later resumes it from the
    position at which it was suspended, including one that releases the
    primary content's decoding resources for the duration of the pause.
  - **R37.2** (Player): On resume, the Player MUST continue the primary
    content from the position at which it was suspended. A mechanism
    that cannot restore that position is not a pause under this
    specification, whatever it is called. In live content, where the
    suspended position is no longer available on resume because it has
    left the time-shift buffer, resuming where the base specification
    resumes a replacement in that case — *"at the earliest available
    media segment if it is earlier than the timeshift buffer start"*
    (§5.16.2.2) — satisfies this criterion.

- **R38. The Player forwards the slot's allowed layouts to the APS.**
  *Gist: When a non-linear slot declares the layouts the Publisher allows, the Player sends that set to the APS on the resolution request, and checks the options it gets back against it before rendering; a slot that declares none admits only its own family's layouts.*

  A Publisher MAY declare, on a non-linear slot, the layouts it allows
  (`@allowedLayouts`, R12.2). When it does, the set travels to the APS,
  so the ads chosen upstream are already among those the Publisher
  allows. The case is **UC-15** in
  [`04-use-cases.md`](04-use-cases.md).

  **Conformance criteria** (runtime):
  - **R38.1** (Publisher): Declaring the allowed layouts on a non-linear
    slot is OPTIONAL. `@allowedLayouts`, when present, is the set of
    layouts the slot admits. A slot that declares none admits only the layout
    tokens R12 enumerates for its own family: on an overlay slot those
    of the Overlay and Squeezeback entries, on a pause slot those of the
    Pause-ad entry. It admits no token of another family — an overlay slot
    that declares nothing does not admit the `linear` full-screen
    takeover — and it does not admit `custom`, which a slot admits only
    by listing it (R39.2).
  - **R38.4** (APS): The APS MUST NOT return an option whose layout is
    outside the set it received or, when it received none, outside the
    set R38.1 admits for the slot's family.
  - **R38.6** (spec document): Linear slots (`InsertPresentation`,
    `ReplacePresentation`) are outside this requirement.
  - **R38.2** (Player): When the slot declares allowed layouts, the Player
    MUST send the declared set, unchanged, on the resolution request to
    the APS. When the slot declares none, nothing is sent, and the set
    that binds the APS and the Player is the one R38.1 admits.

- **R39. The `custom` overlay layout (optional).**
  *Gist: An optional layout, `custom`, lets the APS place an overlay in a rectangle given in percent of the video viewport, inside a region the Publisher may bound; it is the only layout with no IAB counterpart.*

  `custom` is an **optional mode**: an implementation that does not
  support it is conformant to this specification. It is the one
  declared exception to the IAB mapping of R12 and to R10.2 / R10.3,
  and it applies to the overlay family only. The case is **UC-16** in
  [`04-use-cases.md`](04-use-cases.md).

  **Conformance criteria** (runtime):
  - **R39.1** (spec document): Supporting `custom` is OPTIONAL for every
    actor. The layout carries no IAB ad type; it is the only exception
    to R12.1's mapping, and the only layout for which this
    specification defines a position (an exception to R10.2 and
    R10.3). It applies only to non-linear overlay slots.
  - **R39.2** (Publisher): A Publisher that admits `custom` on a slot
    lists it in `@allowedLayouts`. It MAY also declare a **custom
    region** on the slot: a rectangle — x, y, width, height, in percent
    of the video viewport, origin top-left — within which a `custom`
    overlay must lie. With no region declared, the region is the whole
    viewport.
  - **R39.4** (APS): An option with layout `custom` MUST carry the
    overlay's rectangle in the same units, and that rectangle MUST lie
    entirely inside the region it received. It MAY be smaller than the
    region; it MUST NOT extend beyond it.
  - **R39.3** (Player): When the slot declares a custom region, the
    Player MUST send it on the resolution request together with the
    allowed layouts (R38.2), as the slot parameter of R29.1.
  - **R39.5** (Player): A `custom` option whose rectangle does not lie
    inside the slot's region (or the viewport when no region is
    declared) MUST NOT be rendered: it is not renderable, and the Player
    moves to the next option (R5.6). A Player that does not support
    `custom` treats every `custom` option as not renderable.

- **R19. Ad playback speed follows primary content.**
  *Gist: Ads play at the primary content's speed, so a 10 s ad at 2x is on screen for 5 s of wall-clock; the cap and beacon schedule still use the presentation timeline.*

  All ad content, linear or non-linear, MUST be rendered at the same
  playback speed as the primary content. A presentation window
  (presentation time + duration) does NOT define the wall-clock time
  the ad stays on screen: the effective on-screen duration is given by
  `duration / playback_speed`, governed by the primary content's
  playback speed at the time the ad is presented. For example, an ad
  with presentation time = 0 and duration = 10s, played while the
  primary content runs at 2x, is shown on screen for 5 seconds of
  wall-clock time. `duration` remains expressed on the presentation
  timeline (the single source of truth per DP-1.2); the wall-clock
  on-screen length is derived from it, never duplicated.

  **Conformance criteria** (runtime):
  - **R19.3** (spec document): A form's declared duration is a value on
    the presentation timeline for **every** form, including those with
    no intrinsic media — `image` and `html`. Its effective on-screen
    (wall-clock) length MUST be `duration / playback_speed`, not the raw
    `duration` value; the cap (R4.11) and the beacon schedule (R13.1)
    operate on the presentation-timeline `duration`.
  - **R19.1** (Player): The Player MUST render every ad form (linear
    or non-linear) at the same playback speed as the primary content
    at the moment the ad is presented.

- **R21. Pause-ad forms MAY be fullscreen or a partial overlay.**
  *Gist: A pause-ad may be presented fullscreen or as a partial overlay over the paused frame.*

  A pause-ad form MAY be presented fullscreen, occupying the entire
  screen surface, OR as a partial overlay composited over the paused
  primary frame. Both presentation surfaces are admissible; which one
  applies is a property of the pause-ad form / layout the Player
  selects (R5), not a fixed constraint of this requirement. The two
  surfaces are separate layout placements — `pause-fullscreen` and
  `pause-partial` (R12) — so a Publisher that wants only one of them
  can say so in the slot's `@allowedLayouts`, which is what makes this
  delegation something a Publisher can actually exercise. When the
  pause-ad is fullscreen, because it replaces the whole visual surface
  for the duration of the pause, the Player MAY release all resources
  held by the primary content and by any pre-existing overlay in order
  to present a fullscreen video, image, or web page. When the pause-ad
  is a partial overlay, the paused primary frame remains visible
  underneath it.

  R17 governs pause-ad priority over a coexisting overlay independently
  of the pause-ad's presentation surface: while the viewer is paused
  inside a pause-ad window, the pause-ad is the only ad surface visible
  and any coexisting overlay (R17) is suspended, whether the pause-ad
  is fullscreen or partial. This preserves R22's single-active-form
  bound — at most one non-linear ad form is active at any instant — so a
  partial pause-ad does not introduce simultaneous presentation of two
  forms. R16 governs the pause-ad lifecycle (bound to the pause state);
  the live-content presentation-time freeze is governed by R25; this
  requirement (R21) is about the admissible pause-ad presentation
  surfaces.

  **Conformance criteria** (runtime):
  - **R21.1** (Player): When the pause-ad's layout is `pause-fullscreen`
    (R12.5), the Player MAY release the resources held by the primary
    content and by any pre-existing overlay to present a fullscreen
    video, image, or web page.

- **R25. Pause-ad presentation-time freeze in live content.**
  *Gist: In live content, pausing inside a pause-ad window freezes the Player's presentation time so the pause-ad stays admissible until the viewer resumes.*

  In live content, when the viewer pauses inside the pause-ad's
  temporal window, the Player's presentation time MUST freeze inside
  that window for as long as the viewer remains paused — even though
  the live edge keeps advancing in wall-clock time. The pause-ad
  window is anchored to the Player's (frozen) presentation time, not
  to the still-advancing live timeline, so the pause-ad stays
  admissible until the viewer resumes. If the Player subsequently
  decides to resume at the live edge of the event, that jump is a
  Player action that occurs AFTER the resume from pause — it is not
  part of the pause-ad window. The guarantee is: once paused, the
  Player's presentation time stays frozen inside the pause-ad window
  regardless of the live content continuing to be produced.

  R16 governs the generic pause-ad lifecycle (admissible only in pause,
  dismissed on resume); this requirement (R25) governs the specific
  presentation-time freeze guarantee in live content.

  **Conformance criteria** (runtime):
  - **R25.1** (Player): In live content, while the viewer is paused
    inside a pause-ad window, the Player MUST keep its presentation
    time frozen inside that window for the full duration of the
    pause, regardless of the live edge advancing in wall-clock time.
    Any decision to resume at the live edge MUST be treated as a
    Player action occurring after the resume from pause, outside the
    pause-ad window.

- **R26. Side-by-side / double-box background element.**
  *Gist: In a side-by-side / double-box layout an optional advertiser background image (never video or HTML) fills the bands the two boxes leave uncovered.*

  In a
  **side-by-side / double-box** layout the shrunk primary content and the
  ad are composed as two on-screen boxes that leave bands uncovered. A
  **background element** fills them or they render as black, as R26.1
  states. The background mirrors the IAB **"Double Box Video +
  Background"** model: it is the advertiser's creative, not the
  Publisher's or the platform's.

  Reference: IAB Tech Lab, "Ad Format Guidelines for Digital Video
  and CTV" v2.0 (final, 2026-07-22), `v2.0.md` at commit `1c3cfa68c11d`
  (2026-06-22): "Double Box Video + Background", lines 121 and 125.
  https://github.com/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/blob/1c3cfa68c11db238de1ca91691a6d713c8b54a93/v2.0.md

  **Conformance criteria** (runtime + document-level):
  - **R26.1** (APS + Publisher): The background element of a side-by-side
    / double-box layout MUST be carried as a composition attribute of the
    layout the presentation option declares, not as a separate
    presentation option (R5). The token says whether it is present
    (R12.5): an option with `squeezeback-double-box-background` MUST
    carry one, and an option with `squeezeback-double-box` MUST NOT. The
    background element is always a still **image** — a branding surface,
    never a video or a web/HTML surface, so it never adds a video decoder
    — and it is the advertiser's creative. The primary content and the ad
    MUST be composed as the two boxes; the background element MUST fill
    the bands the two boxes leave uncovered, and with no background those
    bands MUST render as black.
  - **R26.3** (Player): The number and type of concurrent elements
    determine the device classes that can composite the side-by-side
    layout. The background element is always a still **image**, never a
    video and never a web/HTML surface, so it never consumes a video
    decoder. The primary content consumes one video decoder; the ad
    consumes a second video decoder only when the ad itself is a video,
    otherwise consuming an image / HTML surface. A side-by-side whose ad
    is **video** therefore requires **two** concurrent video decoders (the
    primary content plus the ad video) plus an image surface for the
    background, and MUST NOT be selected on a single-decoder device
    (R3 / R5). A side-by-side whose ad is an **image** or **HTML** surface
    needs **one** decoder (the primary content) plus an image / HTML
    surface for the ad and an image surface for the background, and a
    single-decoder image/HTML-capable device can render it. A non-video
    element (the ad when it is an image / HTML surface, or the image
    background) MUST NOT be selected on a device that cannot composite
    that surface type on top of video (e.g. an image background is not
    satisfiable on a video-only-overlay device such as D2, R3 / R5).

- **R27. L-shape / squeezeback (the "L-box") — a full-frame ad creative
  with the primary content shrunk on top.**
  *Gist: The L-shape / squeezeback has one full-frame ad creative in the background with the shrunk primary content on top; there is no separate third fill element.*

  The L-shape / squeezeback
  is a layout that has **one** ad creative — a single URL the ADS
  supplies, carrying an **image, a video, or a web/HTML** creative — and
  that creative is **always** placed **full-frame in the background**.
  The shrunk primary content is composited **on top of** the full-frame
  creative, in one region of the screen; the "L" is the band of the
  background creative that stays visible around the shrunk primary
  content (commonly the side and / or bottom). The L-shape therefore
  puts **two elements** on screen: the full-frame ad creative in the
  background and the shrunk primary content on top of it. There is **no
  separate third filler element**: the ad creative itself already covers
  the whole frame, so the region around the shrunk primary content is
  the ad creative, not a distinct background fill. This matches the IAB
  squeezeback model, in which the assets are provided in an underlay
  format (a full-frame branded creative with a cutout for the content).

  The L-shape is a **layout / presentation option** offered under R5
  (an ad candidate MAY list it among its ordered presentation options),
  not a slot-composition attribute.

  R27 applies to `squeezeback-frame` as it does to the L-shape tokens:
  one full-frame creative underneath, the shrunk primary content on
  top, in the region the token denotes. What differs is only that
  region, which the token carries (R12).

  Reference: IAB Tech Lab, "Ad Format Guidelines for Digital Video
  and CTV" v2.0 (final, 2026-07-22), `v2.0.md` at commit `1c3cfa68c11d`
  (2026-06-22): "Squeezeback", lines 120, 121 and 125.
  https://github.com/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/blob/1c3cfa68c11db238de1ca91691a6d713c8b54a93/v2.0.md

  **Conformance criteria** (runtime + document-level):
  - **R27.1** (APS + Publisher): An L-shape or `squeezeback-frame`
    presentation option MUST carry exactly one ad creative — the
    full-frame background creative — as an image, a video, or a
    web/HTML surface (R15). The shrunk primary content is not a creative
    the ADS / APS supplies; it is the main content the Player shrinks.
    The option MUST be composed of those two elements and no third: the
    ad creative covering the whole frame underneath, and the shrunk
    primary content on top of it, scaled into the region its `@layout`
    token denotes (R12.5).
  - **R27.3** (Player): The decoder-and-surface budget of an L-shape is
    driven by the media type of the full-frame ad creative. The shrunk
    primary content always consumes **one** video decoder. If the
    full-frame ad creative is a **video**, it consumes a **second** video
    decoder (two videos: the background creative and the shrunk primary
    content), so the L-shape is NOT satisfiable on a single-decoder
    device (R3 / R5). If the full-frame ad creative is an **image or
    HTML**, it consumes an image / HTML surface for the background and the
    L-shape needs only **one** decoder (the shrunk primary content) plus
    that surface; a single-decoder device that can composite that surface
    type underneath / around video can render it. An image / HTML
    full-frame creative MUST NOT be selected on a device that cannot
    composite that surface type together with video (R3 / R5).

- **R41. Which audio is heard while a non-linear ad is presented.**
  *Gist: By default a non-linear ad is presented without its audio, as in the IAB guidelines; the Publisher may allow the ad's audio on the window, and then an option may declare it. One audio source is heard at a time, at the level the viewer set.*

  The IAB guidelines this specification references (R12) state for
  each non-linear format that *"The default execution does not require
  audio"*, and for the squeezeback that *"The publisher will signal in
  the bid request if audio is required"*, for example during a lull in
  a sports broadcast. The default here is the IAB's, and the one who
  lifts it is the Publisher, because what is lost is the audio of its
  programme. The base specification defines nothing about an ad's
  audio, so this is an extension (R1.5). No volume level is defined:
  with one audio source heard at a time there is nothing for a level to
  express, and the loudness of the creative is the advertiser's under
  the IAB guidelines.

  **Conformance criteria** (runtime + document-level):
  - **R41.2** (Publisher): The Publisher MAY declare, on an overlay or
    pause window, that the ad's audio is allowed. A window that does
    not declare it does not allow it.
  - **R41.3** (APS): When the window allows it, the APS MAY declare on
    a presentation option that its audio is to be heard. An option that
    declares it MUST be presented with the ad's audio, in place of the
    primary content's audio on an overlay or squeezeback form, for as
    long as that option is presented. An option that does not declare
    it MUST be presented without the ad's audio: an overlay or
    squeezeback form with the audio of the presentation it is composited
    over, a pause-ad form with no ad audio.
  - **R41.4** (Player): When an option whose audio was heard ends,
    whatever ends it, the Player MUST restore the primary content's
    audio.
  - **R41.5** (Player + APS): When the window declares the allowance,
    the Player MUST send it on the resolution request (R29). The APS
    MUST NOT return an option that declares its audio when it did not
    receive the allowance.
  - **R41.6** (Player): An overlay or squeezeback option that declares
    its audio is satisfiable only on a device that can render that
    audio in place of the primary content's while the primary video
    keeps playing. On any other device the Player MUST treat the option
    as not satisfiable and move to the next option (R5.6); it MUST NOT
    render the option without its audio, because an ad sold with audio
    is not the same ad without it.
  - **R41.7** (Player): The Player MUST render at most one audio source
    at any instant, at the volume and mute state the viewer set on the
    device. This specification defines no mixing, ducking or gain
    level.

### Interaction & composition rules

Requirements that govern how ad forms and opportunity windows compose
and interact when more than one is in play: sequencing several
non-linear forms within a slot, layering a pause-ad over a coexisting
overlay, arbitrating overlapping same-family windows, and bounding the
screen to a single active non-linear form at any instant.

- **R14. Sequential non-linear ad candidates within a slot.**
  *Gist: A non-linear slot may carry several ad candidates, played one after another in declared order, the same way a linear break plays its ads.*

  A non-linear ad slot MAY be filled by more than one ad candidate
  played in **sequence**, exactly as a linear ad break plays its
  candidate ads one after another (R7). When the resolution document
  the APS produces declares several non-linear candidates for one
  slot, the Player presents them **one after another, in the order the
  candidates appear in the resolution document** — the same ordering
  contract R7 imposes on linear candidates. Each candidate contributes
  the one presentation option the Player selected for it under R5, so
  the sequence is a sequence of candidates and the alternatives inside
  a candidate are not part of it. For example, a 30 s overlay slot
  whose resolution document declares Overlay A (10 s), then Overlay B
  (10 s), then Overlay C (10 s) is presented as A, then B, then C, each
  starting when the previous one ends. The cumulative duration of the
  candidates is expected to match the opportunity window the Publisher
  declared for the slot (here, 30 s), and the Player enforces the slot
  cap against that cumulative duration per R4. That the forms play one
  at a time rather than concurrently — and the rationale for it — is
  governed separately by R22.

  This in-slot sequencing rule (candidates played in declared order) is
  distinct from how the Player handles **multiple overlapping
  opportunity windows of the same family in the primary `MPD`**, which
  is governed separately by R20. The two levels are independent: R20
  selects which opportunity window is served; this requirement (R14)
  governs the sequence of candidates inside the selected window's
  resolution document.

  **Conformance criteria**:
  - **R14.3** (spec document): The specification MUST NOT introduce a
    construct that implies or requires the parallel (simultaneous)
    rendering of two or more non-linear ad forms. Sequencing of forms
    within a slot is governed by the resolution document's declared
    candidate order (R7.1) and carries no separate "render-then"
    primitive beyond that order. The single-active-form runtime
    constraint itself lives in R22.

- **R17. Pause-ad priority over overlay.**
  *Gist: During a pause, a pause-ad takes priority over any coexisting overlay, which is suspended and then restored on resume.*

  This priority mechanism applies BETWEEN different ad families (a
  pause-ad over an overlay); it is distinct from the single-family
  overlap handling of R20. Suspending the overlay during a pause and
  restoring it on resume is a cross-family layering rule, not an
  in-slot sequencing of two forms within one family (R14). This
  priority holds regardless of the pause-ad's presentation surface
  (R21): whether the pause-ad is fullscreen or a partial overlay, while
  the viewer is paused inside the pause-ad window the pause-ad is the
  only ad surface visible and any active overlay is suspended, so there
  is no simultaneous composition of a pause-ad and an overlay during the
  pause (R22).

  When a pause-ad opportunity and an overlay opportunity are
  active at the same instant, the pause-ad is rendered on top of
  the overlay. The Player layers the two by priority: while the viewer
  is paused inside a pause-ad window, the pause-ad form is the
  only ad surface visible (the overlay is suspended). When the
  viewer resumes primary playback, the pause-ad is dismissed
  (per R16) and the overlay reappears if its slot window is
  still active; the overlay continues until its window expires.
  This priority is not Publisher-configurable — pause-ad above
  overlay during pause is the only admissible composition.

  **Conformance criteria** (runtime):
  - **R17.4** (spec document): The specification carries no
    construct that lets the Publisher, the ADS, or the APS invert
    this priority.
  - **R17.1** (Player): While the viewer is paused inside a
    pause-ad window AND an overlay is active, the Player
    MUST render the pause-ad form and MUST suspend the overlay
    rendering.
  - **R17.2** (Player): On resume from pause, the Player MUST restore
    the overlay rendering if the overlay slot window is still active;
    dismissing the pause-ad is R16.1.
  - **R17.5** (Player): When a viewer pause begins inside a pause
    opportunity window applicable to the presentation being output — a
    window declared in the linear ad's own `MPD` (R40.6), or a window of
    the triggering presentation that declares on top (R40.5) — while a
    linear ad occupies the screen, the Player MUST present the pause ad
    and MUST suspend the linear ad,
    and MUST resume it from where it was suspended when the viewer
    resumes. The pause
    ad is dismissed on resume (R16). The cross-family priority of this
    requirement therefore holds against the linear family as well as
    against an overlay.

- **R20. Overlapping same-family opportunity windows: first-window-wins with fallback.**
  *Gist: When same-family opportunity windows overlap, the Player serves the first and treats the rest as fallback, used only if the first produces no ad.*

  How the Player handles **multiple overlapping opportunity windows of
  the same family in the primary `MPD`** (the families are linear,
  overlays, and pause ads — each family is a category of ad). When two
  or more windows of the same family overlap in time in the primary
  `MPD`, the Player takes the first overlapping window — which R20.3
  identifies — and resolves its resolution document; that one
  resolution document may itself carry a sequence of candidates
  governed by the in-slot rule of R14. The remaining overlapping
  windows are FALLBACK: the Player resorts to them only when the first
  window produces no ad, and R20.1 enumerates exactly when that is. The two levels are independent:
  this requirement (R20) selects which window is served; R14 governs
  the sequence of candidates inside the selected window's resolution
  document.

  The rationale for resolving overlapping same-family windows as
  first-window-wins-with-fallback — rather than serving them
  concurrently — parallels the device-resource rationale behind the
  single-active-form constraint (R22.1). If two opportunity windows of
  the same family were allowed to be active at the same instant, the
  Player would have to decide which of two simultaneously resolvable ad
  presentations to render, and rendering both would mean two concurrent
  non-linear presentations — the same pressure on the device's decoder
  and resource budget that the one-form-at-a-time rule exists to avoid.
  Concurrency of windows is concurrency of presentation. By selecting
  the first window and treating the rest as fallback, the form we define
  never asks the device to present more than one ad at a time, and it
  never asks the Player to resolve a runtime conflict between two equally
  valid windows. Instead, the overlap is reinterpreted: it is not two
  things to play at once (which would complicate resource selection on
  the device), but a Publisher-declared chain of one primary window plus
  robust backups. When the first window fails to resolve its resolution
  document (the APS is unreachable, the event URL fails), the Player
  falls through to the next overlapping window as a backup. Overlap
  therefore stops being a concurrency case to arbitrate at runtime and
  becomes a simple, declared fallback chain.

  **Conformance criteria** (runtime):
  - **R20.2** (Publisher): All opportunity windows of one family that
    share a `Period` MUST be authored as `<Event>` entries inside a
    **single** `<EventStream>`. DASH admits at most one `EventStream`
    per `Period` for a given scheme and `@value` — §5.10.2.1: *"A
    Period shall contain at most one EventStream element with the same
    value of the @schemeIdUri attribute and the value of the @value
    attribute, i.e. all Events of one type shall be clustered in one
    Event Stream"*. An `EventStream` carrying an SGAI scheme carries no
    `@value` ([`06-naming-and-namespaces.md`](./06-naming-and-namespaces.md)
    defines no value space for these schemes), so every stream of one SGAI scheme in a `Period` has the
    same pair, and two sibling streams carrying it are not a conformant
    document.
  - **R20.4** (spec document): A resolution document whose family does
    not match the slot that requested it is not a resolution of that
    slot: it MUST be treated as a failed execution, its candidates
    MUST NOT be presented in the slot, and the chain of R20.1
    MUST continue to the next overlapping window of the slot's family.

    It ends the way a resolution carrying no candidates ends, and for
    the reason ADR 0011 gives for that case: the attempt produced no ad
    for this slot. A document of the wrong family cannot fill the slot
    whatever it contains, because its candidates are of a kind the slot
    does not admit. It is stated separately because its candidates may
    be renderable on the device; none of them belongs to the slot.
  - **R20.6** (spec document): R20.5 MUST be carried as a normative
    Player obligation. Stating it only in informative material does not
    bind a Player, and a rule that selects which presentation option
    reaches the screen cannot depend on a reader treating an
    illustration as a requirement. This is a **change of status** for a
    rule the specification already contained: it was answered where it
    could be read and not where it had to be obeyed.
  - **R20.1** (Player): When ad opportunity windows of the same family
    overlap in time within the primary `MPD`, the Player MUST select
    the first overlapping window (R20.3) and attempt to resolve it. An
    attempt **on a window** that does not produce an ad is a **failed
    execution**, and on a failed execution the Player MUST attempt the
    next overlapping window of the same family. This is the base specification's rule,
    stated in ISO/IEC 23009-1:2026 **§5.16.2.2.5** (*Playhead-triggered
    processing*), step 2: *"If execution fails, steps a-c above are
    repeated for next events in QE, until: — Execution succeeds, or —
    PRT of the topmost event in the queue is in the future (i.e.
    PRT > PHP), or — The queue is empty."*

    Each way the resolution itself can fail maps to a condition **§5.16.2.2.6**
    (*Execution*) lists, and the Player MUST treat all four alike:

    - the APS does not respond, or the request fails at the transport
      level — *"Alternative MPD is unavailable"*;
    - the response carries a final HTTP status other than `200` — the
      same condition: nothing was obtained;
    - the response carries a `200` whose body is not a resolution
      document the Player can parse — *"Alternative MPD is …
      invalid"*;
    - the response carries a well-formed resolution document that
      **carries no candidates** (R30) — *"Alternative MPD is a List
      MPD, and merge process resulted in no available media"*.

    When every overlapping window of the family has been attempted and
    none produced an ad, the Player MUST continue with the primary
    content uninterrupted: *"If no event can be successfully executed,
    the playback continues uninterrupted"* (§5.16.2.2.5). Where the
    Publisher declared no fallback window at all, that is the behaviour
    after the single attempt, which is what it has always been.

    For the **linear family this is adopted unchanged** from the base
    specification. For the **non-linear families the base specification
    does not reach** — its execution model is built on Alternative MPD
    events, and overlay and pause-trigger windows are not those — so
    this specification **extends the same rule to them**, for the
    reason R20.3 gives: one behaviour across every family, so that an
    implementer does not have to learn two.

    A resolution document carrying candidates none of which the device
    can render (R5.3) produced no ad, and is a failed execution.
    For the linear family this is the base specification's own
    condition: §5.16.2.2.6 lists *"The playback of the alternative
    presentation cannot start"* among the conditions under which
    execution fails, and states that its reasons *"include (but are not
    limited to)"* those it names. For the non-linear families it is the
    extension this criterion makes.
  - **R20.3** (Player): The Player MUST order overlapping windows of
    one family by **presentation time, oldest first**. Where two
    windows carry the same presentation time, the Player MUST take them
    in the order in which they appear inside the `EventStream`.

    For the linear family this is the base standard's own rule: the
    execution queue is *"a priority queue ... ordered by the
    presentation time PRT"* (§5.16.2.2.2), processed *"from oldest PRT
    to the most recent"* (§5.16.2.2.5). **It is not document order** —
    document order governs when an event is handed to the application
    (§5.10.2.1), which is an earlier and separate step.

    For the non-linear families the base standard does not reach: its
    execution model is built on a scheduled presentation time that
    overlays and pause-ads do not have. **This specification therefore
    extends the same rule to them**, so that one ordering governs
    every family and an implementer does not have to learn two. The
    tie-break by document position is likewise ours: the base
    standard's queue does not resolve equal presentation times, and
    document position is what remains once presentation time has
    stopped separating them.
  - **R20.5** (Player): The Player MUST bind the candidates each window
    in a fallback chain serves with **that window's own** declarations:
    its allowed layouts and its maximum duration. The Player MUST NOT
    apply the declarations of the window it stands in for. This follows from
    R20's ownership model — a declaration belongs to the window that
    carries it — and the alternative, binding the chain to the first
    window's declarations, contradicts it.

- **R22. Single active non-linear form; no concurrent presentation.**
  *Gist: At most one non-linear ad form is active on screen at any instant; no two non-linear forms are shown simultaneously.*

  Although a slot MAY carry a sequence of non-linear ad candidates
  (R14),
  what this edition does **not** permit is the **simultaneous**
  presentation of two or more non-linear ad forms: at any instant `t`,
  at most ONE non-linear ad form is active on the screen. Sequential
  forms (one ending, the next beginning) are in scope; overlapping two
  forms on screen at the same time is not.

  The rationale for the single-active-form constraint is **device
  resource simplicity**, specifically concurrent video-decoder budget.
  If two non-linear forms were both video overlays and were required to
  be shown at the same instant, the device would need to decode main
  content (1 video decoder) plus overlay A (1 decoder) plus overlay B
  (1 decoder) — three concurrent video decoders. Many target devices
  support only a small number of concurrent decoders (sometimes only
  two). By bounding the slot to one active non-linear form at a time,
  the device never needs more than main content plus one ad form — a
  budget that is always feasible across the device classes in R3.
  Hence the expectation of a single non-linear ad form on screen at a
  time.

  R14 permits the sequence of candidates within a slot; this
  requirement imposes that the sequence is played one form at a time,
  never overlapping.

  Simultaneous presentation of two or more non-linear forms is OUT OF
  SCOPE for this edition; a future edition MAY relax the single-active-
  form constraint and introduce concurrency semantics with explicit
  conflict-resolution and decoder-budget rules.

  **Conformance criteria** (runtime):
  - **R22.1** (Player): At any instant `t`, the Player MUST keep at
    most ONE non-linear ad form active on the screen. The Player MUST
    NOT present two or more non-linear ad forms simultaneously. This
    bound exists so the device never needs more than main content plus
    one ad form's video decoder concurrently (R3).

  **Across families.** R22 bounds non-linear forms only. Whether a
  non-linear form is composited over a linear presentation
  (`InsertPresentation`, `ReplacePresentation`) is governed by R40: by
  default it is not, and it is when the window declares that it is
  composited on top (UC-04). A non-linear ad shown during a replacement
  that is not advertising, such as a blackout, is declared inside the
  replacement's own presentation (UC-14).

- **R40. A non-linear window declares how it relates to the linear events it overlaps.**
  *Gist: A non-linear window is presented only over the content of the presentation that declares it; it neither replaces an inherited linear event nor is composited over an alternative presentation, unless the Publisher declares on the window that it supersedes the linear event it overlaps or that it is composited on top of it.*

  The base specification carries advertising and blackouts through the
  same alternative-presentation events. §5.16.1 describes the tool as
  *"the ability to switch between two independent Media Presentations,
  for applications such as pre-roll and mid-roll advertisement, as well
  as blackouts"*, and neither event scheme gives `EventStream@value` a
  value space that could tell them apart (*"This value is currently not
  required"*, Table 59; *"This value is currently not used"*, Table
  61). Whether an alternative presentation is an ad is therefore not
  observable by a Player (ADR 0012), and no rule here depends on it.
  Whether one is **active** is observable: a Player of this
  specification executes it.

  The Publisher knows what each of its events is. This requirement lets
  it declare, on the non-linear window, the one fact the Player needs,
  in one of three relations:

  - **Default (nothing declared).** The window is presented only over
    the content of the presentation whose `MPD` declares it. It does not
    replace an inherited linear event, and it is not composited over an
    alternative presentation. Two ads on screen at once never come from
    an overlap nobody declared.
  - **Supersede.** The window stands in for the inherited linear events
    whose presentation time falls within its span. A Player of this
    specification presents the window and does not execute those
    events, and executes them after all when the window presents no ad.
    A Player that does not implement this specification ignores the
    window and plays the linear events, so the linear break is the
    legacy fallback of a non-linear offering (UC-07, UC-17).
  - **On top.** The window is presented also while an alternative
    presentation that starts within its span is active, composited over
    it: a hybrid break (UC-04).

  **What a non-linear ad is anchored to.** A non-linear ad is shown
  over the primary content, and its window says when. An overlay or
  squeezeback window is anchored to the media-time range it declares:
  its ad is shown while the presentation plays through that range, and
  not outside it. A pause window is anchored to the viewer's pause: its
  ad is shown when the viewer pauses inside the window's range (R31),
  and lasts as long as the pause does (R16). That is why only an overlay
  or squeezeback window can stand in for a linear event: it occupies a
  known stretch of the timeline, and a pause window does not.

  **The content of an alternative presentation is a presentation of its
  own.** The primary content cannot know what a replacement contains, so
  a non-linear ad shown during it is declared by a window in the
  replacement's own `MPD`, over the replacement's content. The base
  specification already runs the alternative presentation as a second
  instance of the same client: *"there are two instances of DASH access
  engine, main and the alternative, both working as described above"*
  (§4.2). A blackout is the case (UC-14).

  **Conformance criteria** (runtime + document-level):
  - **R40.1** (Publisher): Whether a non-linear window overlaps
    inherited linear events in time is the Publisher's decision.
    Declaring a relation on a non-linear window is OPTIONAL. A window declares at most one relation, supersede or
    on top; a window that declares neither has the default relation. A
    pause window declares only on top: whether it presents an ad
    depends on a viewer pause, which is unknown at the presentation
    time of any linear event it would stand in for.
  - **R40.2** (Publisher): A Publisher that wants a non-linear ad
    presented during an alternative presentation MUST declare it either
    by a window in that alternative presentation's own `MPD`, or by a
    window of the triggering presentation that declares on top.
  - **R40.9** (spec document): A non-linear window is anchored as
    follows. An overlay or squeezeback window is anchored to the
    media-time range it declares: its ad is shown while the presentation
    that declares it plays through that range, and MUST NOT be shown
    outside it. A pause window is anchored to the viewer's pause inside
    its range (R31), and its ad lasts as long as the pause does (R16).
    The relation a window declares to the inherited linear events it
    overlaps (R40.1) means:

    - **default** (nothing declared): the window's forms MUST be
      presented only while the content of the presentation whose `MPD`
      declares the window is being output, and every inherited linear
      event it overlaps MUST be executed with its base semantics. While
      such an event is being executed, the window MUST NOT be presented
      and none of its beacons fired; a form on screen when
      the alternative presentation begins is suspended. When the
      presentation that declares the window is output again and the
      playhead is still inside the window's range, the window MUST be
      resumed in the same execution (R34.6): it is not a new entry, it
      does not resolve again, and it does not consume a once-per-session
      window a second time; the beacons of the suspended form are
      R13.3's. ADR 0025 records the decision;
    - **supersede**: the window MUST be presented, and the inherited
      linear events whose presentation time falls within its span MUST
      NOT be executed. When the window presents no ad — every attempt
      to resolve it is a failed execution under R20.1, or the device can
      render none of its candidates (R5) — those events MUST be executed
      as the base specification defines;
    - **on top**: the window MUST be presented also while an
      alternative presentation that starts within its span is active,
      composited over that presentation; the inherited linear event
      executes with its base semantics.
  - **R40.7** (spec document): The relation is declared on the
    non-linear window this specification defines. The specification
    MUST NOT add anything to the inherited linear events to carry it:
    the same base event means the same thing to every Player. How the
    declaration is carried is decided under the conventions of
    [`06-naming-and-namespaces.md`](06-naming-and-namespaces.md).
  - **R40.8** (spec document): R40.3 is a recorded exception to R1.5:
    a Player of this specification does not execute a base event that
    the base specification would execute. The reason is that the
    departure is declared explicitly by the Publisher, who authored
    both the event and the window, on a construct this specification
    defines; and that a Player that does not implement this
    specification, which does not recognise the window, executes the
    base event exactly as the base specification defines. ADR 0020
    records the decision.
  - **R40.3** (Player): When a window that declares supersede presents
    no ad, the Player MUST execute the inherited linear events it stood
    in for under the base specification's rules, including those for an
    execution that starts after an event's presentation time. How early
    the Player resolves the window so that the fallback stays reachable
    is the Player's decision, within the offset of R36.
  - **R40.4** (Player): When a window with the default relation is
    resumed (R40.9), the Player MUST present the suspended form from
    where it was suspended, then the rest of the sequence, until the
    window ends or its cap is reached. When the presentation resumes at
    a point outside the window's range, the execution has ended.
  - **R40.5** (Player): A window that declares on top is composited over
    the alternative presentation within the device's capability (R3, R5)
    and R22. While composited, the window's cap accrues on that
    presentation's timeline (R4.11), and a form on screen MUST end when
    that presentation ends.
  - **R40.6** (Player): The Player MUST process the non-linear windows
    declared in an alternative presentation's `MPD` as that
    presentation's own: they are presented over its content, and
    R40.3–R40.5 and R40.9 apply to them against the alternative presentations it
    triggers in turn.

### Tracking

Requirements governing what is reported back and through which carrier
— the tracking-beacon scheme, ADS-directed beacon schedules, and the
carriers for creative metadata and non-AV assets.

- **R6. Ad tracking beacon carrier.**
  *Gist: In-band tracking beacons ride the existing DASH callback event scheme rather than a newly invented carrier.*

  The specification MUST specify how in-band
  ad tracking beacons (impression, start, quartiles, complete, etc.)
  are carried in the resolution document. Beacons bound to a time
  ride the existing DASH callback event scheme
  (`urn:mpeg:dash:event:callback:2015`, §4.7 / §5.10.4.5), as R13.1
  states — tracking `<Event>` entries inside an `<EventStream>` of that
  scheme in the ad MPD or sub-MPD. New tracking carriers MAY be
  introduced only when the callback scheme cannot express the required
  semantics, and only after a documented gap analysis per R9 (R6.3).
  A Player ignores unknown namespaces on tracking-related extension
  elements (R6.4).

  Application-level creative metadata that has no native DASH carrier
  is governed separately by R23, and the carrier for non-AV creative
  assets is governed separately by R24; both are distinct from this
  requirement (R6 covers tracking beacons, not creative metadata or
  asset URLs). The timeline-scheduled ad beacons reuse this callback
  carrier.

  **Conformance criteria** (runtime + document-level):
  - **R6.1** (spec document): The specification MUST specify how in-band ad
    tracking beacons are carried in the resolution document.
  - **R6.3** (spec document): A new tracking carrier MAY be
    introduced only when the callback scheme cannot express the
    required semantics, and only after a documented gap analysis
    per R9.
  - **R6.5** (spec document): In a non-linear resolution document, the
    scope of a beacon's `@id` is **the candidate** that carries it.
    Two beacons
    carrying the same `@id` in two different candidates of one
    resolution document are two distinct beacons, and both MUST fire. On a `ListMPD` the
    base scope applies unchanged (R1.5): `Event@id` is scoped to its
    `@schemeIdUri` / `@value` pair over the whole media presentation
    (DASH Table 44), so the ads of one `ListMPD`, streams merged from
    their sub-MPDs included, share one scope. The per-candidate scope
    above governs the candidates of a non-linear resolution document.
  - **R6.7** (spec document): The specification MUST state how a
    resolution document carrying the candidate-level beacon carrier is
    validated. A validation procedure that reports such a document
    valid while skipping the foreign-namespace subtree has not checked
    the tracking carrier at all, which is the outcome a reader is most
    likely to arrive at by default.
  - **R6.8** (APS): Within a candidate, the APS MUST NOT emit two
    beacons with the same URL at the same presentation time.
  - **R6.4** (Player): A Player MUST safely ignore unknown
    namespaces on tracking-related extension elements, per the DASH
    extension rules invoked by R1.

- **R13. Non-linear ad tracking — ADS-directed callbacks.**
  *Gist: The ADS owns the beacon schedule (which beacons, at which relative times); the Player just executes what the resolution document carries.*

  The specification MUST define a tracking mechanism that allows
  the ADS to instruct the Player on which tracking beacons to
  fire, and at which points relative to the ad's presentation. The
  ADS declares the schedule in its decision document; the APS
  expresses it in the resolution document using DASH callback events (or an equivalent
  baseline DASH construct); no new tracking event scheme is
  introduced. Beacon timings are **relative to the ad's
  presentation time**, and the **ADS is the authority** over the
  tracking schedule — the spec does NOT prescribe specific
  fractions (no hardcoded quartiles), granularity, or beacon
  count. The Player executes the schedule it reads from the
  resolution document.

  **Conformance criteria**:
  - **R13.1** (APS): When the resolution document carries tracking
    instructions bound to a time, the APS MUST express them as DASH
    callback events — `<Event>` entries inside an `<EventStream>` of
    scheme `urn:mpeg:dash:event:callback:2015` in the ad `MPD` or
    sub-`MPD` (or an equivalent baseline DASH construct) — translating
    the tracking events the ADS declared in its decision document. Their
    times are relative to **the presentation of the candidate that
    hosts them**: an `<EventStream>` hosted as foreign-namespace open
    content inside a candidate is timed against that candidate's own
    presentation, not against a `<Period>` the element does not sit in.
    The Player dispatches them as the base specification dispatches
    callback events (DASH §5.10, §5.10.4.5), seeks included. Conformance is
    checked against the resolution document alone: it fixes the form
    the instructions take and the timebase they use, and it does not
    reveal how many beacons the ADS declared.
  - **R13.4** (spec document): The specification MUST NOT introduce
    a new tracking event scheme; reuse of the DASH baseline
    callback mechanism is mandatory for beacons bound to a time.
    Beacons bound to an occurrence rather than to a time are governed
    by R42.
  - **R13.5** (APS + ADS): The fidelity of the transcription — that
    the APS neither adds, removes, nor reorders the beacons the ADS
    declared — is part of the APS-to-ADS contract those parties
    maintain directly, outside this specification (R18). The ADS
    declares the schedule and receives the beacons, so it is in a
    position to enforce that fidelity; the resolution document is
    not, because it does not show what was declared.
  - **R13.6** (APS): Beacons MAY be attached to a single presentation
    option instead of to the candidate. A beacon attached to an option
    reports that option: it MUST fire only when that option is
    presented, and MUST NOT fire for an option that was not. A beacon
    attached to the candidate fires whichever option is presented. This is what lets the ADS learn
    which of the formats the advertiser allowed (R5.8) was shown.
  - **R13.8** (spec document): The specification defines which beacons
    the Player fires, and MUST NOT define how the beacons
    received are interpreted. Whether an ad aborted after it began
    rendering counts as viewed is for whoever reads the beacons.
  - **R13.9** (spec document): The specification MUST include an
    informative annex on reading the beacons received: worked examples
    of what the Player dispatches on a seek back, a seek forward, a
    trimmed ad and a re-execution, for whoever computes what was viewed.
    The annex adds no rule.
  - **R13.3** (Player): A trim, a dismissal or a resume ends the ad's
    presentation timeline at that instant; its events are dispatched
    under R13.1 up to and including that instant.

- **R23. Application-level ad metadata carrier.**
  *Gist: The specification defines an SVTA-namespaced place for creative metadata with no native DASH carrier; emitting it and reading it are both optional.*

  Generic application-level metadata that has no native DASH carrier
  (e.g. `AdSystem`, `AdTitle`, etc.) has a defined place to ride:
  extension elements in the SVTA Ads WG namespace. This carrier is
  **optional and non-interoperable by design** — nothing obliges an APS
  to emit it or a Player to read it, and a legacy Player discards the
  extension elements as an unknown namespace per the DASH extension
  rules invoked by R1, so nothing in the ad presentation breaks either
  way. That is what makes this a requirement on the specification
  rather than on an implementation: what can be checked is that the
  place exists and is named, not that anyone used it. This requirement
  governs generic creative metadata, distinct from the tracking beacon
  carrier of R6 (both are "carriers", but R6 carries tracking beacons
  while R23 carries creative metadata).

  **Conformance criteria** (document-level):
  - **R23.1** (spec document): The specification MUST define, in the
    SVTA Ads WG namespace, the extension elements that carry generic
    application-level metadata with no native DASH carrier
    (`AdSystem`, `AdTitle`, etc.), and MUST state that emitting them
    and reading them are both optional.
  - **R23.2** (spec document): A candidate MAY carry identifiers of its
    creative, each a scheme and a value, as many as the ADS declared.
    Emitting them and reading them are both optional. What they serve
    on the client side is verification: a Player that runs a
    verification SDK hands it the identifiers of the candidate it
    renders together with its verification resources (R44.3). Where
    the base specification provides a construct that identifies the
    asset a Period belongs to, R1.5 applies. The Player decides nothing
    from an identifier, so this does not bring the advertiser's
    identity into the Player's rendering decisions (OOS-8).

- **R24. Non-AV creative asset carrier (RFC 4337 avoidance).**
  *Gist: URLs for non-AV creatives (image, HTML) must use a DASH-conformant carrier, never an @mimeType path bound by RFC 4337.*

  When a
  non-AV ad form (`mediaType ∈ {html, image, ...}`) is carried in the
  resolution document, the asset URL MUST NOT be expressed as
  `@mimeType` on an AdaptationSet or Representation reached through any
  path bound by RFC 4337. It MUST be carried via one of the DASH-
  conformant carriers enumerated by DR-6. This requirement governs the
  carrier for non-AV creative assets, distinct from the tracking beacon
  carrier of R6.

  **Conformance criteria** (runtime + document-level):
  - **R24.1** (APS / spec document): When a non-AV ad
    form (`mediaType ∈ {html, image, ...}`) is carried in the
    resolution document, the asset URL MUST NOT be expressed as
    `@mimeType` on an AdaptationSet or Representation reached through
    any path bound by RFC 4337 (DR-1, DR-5 in
    [`08-dash-extension-rules.md`](./08-dash-extension-rules.md)).
    It MUST be carried via one of the §5.2.1 / §5.10 / §5.8.4.x
    carriers enumerated by DR-6, per R1.2.

- **R33. Pause-ad delivery is measured with the base specification's play-list metric.**
  *Gist: The paused interval is derived from the `PlayList` metric DASH already defines; this specification adds no metric of its own, and measures filled duration rather than opportunity count.*

  A pause slot has no authored duration (R31), so what is worth
  measuring is how much of the paused interval carried an ad, not how
  many pause opportunities occurred. **The number of opportunities is
  set by the viewer**, who decides when and how often to pause: it can
  be neither controlled nor incentivised, and a figure that moves for
  reasons no party influences reports nothing about how well the slot
  was served. **The filled fraction can be influenced**, by the APS
  returning candidates that keep the slot filled for longer.

  The measurement is already defined by the base specification and is
  adopted unchanged. Annex D.4.6 defines the `PlayList` metric as *"a
  list of playback periods"*, where a playback period is *"the time
  interval between a user action and whichever occurs soonest of the
  next user action, the end of playback or a failure that stops
  playback"*. Two of its fields carry everything a pause slot needs:

  - Each playback-period entry declares a `starttype`, whose value
    space includes **`Resume` — "Resume from pause"**. The entry whose
    `starttype` is `Resume` is the one that ends a pause.
  - Inside a playback period, each continuously rendered stretch
    declares a `stopreason`, whose value space includes
    **`UserRequest`** and **`Rebuffering`**. That is what separates a
    viewer pause from a stall: a period that stopped on `Rebuffering`
    is not a pause opportunity, and R31's window never triggered.

  **The paused interval is therefore derived, not measured
  separately**: it is the interval between the end of a playback
  period whose last rendered stretch stopped on `UserRequest`, and the
  `start` of the next entry whose `starttype` is `Resume`. Against
  that interval, the duration the pause ad actually occupied is the
  filled fraction.

  **How the measurement reaches anyone is out of scope**, and the base
  specification takes the same position about its own metrics: *"This
  document does not define mechanisms for reporting metrics; however,
  it does define a set of metrics and a mechanism that may be used by
  the service provider to trigger metric collection and reporting at
  the clients, if a reporting mechanism is available"* (§5.9.1). This
  specification defines the quantity and inherits that silence about
  transport.

  **Conformance criteria** (runtime + document-level):
  - **R33.1** (spec document): This specification MUST NOT define a
    metric of its own for pause-ad delivery. The quantity is derived
    from the `PlayList` metric of Annex D.4.6; defining a parallel
    metric for something the base specification already measures is
    the duplication R9 exists to prevent.
  - **R33.3** (spec document): The transport by which any measurement
    reaches the Publisher, the APS or the ADS is out of scope, as it
    is for the base specification's own metrics (§5.9.1).
  - **R33.4** (Publisher): Content carrying pause opportunity windows
    MUST request the `PlayList` metric through the base
    specification's `Metrics` element, in the `MPD` that declares the
    windows. An alternative presentation that declares pause windows
    of its own (R40.6) requests the metric in its own `MPD`; the
    request of the presentation that triggered it does not cover it. Collection is triggered by the
    service provider and not by the Player — *"The trigger mechanism
    is based on the `Metrics` element in the MPD"* (§5.9.1) — so
    without this declaration R33.2 defines how to derive a quantity
    that nothing obliges anyone to collect.
  - **R33.2** (Player): A Player that reports metrics MUST derive the
    paused interval from the `PlayList` entries: it is the interval
    between the end of a playback period whose last rendered stretch
    stopped on `UserRequest`, and the `start` of the next entry whose
    `starttype` is `Resume`. It MUST NOT count a playback period that stopped on
    `Rebuffering` as a pause opportunity.

    *Privacy note:* the `PlayList` entries record what the viewer did —
    when they paused, sought and resumed. Reporting metrics is optional
    (DP-4), and whether a Player reports them is subject to the policies
    that apply to whoever deploys it.

- **R28. ClickThrough carrier — normative and interoperable.**
  *Gist: The resolution document carries the ClickThrough URL and its click-tracking URLs in an explicit, normative, interoperable carrier.*

  The
  resolution document MUST carry the ad's ClickThrough URL and its
  associated click-tracking URL(s) in a normative carrier that the
  specification defines explicitly, so that every Player conformant to
  this specification reads them the same way.

  The guarantee is scoped to Players that implement this
  specification, and it can only be scoped that way. DASH does not
  specify Player behaviour normatively — §8.1 states that "profiles
  merely specify restrictions on MPD and Segments rather than DASH
  Client behaviour" — and §5.2.1 contemplates a client removing every
  element outside the Annex B schema and still presenting a conforming
  Media Presentation. An obligation on a Player that does not
  implement this specification is therefore not available to be made,
  here or in any other extension of DASH.

  **Conformance criteria** (runtime + document-level):
  - **R28.1** (APS): When an ad candidate in the resolution document
    carries a ClickThrough, the ClickThrough URL and any click-tracking
    URL(s) accompanying it MUST be carried in the normative carrier this
    specification defines, and not elsewhere. Whether a ClickThrough has
    any associated click-tracking URL is the advertiser's decision and
    is not constrained here. Conformance is checked against the
    resolution document alone: a ClickThrough or a click-tracking URL
    carried outside the normative carrier is a violation the document
    shows. When the viewer activates the ClickThrough, its click-tracking
    URLs MUST fire, and its destination MUST be made available to the
    viewer by the means the device has. How is up to the Player, as for
    disclosure (R48.3): opening the destination, showing its URL on
    screen, or a device-native action all conform.
  - **R28.3** (APS + ADS): Whether a ClickThrough the ADS declared
    reaches the resolution document at all is part of the APS-to-ADS
    contract those parties maintain directly, outside this
    specification (R18). The ADS declares the ClickThrough and receives
    the click-tracking, so it is in a position to enforce that it
    travels; the resolution document is not, because it does not show
    what was declared.
  - **R28.2** (Player): A Player conformant to this specification MUST
    read the carrier of R28.1 with the meaning R28.1 gives it.

- **R42. Beacons bound to a viewer action or to a failure, not to a time.**
  *Gist: The resolution document can carry beacons that fire on a viewer action or on a failure of the ad, which the callback scheme cannot express because they have no presentation time.*

  The callback scheme fires a beacon at a presentation time, and the
  base specification defines no event triggered by the viewer. A pause,
  a mute or a dismissal has no presentation time, so R6.3 admits a
  carrier of its own for them, as R28 does for the click. It is a
  carrier and not a tracking event scheme, so R13.4 is not contradicted.
  A beacon URL is fired as the ADS wrote it and the APS carried it: a
  value the ADS needs in it is written into the URL by the APS when it
  builds the resolution document (OOS-10).

  **Conformance criteria** (runtime + document-level):
  - **R42.1** (spec document): The specification MUST define a
    normative carrier for beacons bound to an occurrence rather than to
    a presentation time, for this closed set of occurrences on an
    accepted ad: the viewer dismisses or skips it (R35); the viewer
    pauses it and resumes it; the viewer mutes or unmutes it; it fails
    at runtime (R1.4, R1.6); none of its options renders and at least
    one of them failed its first request (R5.9). The set is closed for
    this edition. Each such beacon MUST fire once per occurrence, when
    the occurrence happens on the ad that carries it, and never from the
    timeline.
  - **R42.2** (APS): When the ADS declared beacons for any of these
    occurrences, the APS MUST carry them in that carrier and not in the
    callback scheme. Whether they reach the resolution document at all
    is part of the APS-to-ADS contract (R18), as in R28.3.
  - **R42.4** (spec document): The annex that maps a VAST response to a
    resolution document (R11.5) MUST show which VAST tracking events map
    to each occurrence.
  - **R42.3** (Player): A Player conformant to this specification MUST
    read the carrier of R42.1 and fire its beacons with the meaning
    R42.1 gives them.

- **R44. Ad verification resources.**
  *Gist: The resolution document carries the verification resources the ADS declared for an ad, opaque to this specification; a Player that runs a verification SDK hands them over for the ad it renders.*

  An ADS can declare verification resources for an ad — a VAST-based
  one does, though the ADS is not bound to VAST — and R11.4 requires
  the resolution document to have a place for what such an ADS
  expresses. The resources are opaque here: what a vendor does with
  them is the vendor's, and running a verification SDK does not affect
  playback, so it is not required of the Player.

  **Conformance criteria** (runtime + document-level):
  - **R44.1** (spec document): The specification MUST define a carrier,
    per candidate, for the verification resources the ADS declared: for
    each, a vendor identifier, an optional resource locator and
    optional opaque parameters. Their meaning belongs to the vendor, not
    to this specification.
  - **R44.2** (APS): When the ADS declared verification resources for
    an ad, the APS MUST carry them in that carrier. Fidelity is part of
    the APS-to-ADS contract (R18).
  - **R44.3** (Player): Running a verification SDK is OPTIONAL. A Player
    that runs one MUST hand it the verification resources and the
    creative identifiers (R23.2) of the candidate it renders, and the
    region the ad occupies on screen, which on a squeezeback is not the
    region of the primary content.

    *Privacy note:* a verification SDK measures the device and its
    screen, and what it measures leaves the Player for a third party.
    Running one is optional (DP-4), and whether a Player runs one is
    subject to the policies that apply to whoever deploys it.

- **R47. Viewability beacons.**
  *Gist: The resolution document can carry the beacons an ADS declares for whether an ad was viewable; the Player fires the one that matches what it could determine.*

  An ADS can declare three beacons for an impression — a VAST-based one
  does, though the ADS is not bound to VAST: one for an
  ad that was viewable, one for an ad that was not, and one for when
  viewability could not be determined. R11.4 requires a place for them.
  Each is bound to a determination the Player makes, not to a
  presentation time, so they are occurrences in the sense of R42 and
  ride its carrier. What counts as viewable is not defined here.

  **Conformance criteria** (runtime + document-level):
  - **R47.1** (APS): When the ADS declared viewability beacons for an
    ad, the APS MUST carry them in the carrier of R42.1, each marked
    with which of the three outcomes it reports. Fidelity is part of the
    APS-to-ADS contract (R18). Each beacon reports its outcome: it MUST
    fire once per impression when that outcome is determined, and the
    undetermined beacon is the outcome of a Player that does not
    determine viewability.
  - **R47.3** (spec document): The annex of R11.5 MUST show how a VAST
    viewability declaration maps to the three outcomes.
  - **R47.2** (Player): A Player conformant to this specification MUST
    fire the beacons of R47.1 with that meaning: the beacon of the
    outcome it determined, or, when it does not determine it, the
    undetermined beacon when the candidate carries one.

    *Privacy note:* whether an ad was viewable is a determination the
    Player makes about the viewer's screen, and the beacon of a
    determined outcome discloses it. Determining it is optional (DP-4);
    the undetermined beacon discloses nothing about the device.

- **R48. Regulatory ad disclosure.**
  *Gist: Where regulation or industry programmes require an ad to disclose information to the viewer, the resolution document can carry it, and the Player presents it in whatever way its device can.*

  **Why this requirement exists.** Regulation (EU) 2022/2065 (Digital
  Services Act), Article 26(1), requires *"Providers of online platforms
  that present advertisements on their online interfaces"* to ensure
  that, *"for each specific advertisement presented to each individual
  recipient"*, the recipients can identify *"in a clear, concise and
  unambiguous manner and in real time"*:

  - (a) *"that the information is an advertisement"*;
  - (b) *"the natural or legal person on whose behalf the advertisement
    is presented"*;
  - (c) *"the natural or legal person who paid for the advertisement if
    that person is different from the natural or legal person referred
    to in point (b)"*;
  - (d) *"meaningful information directly and easily accessible from the
    advertisement about the main parameters used to determine the
    recipient to whom the advertisement is presented"*.

  Industry programmes answer the same need; AdChoices is one. The fields of R48.1 exist to cover those four
  points: the label covers (a), the two party names cover (b) and (c),
  and the visual indicator with its destination URL covers (d). Without
  a carrier, a Publisher bound by the article could not meet it for an
  ad delivered through this specification, so this requirement is not
  optional decoration.

  Article 26 obliges providers of online platforms. This specification
  does not decide whether a given service is one: it provides where the
  information travels and what the Player does with it.

  **The carrier is per candidate** (this note on the source is
  informative) because that is where VAST carries it: *"The structure for Linear icons uses the `<Icons>` element
  (plural) as a container for one or more `<Icon>` elements"*, whose
  parent is *"Linear in both InLine and Wrapper formats"*, and each
  `<Icon>` names *"The program represented in the icon (e.g.
  "AdChoices")"* (VAST 4.3, §3.11 and §3.11.1). A candidate is one ad
  creative, and its options are renditions of it (R5.8), so the
  disclosure belongs to the candidate and not to an option. VAST offers
  icons only on linear creatives, *"because icons can be easily
  inserted in NonLinear ads and companion creative using existing
  features"* (§3.11); this specification carries the disclosure on
  every candidate, because a Player that has to present it on a device
  that cannot render the creative's own icon needs it as data. The
  rule of R48.3 against fetching an indicator that is not rendered is
  also VAST's: *"Pre-fetching the icon resource may cause the icon
  provider to falsely record an icon view when the icon may not have
  been displayed"* (§2.3.7.2).

  **Conformance criteria** (runtime + document-level):
  - **R48.1** (spec document): The specification MUST define a carrier,
    per candidate, for the disclosure information the ADS declared for
    that ad: an identifier of the disclosure programme, and optionally
    a visual indicator, a destination URL, the name of the party on
    whose behalf the ad is presented and, when different, of the party
    that paid for it, and a short label identifying the content as
    advertising.
  - **R48.2** (APS): When the ADS declared disclosure information for
    an ad, the APS MUST carry it in that carrier. Fidelity is part of
    the APS-to-ADS contract (R18).
  - **R48.3** (Player): When the candidate it renders carries disclosure
    information, the Player MUST make it available to the viewer by the
    means its device has. How is up to the Player: rendering the visual
    indicator, a device-native indicator, or a remote-control action
    that shows the destination URL on screen all conform. A Player MUST
    NOT fetch a visual indicator it cannot render, because fetching it
    can be counted as a view of it.

### Governance

Requirements that constrain how the proposal itself is authored —
justifying every addition or omission, minimising net new constructs,
and deferring layout to existing primitives.

- **R8. Justify any addition or omission.**
  *Gist: Every new construct, and every deliberate choice not to reuse an existing one, is justified inline in the document.*

  Whenever the proposal
  introduces a new construct or chooses not to reuse a construct
  that already exists in MPEG-DASH, the document must explicitly
  state why. The default is reuse; departures are documented inline
  with the design decision.

  **Conformance criteria** (document-level):
  - **R8.1** (spec document): Every new construct introduced by the
    proposal MUST be accompanied by an inline justification stating
    why an existing MPEG-DASH construct could not be reused.
  - **R8.2** (spec document): Every deliberate omission of an
    existing MPEG-DASH construct that a reader might expect to see
    reused MUST be documented inline with the design decision.

- **R9. Minimise net new constructs.**
  *Gist: Reuse existing MPEG-DASH machinery wherever possible; add a new construct only when nothing existing can be made to fit.*

  The proposal must reuse
  existing MPEG-DASH machinery (events, manifests, presentations,
  schemes) wherever possible. New constructs are introduced only
  when an existing one cannot be made to fit, and only after
  considering whether an extension to the existing construct would
  suffice.

  **Conformance criteria** (document-level):
  - **R9.1** (spec document): The proposal MUST reuse existing
    MPEG-DASH machinery (events, manifests, presentations, schemes)
    wherever possible.
  - **R9.2** (spec document): A new construct MUST NOT be
    introduced unless an existing one cannot be made to fit.
  - **R9.3** (spec document): Before introducing a new construct,
    the proposal MUST consider whether an extension to an existing
    construct would suffice, and document the outcome of that
    consideration.

- **R10. Do not recreate a layout system.**
  *Gist: Spatial layout of overlays is delegated to HTML5 / CSS; the spec does not build a parallel layout engine.*

  The solution must defer
  to existing layout primitives (HTML5 / CSS) for the spatial
  arrangement of overlays. Maintaining a parallel layout standard is
  out of scope and adds long-term maintenance cost. (This
  requirement was raised by an MPEG-DASH contributor, chair of MPEG-DASH,
  during the review of earlier iterations of the proposal.)

  **Conformance criteria** (document-level):
  - **R10.1** (spec document): Spatial arrangement of overlays MUST
    be delegated to HTML5 / CSS layout primitives.
  - **R10.2** (spec document): The specification MUST NOT define a parallel
    layout standard for overlay placement.
  - **R10.3** (spec document): Position semantics inside a layout
    (left, right, top, bottom, etc.) are out of scope for the spec.
    Where an ad sits inside its layout follows from the IAB CTV ad
    type that the `@layout` token names (R12.2, R12.4) and is
    rendered with HTML5 / CSS primitives (R10.1). This specification
    declares no positioning vocabulary of its own, which is what
    R10.2 forbids. The one exception is the optional `custom` overlay
    layout (R39), whose rectangle is a position by definition.

## Out of Scope

- **OOS-1. Building a new layout engine.** Spatial arrangement of
  overlays is delegated to HTML5 and CSS, aligned with the IAB CTV
  Ad Standard. The specification MUST NOT define a parallel layout
  standard.
- **OOS-2. Defining the ADS's internal decisioning logic.** The
  proposal only specifies the contract between the MPD event, the
  Player's resolution request, and the resolution document the APS
  returns. Targeting, frequency capping, brand safety filtering and
  similar ADS concerns — and the APS-to-ADS exchange that conveys
  them — remain implementation-specific.
- **OOS-3. Specific position semantics inside a layout** (left,
  right, top, bottom). They follow from the IAB CTV ad type that the
  `@layout` token names (R12.2, R12.4), and are rendered with
  HTML5 / CSS primitives.
- **OOS-4. Creative carrier formats outside R15.** Carriers other
  than the admissible set defined in R15 — for example raw
  JavaScript (`application/javascript`), SVG-as-payload, PDF,
  proprietary binary creatives — are out of scope for this edition.
  Senders that need scripted creatives MUST wrap the script inside
  an HTML document and use `text/html` per R15.
- **OOS-5. Interactive ad frameworks.** An ad built on an interactive
  framework such as SIMID is delivered by that framework, not by this
  specification: SIMID is not among the ad types R12 enumerates, and
  this edition defines no non-linear form that carries a SIMID
  payload.
- **OOS-6. Single-decoder slice or tile replacement.** Replacing a
  slice or a tile so that one decoder carries both the primary content
  and the ad is out of scope for this edition. The technique exists —
  it is most practical in HEVC and AV1 — and a future edition may
  cover it; this edition's decoder-budget reasoning (R3, R22) assumes
  one decoder per concurrent form.

- **OOS-7. Preventing a viewer from seeking past a non-linear
  opportunity window.** The base specification provides `@noJump`,
  which forbids the playhead moving from a point before an event's
  presentation time to a point past the end of its active period
  without executing the event (§5.16.5). On an **inherited linear
  break the mechanism is preserved unchanged**: the ad occupies the
  timeline, so forbidding the jump forbids skipping the ad, which is
  what it exists for.

  On the **non-linear families this specification defines it is out of
  scope**, and the reason is what the window actually spans. A
  non-linear ad is presented over the primary content, which keeps
  playing underneath it, so the region the window covers is programme.
  Forbidding the jump there would not oblige the viewer to watch the
  ad — it would oblige them to watch a stretch of the programme they
  chose to skip. The mechanism would be doing something other than
  what it was built to do.

  This is an **exception and not an omission**, and the difference is
  the point of writing it down: `@noJump` exists, it is understood,
  and it is excluded on one family for a stated reason. A construct
  absent from a specification says nothing about whether anyone
  considered it.

- **OOS-8. Linking the two portions of a hybrid break.** In a hybrid
  break a linear ad takes the screen and an overlay is composited on
  top of it, and the two are selected independently. This
  specification provides no way for the Publisher to declare a
  constraint between them — *"if the linear ad is from advertiser X,
  suppress the overlay"* — and a Player is never asked to enforce one.

  The need is real and commercial: an advertiser who bought the full
  screen does not want a competitor's overlay on top of it. It is
  excluded because enforcing it in the Player would require the
  advertiser's identity to reach the Player, putting commercial data
  into a contract that is about what may be rendered; and because
  competitive separation is already the ADS's, by name, in R2.
  Declaring it here would create a second authority over one outcome.

  Exclusivity between portions is obtained from the ADS, which knows
  about advertisers and competitors and already carries the
  responsibility. ADR 0016 records the decision, including why the
  APS is not the answer either.

- **OOS-9. Ads outside the video surface.** This specification covers
  only ads the video Player renders on the playing or paused video,
  because the contract it defines is between a manifest and the Player
  that plays it. An ad the application renders in its own interface is
  outside that contract and outside this specification, whatever IAB
  calls it: menu ads (IAB *Menu Ad*: home screen, content menu, guide /
  EPG), home-screen and launcher ads, screen saver ads (IAB *Screen
  Saver Ad*), and companion or multi-screen ads (IAB *Companion Ad*).
  In-scene ads are excluded for the same reason from the other side:
  a product or sign placed inside the scene itself (virtual product
  placement) is part of the video frames, not something the Player
  renders over them. They are not candidates for a later phase and are not raised as gaps
  in the specification: no requirement, use case or layout value
  covers them, and none is to be added.
- **OOS-10. Placeholders in beacon URLs that the Player substitutes.**
  A tracking URL in VAST, or any other decision format, can carry
  macros that the party firing it replaces. This specification defines none, for the beacons of any
  carrier. A callback of the base specification asks the client *"to
  issue an HTTP GET request to a given URL and ignore the HTTP
  response"* (§5.10.4.5.1), and giving that
  URL a substitution step would change the semantics of a base
  construct (R1.3). The resolution is per session, so what the ADS
  needs in a beacon URL is known when the resolution document is built,
  and the APS writes the complete URL. A beacon of a carrier this
  specification defines follows the same rule, so that every beacon is
  fired the same way.
- **OOS-12. Codec support as a capability axis.** Which video codecs
  the device can decode (AV1, VP9 and others) is not one of the
  parameters of R29.1, and no device class depends on it. It is out of
  scope for now, and is to be reviewed with the working group.
- **OOS-13. Retry policy for the resolution request.** How many times a
  Player retries a failed resolution request, and with what backoff, is
  an implementation choice. This specification defines the interface,
  and what follows a failed attempt is R20.1's.

## Deliberately open

A question this specification has decided **not** to answer yet is
recorded here, against the unit it concerns. An entry says the silence
was chosen; the absence of an entry says nothing was chosen, and those
are the two states a reader must be able to tell apart. A construct
absent from a specification says nothing about whether anyone
considered it — which is why an OOS item above states its exclusion,
and why an open question states its openness instead of being left to
look like an oversight.

The difference from Out of Scope is what happens next. An OOS item is
closed: the specification will not address it. An entry here is open:
the specification will address it, and has not yet.

| Unit | Why it is open | Recorded in |
|------|----------------|-------------|
| R1.1, R1.2 — an SGAI event stream under the base Advanced Linear profile | The base names only its own schemes in that profile's restricted set of events (§8.13.2.2), and its own Advanced Linear example carries a scheme the list does not name. Whether the list is exhaustive, and so whether a Period carrying an SGAI stream conforms, is for the base specification's editors. Decided by MPEG. | ADR 0021 |
| R30 — the empty resolution document under the base List profile | The base admits a zero-duration Period with no Adaptation Set, and also requires a Representation in each Period for profile conformance (§8.1). Whether a document with no candidates is a conforming Media Presentation under that profile is for the base specification's editors. Decided by MPEG. | ADR 0021 |
| R1.7 — an insertion re-executed when it ends | MPEG-DASH 6th edition §5.16.2.2.5 step 1a resets the event queue when an insertion ends, and the reset re-adds every event still active at the return point; its informative Annex A.14.5 does not. Which of the two the edition means is for the base specification's editors; R1.7 states the reading this specification takes until they say. Decided by MPEG. | ADR 0092 |
| The `urn:svta:` scheme URIs of [`06-naming-and-namespaces.md`](06-naming-and-namespaces.md) | `svta` is not a registered formal URN namespace identifier; the base asks only for URN or URL syntax in a scheme identifier (§5.10.2.2, Table 43). Registering it, or moving to a URL under an SVTA domain, is SVTA's decision. Decided by SVTA. | ADR 0021 |

Adding a row is a decision about one question, taken by the owner of the
specification, and the row carries where that decision is written down —
an ADR under `.project/decisions/`, or the working-group record that
took it. The four rows above are the only questions this edition
leaves open: each depends on a body other than this project. Every
other question the specification raised has its answer in the
requirements.

The remainder of the proposal — Anatomy of the Overlay Resolution
Document, Ad Tracking, Client Execution Flow, Example
Implementation — should be read against these requirements.
Where a design choice satisfies several Rs in tension, the trade-off
is made explicit in the corresponding section.

## Retired identifiers

These identifiers were merged into another criterion or withdrawn, and are
not reused. Each row says where its content is now.

| Identifier | Content now in |
|---|---|
| R3.3 | R5.6 (a) |
| R4.3 | R4.1 and R4.6 |
| R5.2 | R5.1 and R5.6 |
| R5.5 | R5.1 |
| R5.7 | R5.3 |
| R6.2 | R13.1 |
| R6.6 | R13.1 |
| R7.2 | R5.3 and R7.1 |
| R7.3 | R4.2 |
| R7.4 | R7.1 |
| R7.5 | R4.5 |
| R13.2 | R13.1 |
| R13.7 | R13.9 |
| R14.1 | R7.1 |
| R14.2 | R4.2 |
| R16.2 | R13.3 |
| R17.3 | R17.2 and R40.9 |
| R19.2 | R19.1 |
| R19.4 | R19.3 |
| R26.2 | R26.1 |
| R27.2 | R27.1 |
| R29.6 | R3.1 |
| R29.8 | R29.2 |
| R29.9 | R29.1 |
| R32.3 | R16.1 |
| R34.2 | R34.1 |
| R34.5 | R34.1 and R34.3 |
| R34.7 | R34.6 |
| R34.8 | R34.9 |
| R35.3 | R35.2 |
| R35.6 | R13.3 and R35.4 |
| R36.2 | R36.1 |
| R36.3 | R36.1 |
| R36.6 | R36.5 |
| R38.3 | R29.1 |
| R38.5 | R5.6 |
| R41.1 | R41.3 |
