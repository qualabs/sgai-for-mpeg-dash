# Behaviour tests

One or more files per criterion of `context/03` that the level-2 catalogue
sends to level 3: `R<n>.<m>.yaml`, or `R<n>.<m>-<k>.yaml` when a criterion
needs several. Each is a vector with the schema of the UC vectors,
`../scenarios/schema.json` (ADR 0077), and is read like one: everything in
`../scenarios/README.md` ("Where each value comes from" for documents and
times, "The fields") holds here. This file says only what differs.

```bash
python3 bin/check-behaviour.py                  # the whole check (exit 0/1/2/64, --json)
python3 bin/check-behaviour.py uncovered        # the criteria with neither a test nor an entry
python3 bin/check-behaviour.py criterion R4.9   # its criterion_sha256 on line 1, then the text it is taken over
```

The population is not written anywhere: the check reads it from the
catalogue every run (`--help` gives the rule). A criterion of it has tests,
or an entry in `index.yaml` with its `NOT_VERIFIABLE` reason, never both.

## What differs from a UC vector

- **`criterion`, `criterion_sha256`** in place of `uc`, `uc_sha256`; the hash
  from `check-behaviour.py criterion`, never by hand. No `missing_carrier`
  and no `disagreements`: a criterion whose carrier is missing goes to
  `index.yaml` (ADR 0084), and a gap in the specification is a finding, not
  a test.
- **Written from the criterion's text**, not from a UC: what is loaded, what
  the viewer does and what is expected all serve to decide that criterion.
  Say in `summary` which sentence of it the outcome decides. Outcomes only
  for the classes where the criterion says something; any class may appear.
- **Fixtures**: those of `../examples/` when one fits, else new ones in
  `fixtures/R<n>.<m>/`, each with its `class` (the classes of
  `../examples/index.yaml`), green on levels 1 and 2 like any fixture.
- **`aps`**: how the test APS answers. One entry per URL (and `nth` to pick
  one request of several): `status` with an optional `document` (absent: an
  empty body) and `delay`, or `no_response: true`. Any URL can be named: a
  resolution request, a document, a media segment, a creative (R1.4 fails
  an ad's segments, R5.9 an option's image). A URL no entry names is
  answered at once with `200` and the request's `answered_by`; a request
  answered without a document has no `answered_by`.
- **`actions`**: as in a UC vector (`pause`, `resume`, `seek` with `to`,
  `rate` with `rate`, `dismiss`, `activate` for a click on the ad), at
  session times.
- **What the schema has for a criterion's edges** (`../scenarios/README.md`,
  "The fields", says how each is written): `expect_red` for a fixture that
  is defective on purpose (R4.10's window without `@durationCap`);
  `requests_not_compared` when the criterion binds what is presented and not
  what is requested (R4.10); `clicks` and `destinations` for a ClickThrough
  (R28.1, R28.2); a `{from, to}` presentation boundary when the instant is
  the Player's (R1.4's abort); an item's own `tolerance` when the criterion
  bounds one boundary and not the others (R16.1's one frame);
  `extra_query_pattern` for parameters the Player may add (R29.4);
  `real_segment_duration` with the vector's `defective_media` for media
  longer than its conformant document declares (R4.5); `strength: should`
  on the items a SHOULD criterion decides, judged `SHOULD_NOT_MET` and not
  FAIL (R1.9); `element: alternative` with its `document` for an alternative
  MPD that is not a List MPD (R40.6); `sends_capabilities` per class and a
  class's `session` capabilities when the criterion needs them.
- **`geometry`** (per outcome): at an instant `at`, the expected `primary`
  and `ad` rectangles, `{x, y, width, height}` in percent of the Player's
  viewport, origin top-left, with a `tolerance` in percentage points per
  edge. At that instant the outcome's `presentation` must show what the
  rectangle places.

## Checking it

`check-behaviour.py` exits 1 while criteria are uncovered; the findings that
name your test must be none, and a stale hash (exit 2) means re-reading the
criterion before copying its new hash. Run `python3 bin/test_check_behaviour.py`
if you touch the check. The check runs no Player: the tests run on the
reference Player with `bin/check-dash-conformance.py --behaviour --only
R<n>.<m>`, opt-in (ADR 0087).
