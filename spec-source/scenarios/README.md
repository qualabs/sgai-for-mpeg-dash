# Scenario vectors

One file per use case of `context/04-use-cases.md`: `UC-NN.yaml`, valid
against `schema.json` (ADR 0064). A vector states what a Player of each
device class is observed to do on that use case's documents: what it
requests, what it selects, what is on screen and when, which beacons fire.
The executor is the reference Player (`reference-player/`) on the Player
harness of `bin/players/`, run by `bin/check-dash-conformance.py
--behaviour`, which is opt-in (ADR 0087); `check-scenarios.py` runs no
Player.

`UC-01.yaml` (linear, Annex A) and `UC-03.yaml` (non-linear, with a variant,
missing carriers and a disagreement, Annex C) are the worked examples. Copy
the shape of the closer one.

```bash
python3 bin/check-scenarios.py                    # the whole check (exit 0/1/2/64, --json)
python3 bin/check-scenarios.py section UC-NN      # the UC's text, with its uc_sha256 on line 1
```

## Where each value comes from

| Field | Read from |
|---|---|
| `uc`, `uc_sha256` | `check-scenarios.py section UC-NN`, line 1. Never by hand |
| expected behaviour (`selection`, what `presentation` shows, `summary`) | `context/04`, the UC's `#### Dk` sub-sections, or its Coverage-table row and prose when it has none |
| documents, ids, URLs, times | the annex that walks the UC: its fixtures in `../examples/<annex>/` and its walk-through / timing sections (`bin/spec-section.py get C.6 C.7`) |
| `player_capabilities` | R3.1 of `context/03` for the first three axes (the check enforces the row); `sgai-custom-layout` and `sgai-ad-audio` as the UC needs (`0` when it says nothing); `session` when the UC says what the device admits in this session below its class (UC-19: protected content on one decoder) |
| `sends_capabilities` | what the annex's request fixture sends; `[]` when it declares nothing; one list per class (`{D1: [...], D3: [...], D4: []}`) when the classes send different names (Annex M.3) |

The annexes match the use cases by title: A UC-01, B UC-02, C UC-03, D UC-04,
E UC-05, F UC-06, G UC-07, H UC-08, I UC-09, J UC-10, K UC-11, L UC-12, M UC-13,
N UC-14, O UC-15, P UC-16, Q UC-17. UC-18 to UC-22 have no annex: write their
documents as new fixtures in `fixtures/UC-NN/`, each with its `class` in the
vector (the classes of `../examples/index.yaml`), and the check runs levels 1
and 2 on them as on the examples. Do not add them to `../examples/`.

Which classes need an outcome is decided by the check, from `context/04`:
the UC's `#### D1`..`#### D5` headings plus every non-"—" cell of its
Coverage row; `legacy` when the section has a `**Legacy Player**` entry. An
outcome for a class the UC does not state is a finding.

## The fields

- **Times** are integers in `1/timescale` s on the **session clock**: how
  far the session has got since playback started, measured by what is
  presented. Playback starts at the first frame presented: the primary
  content's, or what the Player presents in its place (UC-01's pre-roll).
  What happens before that frame (the requests of start-up) is at 0, so a
  vector never measures how long a Player takes to start. From that frame
  the clock advances with the media time of what is on screen, divided by
  its playback rate: the primary content's while it plays, a linear ad's
  while it has taken over the screen. It advances with wall-clock time while
  the viewer has paused (a pause has no media time) and while what is shown
  has none (an image or HTML ad in place of the content, the content held
  by the Player with no other presentation starting). It stands still in a
  transition: while the viewer has not paused, one presentation has ended
  and the next has not shown its first frame, and what is on screen is
  nothing in place of the content or the primary content's last frame held
  (not advancing) while the Player starts the next presentation (its video
  is on the page, with no frame yet); up to 1000 ms per transition, and
  runs on wall-clock time past that bound, so the time a Player takes to
  switch is not presented time, as its start-up is not, and a Player that
  switches for longer is still late. The clock cannot know what follows: a
  presentation put on the page and dropped before its first frame was a
  transition all the same. A stall stands it
  still, and a seek's jump is not an advance. So a Player on a slow machine is judged by what it presented and
  when in that presentation, not by how late the machine ran; a Player that
  shows something at the wrong point of the presentation is still late on
  this clock. With nothing paused and everything at 1x it is wall-clock time.
  Not the main presentation's timeline, which stands still during a linear
  insertion and a pause; each `primary` element carries `from`, the main
  presentation time it shows at the segment's start, so that timeline can
  be read back. A viewer action's `at` is on this clock too: an executor
  makes it at the first rendered frame at or past `at`, and a boundary
  written at that `at` is measured from when the action was made (an
  executor's lateness is not the Player's). Where the source gives a window
  instead of an instant (a request "from 270 s", a fetch "before it plays",
  an abort whose instant is the Player's), write `{from, to}`; that holds
  for a presentation boundary too (the `end` of one segment and the `start`
  of the next, the same window, and a `primary` whose `from` there is the
  same window when it plays across). `tolerance` is how far an executor may
  observe an exact time from the written one; a request, a beacon, a click,
  a destination or a segment (for its start and its `from`) may carry its
  own `tolerance`, which replaces the vector's for that item alone. A
  `primary` may carry one too, for its `from` alone: when a criterion bounds
  a boundary tighter than the instrument can place the content (R16.1's one
  frame at a resume, while a resumed `<video>` reports a time some tens of
  ms past where it paused), the segment's `tolerance` holds the boundary
  and the primary's holds the position.
- **`play_from`, `observe_until`**: where playback starts in the main
  presentation, and when observation ends. For a live entry (`type="dynamic"`)
  `play_from` is where a viewer at the live edge starts, and the channel's
  wall clock follows what is presented: channel time `t` is presented at
  `availabilityStartTime` + `t`, shifted only by the Player's live delay.
  So the executor sets the Player's UTC clock, at load, to
  `availabilityStartTime` + `play_from` + that delay (a Player joins that far
  behind the edge; for dash.js, 4 segments unless the MPD suggests one),
  and from then on it runs as a clock. A window another live timeline
  places at a wall time is therefore where the vector puts it. Only a
  viewer faster than real time (a `rate` above 1) gets more: what it plays
  past the edge during the observation, because a Player requests no
  segment its clock says is not yet available. End a little after the last
  thing the UC is about, not at the end of the content.
- **`fixtures`**: every document the Player is given or fetches, as paths
  under `spec-source/` (a vector kept outside it, such as the reference's
  own regression tests, may also name a path relative to its own file); `url` is where the harness serves it, copied from
  the document that points to it. Media (segments, images, HTML) are not
  fixtures and their requests are not recorded; the chosen option says which
  was used. `entry` is the main MPD. `expect_red: [rule ids]` marks a
  fixture deliberately non-conformant (a test of what a Player does with a
  defective document): the check then requires that exactly those rules of
  levels 1 and 2 fail on it. `real_segment_duration` (timescale units) marks
  an MPD whose **media** is defective on purpose while the document stays
  conformant (R4.5's third-party encode: segments of 2.2 s declared as 2 s):
  the harness generates its segments that long, segment n the n-th of them
  with its media time where the encoder put it, so the drift grows segment
  by segment. The vector then says why in `defective_media`; one goes with
  the other, the fixture must be green (no `expect_red`), and its declared
  SegmentTemplate@duration must differ from the real one. The real duration
  must be a whole number of frames of the test content (10 fps).
- **`requests`**: the document requests, in order: `url` as the pointing
  document writes it, `query` the parameters the Player adds,
  `answered_by` the fixture served, `matches` the `.http` fixture this
  request equals when the annex has one. `query` is exact unless
  `extra_query_pattern` (a regular expression over a whole parameter name)
  admits further parameters, as R29.4's vendor-prefixed ones. An outcome
  whose requests the source does not bind writes `requests: []` and
  `requests_not_compared: <why>`; the executor then reports the field
  NOT_APPLICABLE.
- **`selection`**: per opportunity (the main MPD's `Event@id`), `presented`
  (each candidate and option the Player presents, in order, with its
  layout), `declined` (it had the document and presented nothing), or
  `ignored` (a legacy Player that does not recognise the event).
  Candidates and options by `id` when the document has one, else by
  `index`, 1-based document order. `option: null` for a linear candidate.
  An inherited linear event executed by an alternative MPD that is not a
  List MPD (a slate, a replacement that need not be an ad) is presented as
  `{document: <its fixture>, layout: linear}`, with no candidate: the spec
  cannot tell whether an alternative is an ad (`context/03` R40, ADR 0097).
  A List MPD's Linked Periods stay candidates.
  An opportunity MAY add `scheme` and `value` (its EventStream's
  `@schemeIdUri` and `@value`); one document with two Events of the same
  `@id` in different EventStreams needs them to tell the two apart.
- **`presentation`**: segments that tile `[0, observe_until]` in order, no
  gap, no overlap; each says the `layout` (an R12.2 token, `none` for the
  primary alone) and what `shows`. `region` and `note` are free text for a
  person; the executor compares `layout` and the elements. An `ad` names
  its `candidate` and `option`; a `background` may omit them, and then any
  one background surface matches it. An `alternative` names only its
  `document`, the alternative MPD it shows (the same one `selection`
  names); the Player marks it `data-sgai-element="alternative"`. Which
  element a linear event's surface is: `alternative` for an alternative MPD
  that is not a List MPD, `ad` for a List MPD's candidate. Vectors that
  write neither keep meaning what they meant. The check holds both ways
  (S-REF): an `alternative` must name an MPD that is not a List MPD, and an
  `ad` shown or a `presented` candidate must not be in one. A List MPD is a
  fixture of class `list-mpd` or whose `MPD@type` is `list`; any other MPD
  is an alternative MPD.
- **`beacons`**: every beacon fired, with its time, its fixture and `@id`,
  `candidate` when the `@id` is scoped by the candidate, and its `url`
  (checked against the event's text).
- **`clicks`** and **`destinations`** (together, or neither): what an
  `activate` makes happen on a candidate's `svta:ClickThrough`. `clicks`
  lists each click-tracking URL fired (`url`, one of its `@trackingUris`),
  `destinations` each time its `@uri` is made available, opened (a request
  to it) or shown on screen. With them, click-tracking URLs are judged there
  and not as beacons; `[]` says nothing of the kind happens.
- **`strength: should`** on a request, a selection entry, a presentation
  segment, a beacon, a click, a destination or a geometry instant: the item
  states what a criterion of SHOULD strength asks for (R1.9, ADR 0096). A
  field whose deviations all belong to marked items is `SHOULD_NOT_MET`,
  counted apart and not a FAIL (a run with only PASS and SHOULD_NOT_MET
  exits 0); one deviation in an unmarked item makes it FAIL. On a
  presentation segment it covers the segment's timing: its two boundaries
  (its start, and its end, which is the next segment's start) and what is on
  screen while one of them is not observed where written; what the segment
  shows once its start is observed stays MUST. Absent, the item is MUST.
- **`actions`** and **`variants`**: viewer actions (`pause`, `resume`,
  `seek` with `to`, `dismiss`, `activate`, `rate` with `rate`). The main run
  is `outcomes` with `actions`. A second run the UC or its annex states
  (a dismissal, a seek) is a variant with its own actions and outcomes for
  the classes where it applies.

## What the UC needs and the spec cannot carry: `missing_carrier`

When the UC requires something for which the specification defines no
syntax yet (the v13 list: audio R41, beacons of occurrence R42, R23.2, R44,
R47, R48), add an entry with the requirement, what is
missing, and the classes (and the `variant`, if it is one). **Do not invent
syntax** and do not write an outcome for it: no beacon without an `@id` in a
fixture, no attribute the fixtures do not have. Record what is observable
without it (UC-03 records `audio: primary` and the beacons that stop on a
dismissal, and marks the dismissal beacon as missing).

## When the annex and context/04 disagree: `disagreements`

Record it: what `context/04` says (quoted, with the sub-section), what the
annex says (quoted, with its section), and which one the outcomes follow.
**Do not resolve it**, in the vector or anywhere else: the disagreement is
the finding, and resolving it is a `context/` or spec change for the project
lead. Follow the annex in the outcomes when it is the one with concrete
documents, and say so. A difference that is not observable in the outcome
(UC-01's pre-buffer) is recorded the same way.

## Checking it

`check-scenarios.py` exits 1 while UCs lack vectors; the findings that name
your UC must be none. Run `python3 bin/test_check_scenarios.py` if you touch
the check. `--help` lists every check and what a green does not say.
