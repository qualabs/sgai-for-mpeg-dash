# T-02, family 1 (linear) — a test per decision, seen failing

**Conclusion.** N-4, N-5, N-6, N-7, N-9, N-10 and N-11 each have the test or
vector that judges them. Every new or changed test passes on the reference
where the reference already complies, and was seen failing on a mutant that
violates the reading; where the reference does not comply yet (the
`alternative` marking, the live alignment), it fails today and passes on a
stand-in for T-03. `check-behaviour.py` and `check-scenarios.py`: no finding
names an id of this family.

Runs: `run.sh NAME [--reference DIR] SELECTOR`, one at a time,
`--concurrency 1`, summaries in `logs/NAME.txt` (with `uptime`), full logs in
`logs/NAME/behaviour.log`. Mutants: `mutate.py OUT NAME`, a copy of
`reference-player/src/` with exact-string replacements; the real reference
was not edited.

## Per test

| item | test | current reference | mutant | mutant's verdict |
|---|---|---|---|---|
| N-4 | `behaviour/R4.5-1.yaml` | 4 PASS | `R4.5-ended` | 3 FAIL (selection, presentation, beacons) |
| N-4 | `behaviour/R4.5-2.yaml` | 4 PASS | `R4.5-ended` | 2 FAIL (selection, presentation) |
| N-4 | `scenarios/UC-23.yaml` (D1–D5, legacy) | 24 PASS | `R4.5-ended` | 23 FAIL, 1 PASS |
| N-5 | `behaviour/R1.7-1.yaml` | 4 PASS | `R1.7-reset` (T-05 M21) | 4 FAIL |
| N-6 | `behaviour/R1.8-1.yaml` | 4 PASS | `R1.8-strict` | 1 FAIL (beacons) |
| N-7 | `behaviour/R4.12-1.yaml` | 4 PASS | `R4.12-M1` (T-08 M1) | 1 FAIL (beacons) |
| N-9 | `behaviour/R1.9-1.yaml` | 2 FAIL, 1 SHOULD_NOT_MET | `alt` / `alt-aligned` | 2 SHOULD_NOT_MET, exit 0 / 4 PASS |
| N-9, N-10 | `scenarios/UC-14.yaml` | 12 FAIL, 3 SHOULD_NOT_MET | `alt` / `alt-aligned` | 6 SHOULD_NOT_MET, 0 FAIL / 3 SHOULD_NOT_MET (complete) |
| N-10 | `behaviour/R40.6.yaml` | 4 FAIL (D1, D4: selection, presentation) | `alt` | 8 PASS |
| N-11 | `scenarios/UC-07.yaml` (legacy only) | 8 PASS | — | — |

The mutants:

- `R4.5-ended`: `useAppendWindow: false` on every dash.js player of the
  reference, a linear Part ends only on its `<video>`'s `ended`, and a
  non-linear video option is shown until its `ended`.
- `R1.7-reset`: `this.resetQueue('terminate')` at the termination (§5.16.2.2.5
  step 1a read literally; phase 11 T-05 M21).
- `R1.8-strict`: `fireCallbacks` skips an event with `cb.at >= part.duration`
  (only strictly before the Period's end).
- `R4.12-M1`: the end-of-ad tolerance `Math.max(EPS, alt.lag)` removed
  (phase 11 T-08 M1).
- `alt`: a linear surface whose document is not a List MPD is marked
  `data-sgai-element="alternative"` (T-03's marking), with today's live start
  (edge minus one segment).
- `alt-aligned`: `alt`, plus a live alternative started at its live edge minus
  the primary's `getTargetLiveDelay()` (a stand-in for T-03's R1.9).

### N-4 — R4.5-1, R4.5-2, UC-23

```
$ python3 bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir …/logs/R4.5-current --only R4.5
8 PASS
$ … --log-dir …/logs/R4.5-mutant --reference …/mut/R4.5-ended --only R4.5
3 PASS, 5 FAIL
FAIL R4.5-1 D1 presentation | expected: presentation[2] expected a change at 7000 to linear [ad …linear-list.mpd:ad-2 option null] | observed: none observed within 250 (on screen: linear [ad …linear-list.mpd:ad-1 option null] from 2010); …
FAIL R4.5-1 D1 beacons | expected: beacons[2] https://t.example.com/r4-5-1/ad2-imp (@id 11) expected at 7000 | observed: observed at never; …
FAIL R4.5-2 D1 presentation | … observed: … 2008..8121 overlay-lower-third [primary, ad …overlay.xml:#1 option #1] from 2012; 8121..10000 none [primary] from 8125]
$ … --log-dir …/logs/UC-23-current --only UC-23
24 PASS
$ … --log-dir …/logs/UC-23-mutant --reference …/mut/R4.5-ended --only UC-23
1 PASS, 23 FAIL
```

What the mutant did: the overlay video ran to 8.1 s (6.1 s of media for 5 s
declared), as described. The linear Part did not: with the append window off,
ad1's `<video>` stalled at 4.5 s of media and never reached `ended`
(`moduleLog`/samples of `--save-raw`: `currentTime` 4.500 from session 7.9 s
to the end), so ad1 stayed on screen and ad2 never came. The test fails on
the mutant for showing ad1 past its declared end, not on the ~8.6 s DESIGN
predicted. In UC-23 the same stall keeps A on screen to the end, so the
overlay arm of UC-23 was not reached on the mutant; R4.5-2 is the test seen
failing on the overlay's surplus.

UC-23's first run gave 6 FAIL (B's beacons never): the fixture gave B the
callback @id 1 and 2 of A, and §5.10.2.4 ignores the same scheme/value/@id
within one presentation (`logs/UC-23-first-run-fixture-ids.txt`). B now has
11 and 12, as R4.2-2's ad2.

Header of R4.5-1/-2 and UC-23: on a dash.js-based Player they cannot fail,
because dash.js sets `appendWindowEnd = sInfo.start + sInfo.duration`
(`dash.all.debug.js:37381–37384`, under `useAppendWindow`, `:37371`).
R4.5 left `behaviour/index.yaml`.

### N-5 — R1.7-1

```
$ … --log-dir …/logs/R1.7-R1.8-R4.12-current --only R1.7,R1.8,R4.12
12 PASS
$ … --log-dir …/logs/R1.7-mutant-R1.7-reset --reference …/mut/R1.7-reset --only R1.7
0 PASS, 4 FAIL
FAIL R1.7-1 D1 requests | … observed: unexpected request https://aps.example.com/b/r1-7-1/break at 19977 …
FAIL R1.7-1 D1 presentation | expected: presentation[2] expected a change at 20000 to none [primary from 100000] | observed: none observed within 250 (on screen: linear [ad …list.mpd:ad-1 option null] from 4996); …
FAIL R1.7-1 D1 beacons | … unexpected beacon https://t.example.com/r1-7-1/imp at 20058; unexpected beacon https://t.example.com/r1-7-1/complete at 35029; …
```

**E2** (`reference-player/test/edges/E2-insert-reexecuted-after-seek.yaml`)
was left as it is: `reference-player/` is not in this task's ownership. R1.7-1
covers both halves of E2 (no re-execution at RT = PRTA inside the interval;
re-execution after a seek before it), so E2 is now redundant; removing it is
for whoever owns the edge vectors.

### N-6 — R1.8-1

```
$ … --log-dir …/logs/R1.8-mutant-R1.8-strict --reference …/mut/R1.8-strict --only R1.8
3 PASS, 1 FAIL
FAIL R1.8-1 D1 beacons | expected: beacons[1] https://t.example.com/r1-8-1/complete (@id 2) expected at 17000 | observed: observed at never
```

### N-7 — R4.12-1

```
$ … --log-dir …/logs/R4.12-mutant-R4.12-M1 --reference …/mut/R4.12-M1 --only R4.12
3 PASS, 1 FAIL
FAIL R4.12-1 D1 beacons | expected: beacons[1] https://t.example.com/r4-12-1/complete (@id 2) expected at 10000 | observed: observed at never
```

### N-9 — R1.9-1 and UC-14's `strength: should`

R1.9 is in `check-behaviour.py`'s population (it was `B-COVER R1.9`), and it
can be exercised, so it got a test, not an `index.yaml` entry. R1.9-1: a live
channel replaced at 45:00 by a live alternative whose overlay window marks
its 80–90 s; entered with the primary's delay the image is at session
80–90 s. The image segment and both beacons are `should`.

```
$ … --log-dir …/logs/R1.9-current --only R1.9
1 PASS, 2 FAIL, 1 SHOULD_NOT_MET
FAIL R1.9-1 D1 selection | expected: … expected linear alternative behaviour/fixtures/R1.9/alt.mpd | observed: observed linear [ad behaviour/fixtures/R1.9/alt.mpd:alt option null]
SHOULD_NOT_MET R1.9-1 D1 beacons | expected: beacons[0] https://t.example.com/r1-9/imp (@id 1) expected at 80000 | observed: observed at 73883; …
$ … --log-dir …/logs/R1.9-mutant-alt --reference …/mut/alt --only R1.9
2 PASS, 2 SHOULD_NOT_MET
exit 0
$ … --log-dir …/logs/R1.9-mutant-alt-aligned --reference …/mut/alt-aligned --only R1.9
4 PASS
```

The first version put the window at 70–80 s: the image shown 6 s early
(63 953) was nearer the replacement's boundary (60 000, MUST) than its own,
and the comparator, which gives a stray change to the nearest boundary, made
the presentation FAIL instead of SHOULD_NOT_MET (`logs/N10-mutant-alt.txt`,
R1.9-1 row). Moved to 80–90 s.

UC-14: marked `should` are the slate-alone segment after the overlay (its
start is the overlay's end) and the `complete` beacon; the overlay's start,
at the slate's first frame, stays MUST (marking it would also make the
channel→slate switch SHOULD).

```
$ … --log-dir …/logs/N10-mutant-alt --reference …/mut/alt --only UC-14,R40.6,R1.9
28 PASS, 1 FAIL, 7 SHOULD_NOT_MET        (the FAIL: R1.9-1's first version, above)
SHOULD_NOT_MET UC-14 D1 presentation | expected: observed a change at 73855 from overlay-lower-third [alternative …N.4-1.mpd, ad …N.3-2.xml:#1 option #1] to linear [alternative …N.4-1.mpd] …
SHOULD_NOT_MET UC-14 D1 beacons | expected: beacons[1] https://t.example.com/complete?cr=1401 (@id 2) expected at 80000 | observed: observed at never
(the same for D3 and D4)
$ … --log-dir …/logs/N9-mutant-alt-aligned --reference …/mut/alt-aligned --only UC-14,R1.9
25 PASS, 3 SHOULD_NOT_MET
SHOULD_NOT_MET UC-14 D1 beacons | expected: beacons[1] https://t.example.com/complete?cr=1401 (@id 2) expected at 80000 | observed: observed at never
(the same for D3 and D4)
```

On the aligned stand-in UC-14's presentation passes (the overlay 60–80 s) but
its `complete` still does not fire. Not looked into: a window that opens at
the alternative's first frame and a candidate as long as the window; it is
for T-03 (the `alt-aligned` mutant is only a stand-in).

### N-10 — UC-14, R40.6

The slate (N.4-1) and `alt.mpd` are written `element: alternative` with their
document, and in `selection` as `{document, layout: linear}` for the main
MPD's event; the alternative alone is `layout: linear`. List MPD candidates
stay `ad` (the lead's narrow reading).

```
$ … --log-dir …/logs/N10-current --only UC-14,R40.6,R1.9,UC-07
22 PASS, 18 FAIL, 4 SHOULD_NOT_MET
FAIL UC-14 D2 presentation | expected: presentation[1] 60000..90000 expected linear [alternative examples/annex-n/N.4-1.mpd] | observed: observed linear [ad examples/annex-n/N.4-1.mpd:slate option null] from 60189 to 90000 …
FAIL R40.6 D1 selection | expected: … expected linear alternative behaviour/fixtures/R40.6/alt.mpd | observed: observed linear [ad behaviour/fixtures/R40.6/alt.mpd:main option null]
```

With `alt`, UC-14 D2, D5, legacy and R40.6 D1, D4 are all PASS
(`logs/N10-mutant-alt/behaviour.log`).

### N-11 — UC-07

Only `legacy` (and its `[pause-requests-nothing]` variant); the D1–D5 rows of
`player_capabilities` and outcomes are gone, `uc_sha256` refreshed. 8 PASS on
the current reference (`logs/N10-current/behaviour.log`). The removed jobs
are not "seen failing": they stop existing.

## Cross-check against the criterion text (one case per test)

- R4.5-1: "The next candidate, or the primary content, starts at that point"
  → ad2's start and `imp` at 7000 = 2000 + ad1's declared 5000.
- R4.5-2: "MUST NOT present the media past it" → the overlay leaves at 7000,
  2000 + 5000 declared, not 2000 + 6600 of media.
- UC-23: "At 15 s A ends (R4.5) … B starts at 15 s" → B at session
  5000 + 15000 = 20000.
- R1.7-1: "resuming inside the same event's active interval is not entering
  it" → after the ad, primary from 100000 (RT = PRTA inside 100–130 s) with no
  second ad until the seek.
- R1.8-1: "an on-start event whose presentation time equals the end of its
  Period is dispatched when the presentation reaches that end" → `complete`
  at 15000 of a PT15S Period, at 2000 + 15000.
- R4.12-1: "it MUST NOT shorten the ad … its complete beacon never fires" →
  `complete` at 8000 of the 8 s ad expected at 10000.
- R1.9-1: "live edge minus the same delay at which it was playing the primary
  content" → channel 45:00 shown at wall 19:45:00 + d; alternative NOW = 60 s
  + d; minus d = 60 s; window at 80 s → session 60000 + 20000.
- R40.6: "presented over its content" → the image over `alternative alt.mpd`
  at 4000–8000 (alt.mpd 2–6 s).

## Checks

`check-behaviour.py` before: `B-HASH R4.5`, `B-COVER R1.7`, `R1.8`, `R1.9`,
`R4.12` (5 of this family). After (`logs/check-behaviour-after.txt`): none;
the 8 left are family 2's (R13.3-4, R36.1-1..3, R6.5-1, R6.5-3 hashes; R16.3,
R36.8 uncovered).

`check-scenarios.py` before: `S-HASH UC-07`, 5 × `S-COVER UC-07 D1..D5`,
`S-COVER UC-23 no vector` (7). After (`logs/check-scenarios-after.txt`):
none; the 7 left are UC-05, UC-06, UC-21, UC-22 hashes and the R13.7
`missing_carrier` of UC-06, UC-21, UC-22 (N-3/N-12, family 2).

`bin/test_check_behaviour.py`: 3 failures, none about these files
(`test_tree`/`test_json` expect exit 1 and get 2 because of family 2's stale
hashes; `test_catalogue` hard-codes a population of 76, now 82 after T-01).
`bin/test_check_scenarios.py`: 31 failures (T-06 left 32), all on the real
tree's other findings; none names UC-07, UC-14 or UC-23 except
`test_uc07_aps_removed`, which fails on "nothing else" because of the other
UCs' findings.

## Not verified

- R4.5-1 and UC-23 on a mutant that plays the surplus and then moves on: the
  mutant stalled instead (above).
- UC-14 on a reference that aligns *and* fires the window's `complete` (only
  the stand-in, which does not fire it).
- Two runs of the same job: each verdict above is from one run.
