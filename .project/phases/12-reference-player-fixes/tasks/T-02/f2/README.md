# T-02, family 2 (non-linear) — a test per decision, seen failing

Runs: `run.sh NAME [--reference DIR] SELECTOR`, one at a time,
`--concurrency 1`, summaries in `logs/NAME.txt` (with `uptime`), full logs in
`logs/NAME/behaviour.log`. Mutants and stand-ins: `mutate.py OUT NAME`, a copy
of `reference-player/src/` with exact-string replacements (each must match
once); the real reference was not edited. Every mutant's diff against
`reference-player/src/` at the time of the runs is only its replacements.

## N-1 — R12.5-1, R27.1 (commit 2260161)

The rectangles of R12.5's table, no `[inferred]`. Mutant `side`: the shares
read as the side (`L_SIDE = 60`).

```
$ … --log-dir …/logs/N1-current --only R12.5,R27.1
35 PASS
$ … --log-dir …/logs/N1-mutant-side --reference …/mut/side --only R12.5,R27.1
32 PASS, 3 FAIL
FAIL R12.5-1 D1 geometry | expected: geometry[1] at 8000 expected {'primary': {'x': 0, 'y': 0, 'width': 77.46, 'height': 77.46}, … | observed: observed primary {'x': 0, 'y': 0, 'width': 60, 'height': 60}, …
FAIL R27.1 D1 geometry | expected: geometry[0] at 4000 expected {'primary': {'x': 22.54, 'y': 0, 'width': 77.46, 'height': 77.46}, … | observed: observed primary {'x': 40, 'y': 0, 'width': 60, 'height': 60}, …
FAIL R27.1 D3 geometry | (the same)
```

Cross-check: R12.5's table (`context/03`:902–903) gives
`squeezeback-l-shape-upper-left` the rectangle `0, 0, 77.46, 77.46` and
`…-upper-right` `22.54, 0, 77.46, 77.46`; the tests expect exactly those.

## N-2 — R36.1-1..3, R36.8-1/-2, UC-08

- `behaviour/R36.1-1..3`: rewritten against "An offset of zero means the
  window may be resolved from its start, never before it. The offset bounds
  only how early a resolution may be requested": each request window now
  runs from the floor to the window's end (R36.1-1 7–12 s, R36.1-2 10–12 s,
  R36.1-3 2–19 s); hashes refreshed.
- `behaviour/R36.8-1` (the APS answers 3 s late, pause at 2.5 s: the paused
  frame alone until the image, 5–5.5 s) and `R36.8-2` (variant with no answer:
  the paused frame alone to the resume at 16 s).
- `scenarios/UC-08`: the pause request and its sub-MPD at `{0..30000}`
  (from the session's start to the pause), not at 30000. UC-08's
  restoration times (`mid` at 75000) were already corrected by T-05
  (cedf1ac).

Mutants: `early` (every window resolved as soon as known: offset ignored),
`blank` (the paused frame made transparent until an ad or the resume),
`resume-on-fail` (a pause without resolution ends the pause). Stand-in
`preload` (T-03's reading): a pause window with offset 0 pre-resolved from
its start.

```
$ … --log-dir …/logs/N2-current --only R36.1,R36.8,UC-08
50 PASS, 1 FAIL
FAIL UC-08 D1 presentation | expected: observed a change at 30364 from pause-fullscreen [primary (paused)] to pause-fullscreen [ad examples/annex-h/H.5-1.xml:#1 option #1], which the vector does not have; …
$ … --log-dir …/logs/N2-mutant-early --reference …/mut/early --only R36.1
18 PASS, 6 FAIL
FAIL R36.1-1 D1 requests | expected: requests[0] https://aps.example.com/behaviour/r36-1?w=1 expected at 7000..12000 … | observed: observed … at 0 …
(the same for R36.1-1 D4, R36.1-2 D1/D4, R36.1-3 D1/D4)
$ … --log-dir …/logs/N2-mutant-blank --reference …/mut/blank --only R36.8
5 PASS, 2 FAIL
FAIL R36.8-1 D4 presentation | expected: presentation[1] 2500..5000..5500 expected none [primary from 2500] | observed: observed none [nothing] from 2510 to 5532 …
FAIL R36.8-2 D4 presentation | expected: presentation[1] 2500..16000 expected none [primary from 2500] | observed: observed none [nothing] from 2521 to 16010 …
$ … --log-dir …/logs/N2-mutant-resume-on-fail --reference …/mut/resume-on-fail --only R36.8
6 PASS, 1 FAIL
FAIL R36.8-2 D4 presentation | expected: observed a change at 12507 from none [primary (paused)] to none [primary], which the vector does not have; …
$ … --log-dir …/logs/N2-preload --reference …/mut/preload --only R36.8,UC-08
27 PASS
$ … --log-dir …/logs/N2-preload-UC-08-old --reference …/mut/preload --vector …/UC-08-old.yaml   (UC-08 as in HEAD before this change)
15 PASS, 5 FAIL
FAIL UC-08 (UC-08-old) D1 requests | expected: requests[2] https://aps.example.com/nl/pause?t=film20 expected at 30000, … | observed: observed https://aps.example.com/nl/pause?t=film20&sgai-allowed-layouts=pause-fullscreen%20pause-partial at 0, …
(the same for D2–D5)
```

Reading: the current reference already complies with R36.1 and R36.8 (it
resolves a pause at the pause and keeps the frame). UC-08 D1 `presentation`
fails on it because the pause ad comes 364 ms after the pause (resolved at
the pause, tolerance 250); D2 passed in the same run. With the preload
stand-in UC-08 passes whole; the old vector fails on it for requiring the
request at the pause. **T-03 must make UC-08 D1 pass** (the preload of
DESIGN N-2); the same FAIL is the load-dependent one T-05 handed to T-07.

Cross-check: R36.8 "MUST keep the paused primary frame on screen until an ad
begins rendering" → `none [primary from 2500]` from the pause to the image
(R36.8-1) or to the resume (R36.8-2); "the pause continues with no ad" →
no change until the viewer's resume at 16000 (R36.8-2).

## N-3 — R13.1-2, R13.1-3, R13.3-4 (the edge), R34.6-4; R6.5-1

Already committed: R6.8 as a level-2 document rule with its negative, R6.5-3
retired, R6.5-1 rewritten (0dae565); R13.7 out of UC-06/21/22 (ac0aedb); S-REF
on `scheme`/`value` (2cd5b78). Their mutations: `logs/mutation-rules.txt`.

- `R13.1-2` (new): overlay 2–14 s, one 12 s image with callback events 1 @0,
  2 @2 s for 2 s, 3 @5 s for 3 s, 4 @6 s, 5 @10 s, 6 @12 s. Seek at 9 s
  back to 5 s (ad 3 s): 2 again at once, 3 and 4 again at 11 and 12 s, no
  new request, the same execution to 18 s.
- `R13.1-3` (new): the same fixtures, seek at 5 s forward to 9 s (ad 7 s):
  3 at once, 4 never, 5 and 6 at 8 and 10 s; no new request.
- `R13.3-4`: the note that its edge reading was the test's is gone (R13.3
  now says "up to and including that instant"); hash refreshed. It is the
  edge negative: at-trim fires, past-trim does not.
- `R34.6-4` (new): window 5–10 s, seek from inside (8 → 6 s) is not an entry
  (one request, C on to 12 s, its impression not again); variant
  `from-beyond-end` (12 → 7 s) is a new execution (second request at 12 s,
  D 12–15 s with its impression).
- Summaries of R13.1, R13.3-1..3, R34.6, R34.6-2 quote the new text;
  R13.1's and R13.3's hashes refreshed.

Mutants: `edge-strict` (events dispatched strictly before the trim),
`edge-past` (0.5 s past the trim), `doc-scope` (one @id scope per document),
`no-dedupe` (no @id dedup inside a candidate). Stand-in `inner-seek-acc`
(T-03's reading): a seek with origin and destination inside the window keeps
the execution, shifts the slot clock, requests nothing, and re-dispatches
the callback events at or after the landing point (at once those whose
@duration holds it). The first stand-in, `inner-seek`, lost the time since
its last tick when shifting, so the slot never reached 12 s at the span's
end (2 FAIL, `complete` never; `logs/N3-inner-seek.txt`); `inner-seek-acc`
brings the clock up to the seek's origin first.

```
$ … --log-dir …/logs/N3-current --only R13.1,R13.3,R34.6,R6.5
70 PASS, 14 FAIL
FAIL R13.1-2 D4 requests | … observed: unexpected request https://aps.example.com/b/r13-1-seek/w?sgai-allowed-layouts=overlay-lower-third at 9011 …
FAIL R13.1-2 D4 selection | … 1 presentation(s) more than the vector lists …
FAIL R13.1-2 D4 beacons | expected: beacons[4] …/at-2s-for-2s (@id 2) expected at 9000 (the action made at 9011) | observed: observed at 11014; beacons[5] …/at-5s-for-3s (@id 3) expected at 11000; observed at 14012; …
FAIL R13.1-3 D4 requests | … unexpected request … at 5012 …
FAIL R13.1-3 D4 selection | … 1 presentation(s) more than the vector lists …
FAIL R13.1-3 D4 beacons | expected: beacons[2] …/at-5s-for-3s (@id 3) expected at 5000 (the action made at 5010) | observed: observed at 10015; beacons[3] …/at-10s (@id 5) expected at 8000; observed at never; …
FAIL R34.6-4 D1 requests | … unexpected request https://aps.example.com/behaviour/r34-6?w=4 at 8002 (answered_by behaviour/fixtures/R34.6/second-4.xml)
FAIL R34.6-4 D1 selection | …
FAIL R34.6-4 D1 presentation | expected: presentation[2] 8000..12000 expected overlay-lower-third [primary from 6000, ad …first-4.xml:#1 option #1] | observed: … [ad …second-4.xml:#1 option #1] from 8013 to 12002 …
FAIL R34.6-4 D1 beacons | … unexpected beacon https://t.example.com/imp?cr=346d at 8010
(the same 4 for R34.6-4 D4)
$ … --log-dir …/logs/N3-mutant-edge-strict --reference …/mut/edge-strict --vector spec-source/behaviour/R13.3-4.yaml
3 PASS, 1 FAIL
FAIL R13.3-4 D4 beacons | expected: beacons[1] https://t.example.com/r13-3-4/at-trim (@id 2) expected at 6000 | observed: observed at never
$ … --log-dir …/logs/N3-mutant-edge-past --reference …/mut/edge-past --vector spec-source/behaviour/R13.3-4.yaml
3 PASS, 1 FAIL
FAIL R13.3-4 D4 beacons | … unexpected beacon https://t.example.com/r13-3-4/past-trim at 5987
$ … --log-dir …/logs/N3-mutant-doc-scope --reference …/mut/doc-scope --only R6.5
7 PASS, 1 FAIL
FAIL R6.5-1 D4 beacons | expected: beacons[3] https://t.example.com/r6-5-1/c2-imp (@id 1) expected at 6000 … | observed: observed at never
$ … --log-dir …/logs/N3-mutant-no-dedupe --reference …/mut/no-dedupe --vector spec-source/behaviour/R6.5-1.yaml
3 PASS, 1 FAIL
FAIL R6.5-1 D4 beacons | … unexpected beacon https://t.example.com/r6-5-1/c1-mid-again at 5007
$ … --log-dir …/logs/N3-inner-seek-acc --reference …/mut/inner-seek-acc --only R13.1,R34.6
60 PASS
```

In N3-current the `from-beyond-end` variant of R34.6-4 passes (8 PASS):
the current reference already re-executes on an entry from beyond the end.
**T-03 must make R13.1-2, R13.1-3 and R34.6-4 (main run, D1 and D4) pass**:
today every seek ends the execution and resolves anew (`onSeek`).

Cross-check against the base: §5.10.2.4 "A previously processed event will
be dispatched as if it was encountered for the first time in case it is
encountered due to a time-shift (seek) operation" and Annex A.13.7 on-start
"in the case of the start of playback after that moment and during the event
duration, at the earliest time within the event duration" (both read in the
primary copy) → R13.1-2's 2 at 9000 (ad 3 s ∈ [2, 4)), R13.1-3's 3 at 5000
(ad 7 s ∈ [5, 8)) and 4 never (ad 6 s, duration 0, jumped). R34.6 "A seek
whose origin and destination both lie inside the window's range is not an
entry … no new resolution is requested" → one request in R34.6-4's main run.

## N-12 — R16.3-1, R16.3-2, R16.3-3

- `R16.3-1`: primary at 2x from 1 s, pause at 3 s (film 5 s), one 20 s
  image with beacons at 0 and 2 s: the 2 s beacon at session 5 s.
- `R16.3-2`: UC-05's `repeat` variant numbers (one 30 s image, beacons 0,
  15, 30 s; pause 2 s to 72 s): beacons per pass at 2/17/32, 32/47/62, 62;
  the third pass cut at 72 s fires nothing more. (UC-05's own vector cannot
  carry the variant: commit 773a33c.)
- `R16.3-3`: two 4 s images, `dismissAfter` PT7S: B's 2 s beacon at 8 s
  (from B's render), dismissal at 9.5 s honoured (7.5 s from A's render).

Mutants: `slot-rate` (the pause slot advances at the primary's rate),
`repeat-once` (the passes are one presentation), `cut-late` (the cut pass
dispatches its remaining events at the resume), `seq-from-slot` (an ad's
beacons measured from the slot's start), `dismiss-per-ad` (the dismissal
delay restarted with each ad).

```
$ … --log-dir …/logs/N12-current --only R16.3
16 PASS
$ … --log-dir …/logs/N12-mutant-slot-rate --reference …/mut/slot-rate --vector spec-source/behaviour/R16.3-1.yaml
3 PASS, 1 FAIL
FAIL R16.3-1 D4 beacons | expected: beacons[1] https://t.example.com/r16-3-1/at-2s (@id 2) expected at 5000 (its ad observed from 3059, written 3000) | observed: observed at 4051; …
$ … --log-dir …/logs/N12-mutant-repeat-once --reference …/mut/repeat-once --vector spec-source/behaviour/R16.3-2.yaml
6 PASS, 2 FAIL
FAIL R16.3-2 D1 beacons | expected: beacons[3] https://t.example.com/r16-3-2/imp (@id 1) expected at 32000 … | observed: observed at never; beacons[4] …/mid (@id 2) expected at 47000 …; observed at never; …
(the same for D4)
$ … --log-dir …/logs/N12-mutant-cut-late --reference …/mut/cut-late --vector spec-source/behaviour/R16.3-2.yaml
6 PASS, 2 FAIL
FAIL R16.3-2 D1 beacons | … unexpected beacon https://t.example.com/r16-3-2/mid at 72006; unexpected beacon https://t.example.com/r16-3-2/complete at 72006
(the same for D4)
$ … --log-dir …/logs/N12-mutant-seq-from-slot --reference …/mut/seq-from-slot --vector spec-source/behaviour/R16.3-3.yaml
3 PASS, 1 FAIL
FAIL R16.3-3 D4 beacons | expected: beacons[3] https://t.example.com/r16-3-3/b-at-2s (@id 2) expected at 8000 (its ad observed from 6062, written 6000) | observed: observed at 6067; …
$ … --log-dir …/logs/N12-mutant-dismiss-per-ad --reference …/mut/dismiss-per-ad --vector spec-source/behaviour/R16.3-3.yaml
3 PASS, 1 FAIL
FAIL R16.3-3 D4 presentation | expected: observed a change at 10056 from pause-fullscreen [ad …sequence.xml:#2 option #1] to none [primary (paused)], which the vector does not have; … | observed: none observed within 250 (on screen: pause-fullscreen [ad …sequence.xml:#2 option #1] from 6056); …
```

The current reference already complies: the pause slot's time is
`(now() - slot.t0) / 1000`, not scaled by the primary's rate; the
`playbackRate` scaling DESIGN N-12 points at (`accrue`, `:717`) is the
overlay/linear slot's and is skipped while a pause slot is open. Nothing for
T-03 here.

Cross-check: R16.3 "advances at the rate of the wall clock … whatever the
playback speed of the primary content" → 3000 + 2000; R32.1 `repeat` "each
pass is a new presentation of each candidate, and its beacons fire again" and
R13.3 "up to and including that instant" → passes at 2, 32, 62 s, the third
cut at 72 s after its 0 s beacon only; R16.3 "An ad's beacons are measured
from the start of its stretch; the dismissal delay, from the start of the
slot" → B's 2 s at 6000 + 2000, dismissible from 2000 + 7000.

## End state

```
$ python3 bin/check-behaviour.py
population 82 (from the level-2 catalogue): 66 with a test, 16 NOT_VERIFIABLE in index.yaml, 0 uncovered; 0 findings
exit 0
$ python3 bin/check-scenarios.py
23 vectors of 23 use cases; 0 findings; without a vector: none
exit 0
$ for t in bin/test_*.py; do uv run … python3 "$t" || echo "FAIL $t"; done
30 files, no FAIL
```

Count tests changed (e78247f): `test_check_behaviour.test_catalogue` 76 → 82
(Player 59 → 65: T-01 sent R1.7, R1.8, R4.12, R1.9 to level 3 and added
R16.3, R36.8); `test_check_scenarios.test_tree` 22 → 23 vectors (UC-23, f1).
The 23 was seen failing when set back to 22 (`AssertionError: 23 != 22`).

## What T-03 must make pass (failing on today's reference)

- `scenarios/UC-08` D1 `presentation` (the pause preload, N-2; load-dependent
  today, also T-07's).
- `behaviour/R13.1-2` D4, `R13.1-3` D4 (requests, selection, beacons) and
  `R34.6-4` D1/D4 main run (requests, selection, presentation, beacons): a
  seek inside the window keeps the execution and re-dispatches (N-3).

## Not verified

- Each verdict is from one run; none was repeated.
- The stand-ins (`preload`, `inner-seek-acc`) are not T-03's code: that the
  tests pass on T-03's reference is for T-03 to show.
