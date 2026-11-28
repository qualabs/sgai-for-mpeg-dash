# T-07 — Sin inestables (D-4, ADR 0103)

**Result.** Two harness causes found and fixed: an `aps` `delay` slept on
wall time (R40.3-2's early break request) and a seek inside the primary
taken for a transition (UC-21 D3 and its seek variants, 307–1550 ms late).
UC-21: PASS 3/3 under the load that reproduced it, the 1 s mutant red.
R40.3-2 still fails under load: what is left is the reference's switch to a
late alternative with the primary held on screen, which the clock's contract
counts (not fixed, not loosened; a decision for the contract). UC-17 D1/D3
failed under 8 loops for a reason that is not the clock's (`@validFor` on
real time, the machine 3.4× slow). R28.1-1 D1 [no-activation], UC-08 D1/D2
and UC-12 D1 did not fail under any condition tried. Regression sample: same
verdicts. Unit suite: 30 files, exit 0.

## Setup

- Machine: 2 CPUs, shared. Every run `--concurrency 1`, one browser (mine).
  `run.sh NAME ARGS` runs one battery invocation; summary in `logs/NAME.txt`
  (with `uptime` before and after), full log in `logs/NAME/behaviour.log`.
- Load conditions: `--cpu-throttle N` (CDP), or N busy `python3 -c 'while
  True: pass'` loops started before the run and stopped by their PIDs after
  (`# under N busy python loops` at the top of the summary).
- Raw records (`--save-raw`) are kept outside the repo, under
  `$XDG_RUNTIME_DIR/cto/`, and read with a small script that prints each
  job's requests, module log and clock points on the session clock.

## R40.3-2 D1 is red on HEAD with no load (not this task's)

`logs/head-short-t1.txt`: R40.3-2 D1 `selection` and `presentation` FAIL
alone, at no throttle: the vector writes the alternative MPD as an `ad`
candidate and the reference marks it `alternative` since T-03 (N-10, ADR
0097); T-06 says no vector uses `alternative` yet. That is a vector to
rewrite (T-02 / T-08), not load. To study the load question this task runs a
**draft copy** of the vector, outside the repo, with only those two items
rewritten as `alternative` (`{document: …r40-3-2-alt.mpd, layout: linear}` and
`{element: alternative, document: …}`); it passes alone
(`logs/draft-r403-t1.txt`, 4 PASS). It is named `R40.3-2-alt` in the logs.

## Step 1 — which condition reproduces which job (HEAD 7152dda)

| Condition | R40.3-2 D1 (draft) | R28.1-1 D1 | UC-08 D1/D2 | UC-12 D1 | UC-17 D1 | UC-21 D3 | Logs |
|---|---|---|---|---|---|---|---|
| none | PASS | PASS | | | | | `head-short-t1`, `draft-r403-t1` |
| throttle 4 ×3 | PASS ×3 | PASS ×3 | | | | | `head-short-t4-{1,2,3}` |
| throttle 8 ×3 | **FAIL ×3** (`presentation`, `beacons`: ad from 8344/8442/8365) | PASS ×3 | | | | | `head-short-t8-{1,2,3}` |
| throttle 8 ×1 | | | PASS | PASS | PASS | PASS | `head-long-t8-1`, `-1b`, `-1c` |
| 4 busy loops ×1 | **FAIL** (`requests`: break requested at 6972; ad from 7358) | PASS | PASS (D1) | PASS | PASS | — | `head-load4-1` |

Throttle 8 slows only the page; the busy loops slow the page **and** the
runner (node), which is what the battery's load did. They reproduce two
different failures of R40.3-2, with two causes (below).

## Cause 1 (harness): an `aps` `delay` was slept on wall time — fixed

`schema.json` defines `delay` as "how long after the request the answer
starts", a `time`, and the README puts every time on the session clock. The
runner slept it on the wall clock (`behaviour.mjs`: `await
sleep(rule.delayMs)`). On a loaded page the session lags the wall, so the
answer arrived early on the session clock. From `head-load4-1`'s record
(wall ms since load → session ms):

```
   3493 st=2005  REQ aps …/b/r40-3-2/w 404          (delay 6000)
   9503 st=6962  LOG nonlinear:resolve-failed "HTTP 404"   ← 6000 ms of wall, 4957 of session
   9513 st=6972  REQ document …/b/r40-3-2/break    ← vector: at 8000
```

Fix: the runner answers once the session has advanced `delay` past the
request (`behaviour.mjs` `sessionDelay`, polling the adapter's
`elapsedSince`); the rule itself is pure and in `sgai-clock.js`
(`elapsedSince`, `SessionClock.at`): the session clock's advance since the
request, interpolated between the clock's points as the comparison maps a
time, with start-up before the first frame counted as wall (there is no
session clock before it, and a wait begun there has to end) and wall while
no frame has come. Unit tests: `test_behaviour_harness.py` `SessionDelay`
(8): half speed, between ticks, at the last tick, start-up, no frame, a
stall holds the wait, a viewer pause is waited on wall, and `at` equal to
`behaviour_compare.session_map` on the same points.

Scoped mutations of the rule (`logs/unit-mutations-delay.txt`): wall instead
of session → 3 tests red; start-up dropped → 1 red; no interpolation → 2
red; `at` past the last tick extrapolated on wall → 0 red, an equivalent
mutant (the runner ticks the clock before asking, so `wall` is never past
the last tick).

After, same load (`fix1-r403-load4-3`):

```
   4584 st=2005  REQ aps …/b/r40-3-2/w 404
  13087 st=8027  LOG nonlinear:resolve-failed "HTTP 404"   ← on time
  13099 st=8039  REQ document …/b/r40-3-2/break
  13207 st=8147  LOG linear:execute
  13800 st=8740  LOG linear:started  gapMs 592  ← the ad's first frame
```

R40.3-2's `requests` field passes after the fix; its `presentation` and
`beacons` still fail under the same load (`fix1-r403-load4-{1,2,3}`: ad from
8666 / 8519 / 8731), which is cause 2.

## Cause 2 (R40.3-2): the switch to a late alternative, with the primary held on screen

What is left is the time between the decision to execute (8028) and the
alternative's first frame (8740). In it the reference holds the primary
paused on screen (`execute()` pauses the main <video> before resolving and
starting the alternative; its frame stays visible until `onPartPlaying`), and
the session clock runs on wall time there by its contract: README "Times"
lists "the content held by the Player" among what advances with wall-clock
time, and `test_behaviour_harness.py` `TransitionHold.test_something_shown_is_not_a_transition`
pins it (`held = primary paused, shown`). The transition rule (≤ 1000 ms not
counted) applies only when nothing is shown.

What the time is: the alternative MPD's fetch (~10–90 ms) and the start of a
second dash.js MediaPlayer on it, up to its first frame (`gapMs` 250 at
throttle 8, 372–592 under 4 busy loops; on a quiet machine the job passes).
It cannot be moved earlier inside R40.3: the alternative may not be resolved
while the superseding window is pending (`addSuppressor`), and the vector
requires the break request at 8000, so there is nothing to preload before the
window fails. It is CPU work of the Player, on the clock by the contract.

**Not fixed, not loosened.** Whether a primary frozen during a switch is
"content held" (counted) or "a transition" (not counted up to 1 s) is the
clock contract's call, not this task's (the README and the test that pins it
are outside its ownership); the README's own words describe both ("one
presentation has ended and the next has not shown its first frame" vs "the
content held by the Player"). Hiding the primary during the switch in the
reference would pass the job by changing what the viewer sees to suit the
instrument; not done.

## Step 1, continued — 8 busy loops (load 6–11)

`load8-1` (UC-08, UC-12, UC-17, UC-21 in D1–D3 with their variants, and
R28.1-1 D1; 23 jobs, 6012 s): 84 PASS, 12 FAIL, 6 NOT_VERIFIABLE.

| Job | Verdict under 8 loops |
|---|---|
| R28.1-1 D1 (both variants) | PASS |
| UC-08 D1, D2, D3 | PASS |
| UC-12 D1–D3 and its variants | PASS |
| UC-17 D1, D3 | **FAIL** `requests` (a second resolution at 69 995) and `beacons` (`complete` never) |
| UC-21 D3; [seek-to-1015] D1, D3; [dismiss-then-rewind] D1 | **FAIL** `presentation`, `beacons`: everything after the viewer's seek 307–1550 ms late |

So, across throttle 4, throttle 8, 4 loops and 8 loops, **R28.1-1 D1
[no-activation], UC-08 D1/D2 and UC-12 D1 never failed**; their phase-11 /
T-05 FAILs were not reproduced (see "Not reproduced", below).

## Cause 3 (harness): a seek inside the primary was a transition — fixed

UC-21 D3, `load8-1`, around the viewer's seek at 45 000 (wall ms since load,
session ms, what drove the clock):

```
S 111195 45007 action:seek  primary 635013
S 111217 45007 seeking {from 635013, to 590000}   elements: []
PT 112194 45007.1 transition
PT 112201 45013.1 transition:over      ← the 1000 ms bound is spent
PT 112501 45313.1 transition:over
S 112519 45314 seeked       primary 590001
holds [[111195, 45007.1, 1000, 1306]]
```

While the primary seeks, Chromium reports no frame (`readyState` < 2), so
the adapter saw nothing shown, and the clock took it for a **transition**
(one presentation ended, the next not yet on screen), held 1000 ms and ran
wall time after. Under load the seek took 1306 ms (UC-21 D3), 1012 ms (D2)
and 2507 ms ([dismiss-then-rewind] D1), and what passed the bound moved
everything after the seek late. In [seek-to-1015] the seek lands inside the
overlay window: the overlay stayed on screen while the primary had no frame,
so it was not even a transition but case 6, wall time from the first
millisecond (`no-playing-video` from 5045 to 5542 in D1). But no presentation ended: it is the
primary waiting for data inside its own presentation, which the README
calls a stall ("A stall stands it still, and a seek's jump is not an
advance").

Fix (`sgai-clock.js` case 4, `sgai.js` reports `visible` for the primary):
the primary left in place (displayed, in the viewport), not paused, with no
frame, when what was presented before was the primary itself, is a stall —
the clock stands still, with no bound. After a linear ad (UC-02's return to
RT), after the primary held by the Player, or with the primary hidden by the
Player, it stays a transition with its bound; a record with no `visible` is
never a stall. Unit tests: `SeekStall` (8). Scoped mutations
(`logs/unit-mutations-stall.txt`), each red: the "presented before" condition
dropped (2), `visible` dropped (2), `paused` dropped (1), the stall on wall
time (3), a viewer pause overwriting what was presented (1), the held primary
not recorded (1).

## Cause 4 (UC-17 D1/D3): `@validFor` runs on real time — not the clock's, not fixed

UC-17 D1, `load8-1`:

```
  39607 st=10133  nonlinear:resolved  validFor 120     (resolved ahead, from 14:00)
 242082 st=70052  nonlinear:request   …overlay?d=6&e=5  ← 202 s of wall later: expired
 242386 st=70017  nonlinear:execute   PRTA 900.037     ← the slot starts 37 ms after PT
 332986 st=100031 nonlinear:end  "the span ended"  slotT 29.952  → `complete` (at 30 s) never
```

The machine ran 3.4× slower than real time (60 s of session in 202 s of
wall). The reference measures `@validFor` from receipt on the wall clock
(`usable()`, `performance.now()`), which is what §5.2.5's "valid for … from
receipt" means for a real Player: the document did expire, the reference
requested again at the opportunity (PLY-9) and started the slot on the tick
after, so the 30 s candidate ends at the span's end 48 ms short and its
`complete` is not reached. Neither wall time leaking into the session clock
nor a Player latency: the vector's premise (a 120 s document resolved 60 s
ahead stays usable) holds only when the session runs at real speed. Making
`@validFor` run on presented time would make the reference wrong to pass the
job; not done. The T-05 FAIL of the same job (`complete` 660–2469 ms late)
did not recur in any condition here.

After the fix, same condition (`fix2-uc21-load8-1`, UC-21 D1 and D3, main
and both variants): **24 PASS, 6 NOT_VERIFIABLE** (`audio`), and the rule
engaged in every job — the stall's wall length and where (from the record's
clock points): D1 1001 ms at 45 015, D3 1279 ms at 45 016, [seek-to-1015] D1
483 ms at 5004, D3 506 ms at 5044, [dismiss-then-rewind] D1 1299 ms at
45 014, D3 1024 ms at 45 021; no transition hold in any.

## Definition of done, job by job

| Job | Condition that reproduced it on HEAD | Cause | Fix | 3/3 after, same condition | 1 s delay injected, same condition |
|---|---|---|---|---|---|
| UC-21 D3 (and [seek-to-1015] D1/D3, [dismiss-then-rewind] D1) | 8 busy loops (`load8-1`) | harness: a seek inside the primary was a transition (cause 3) | stall rule, `sgai-clock.js` | **PASS 3/3**: `fix2-uc21-load8-1` (D1+D3, 24 PASS), `-2`, `-3` (D3, 12 PASS each) | **FAIL**: `mut-m2-uc21-load8` (overlay execution 1 s late, `m2-overlay`): D3 and [dismiss-then-rewind] D3 red (overlay at 10 548 / 10 482) |
| R40.3-2 D1 (draft with `alternative`) | 4 busy loops: break requested at 6972 (`head-load4-1`); throttle 8 ×3: ad 344–442 ms late | 1: harness, `aps` delay on wall (fixed). 2: the switch to a late alternative with the primary held on screen, counted by the clock's contract | 1: `sessionDelay`. 2: none (see cause 2) | **No**: `fix1-r403-load4-{1,2,3}` FAIL ×3 (`requests` now PASS; ad at 8666 / 8519 / 8731) | quiet: `mut-m1-r403-quiet` FAIL (ad at 9026) vs `after-r403-quiet` 4 PASS |
| UC-17 D1 (and D3) | 8 busy loops: `complete` never, a second resolution | `@validFor` on real time while the machine ran 3.4× slow (cause 4) | none: the reference is right | not applicable | not run |
| R28.1-1 D1 [no-activation] | **not reproduced** (throttle 4 ×3, throttle 8 ×3, 4 loops, 8 loops) | — | — | — | — |
| UC-08 D1/D2 `presentation` | **not reproduced** (D1: throttle 8, 4 loops, 8 loops; D2: throttle 8, 8 loops) | — | — | — | — |
| UC-12 D1 | **not reproduced** (throttle 8, 4 loops, 8 loops) | — | — | — | — |

On the UC-21 mutant: in [seek-to-1015] D3 the injected second elapsed while
the primary was still seeking (the seek took ~1100 ms of wall), so the
overlay came back with the content and the job passed (5 PASS). That is what
the clock's stall says (the viewer saw the overlay and the content appear
together), and it is the limit of this reference case: a Player delay
shorter than a stall it overlaps is not visible on the session clock. In the
main run and [dismiss-then-rewind] the second is not covered by a stall and
both are red. Under that load 1 s of wall was ~0.5 s of session, which is
why the overlay is ~500 ms late and not 1000.

UC-21 D3's FAIL handed over by T-03 (the first overlay at 10 342, no seek
involved) is a different failure from the one reproduced here; it did not
recur in any run of this task (first overlay at 10 011 in `load8-1`).

## Regression sample (after both fixes)

Ambient load 2–7 from other users (`uptime` in each summary). Before: the
verdicts of T-03's runs on the same reference (`../T-03/logs/after-regress`,
`after-targets`).

| Run | Jobs | After | Before |
|---|---|---|---|
| `regress-a` | UC-01, UC-02 (all classes and variants), R34.6 (-1 to -4) | 108 PASS | all PASS |
| `regress-b` | D1 of UC-05, UC-11, UC-21, UC-14; R1.9-1 | 38 PASS, 3 NOT_VERIFIABLE (UC-21 `audio`) | all PASS, UC-21 `audio` NOT_VERIFIABLE |
| `regress-c` | R16.3-1 (its only class is D4) | 4 PASS | 4 PASS |

## Unit suite

`logs/suite-after.txt`: the 30 `bin/test_*.py`, no FAIL;
`test_behaviour_harness.py` 96 tests OK (16 new: `SessionDelay` 8,
`SeekStall` 8). One finding on the way, fixed: `test_behaviour_opt_in.py`
flagged a comment of `sgai-clock.js` that named the runner's file (the guard
reads any mention as an invocation); the comment now says "the runner's
sessionDelay".

## Not verified

- The phase-11 / T-05 FAILs of R28.1-1 D1 [no-activation], UC-08 D1/D2,
  UC-12 D1 and UC-17 D1 (`complete` 660–2469 ms late), and T-03's UC-21 D3
  (first overlay at 10 342): not reproduced at `--concurrency 1` under
  throttle 4, throttle 8, 4 or 8 busy loops. The battery ran them at
  concurrency 2 (two pages in one Chromium) with load 9–30; that condition
  was not tried (the dispatch fixed `--concurrency 1`). Their cause is
  unknown.
- R40.3-2 is the vector rewritten as `alternative` in a draft outside the
  repo; the committed vector stays red on HEAD with no load (`head-short-t1`).
- UC-17's re-resolution was seen once (`load8-1`, D1 and D3); not repeated.
- The regression sample ran once, under the ambient load of the moment.

## Findings for others

- `spec-source/behaviour/R40.3-2.yaml` writes the alternative MPD as an
  `ad` candidate; since T-03 (N-10) the reference marks it `alternative`, so
  `selection` and `presentation` FAIL with no load. A vector to rewrite.
- The clock's contract: a primary frozen on screen while the Player switches
  to an alternative counts as presented time ("the content held by the
  Player"), a blank one does not (transition, ≤ 1000 ms). R40.3-2 under load
  is decided by that line; whether a switch with the last frame held is a
  transition is for whoever owns `spec-source/scenarios/README.md` and
  `TransitionHold.test_something_shown_is_not_a_transition`.
- `bin/test_behaviour_harness.py` defines `PerClassCapabilities`,
  `RealDuration` and `RealDurationMedia` twice each (the later definition
  shadows the earlier); not touched.

## Held frame and R40.3-2

### Step A — R40.3-2 written as `alternative`

`spec-source/behaviour/R40.3-2.yaml`: the alternative MPD is recorded as
`{element: alternative, document: …r40-3-2-alt.mpd}` in `presentation` and
`{document: …r40-3-2-alt.mpd, layout: linear}` in `selection` (as R40.6 and
UC-14), with the header note R40.6 carries. Nothing else changed (hashes,
times, fixtures). `bin/check-behaviour.py` and `bin/check-scenarios.py`:
exit 0.

Mutants are copies of `reference-player/src/` served with `--reference`
(outside the repo): `m-ad` marks the alternative `ad` (`sgai-linear.js`,
`element: 'ad'` for an alternative MPD that is not a List MPD); `m-delay`
waits 1 s at the top of `execute()` (the primary plays on, the switch starts
1 s late).

```
$ run.sh r403-rest --class D1 --vector spec-source/behaviour/R40.3-2.yaml
4 PASS
$ run.sh r403-rest-mut-ad … --reference $T/m-ad
2 PASS, 2 FAIL
FAIL R40.3-2 D1 selection | … expected linear alternative behaviour/fixtures/R40.3/r40-3-2-alt.mpd | observed: observed linear [ad behaviour/fixtures/R40.3/r40-3-2-alt.mpd:alt option null]
FAIL R40.3-2 D1 presentation | … expected linear [alternative …] | observed: observed linear [ad …] from 8114 to 12089
$ run.sh r403-rest-mut-delay … --reference $T/m-delay
1 PASS, 3 FAIL
FAIL R40.3-2 D1 requests | … break expected at 8000 … observed … at 9018
FAIL R40.3-2 D1 presentation | … a change at 9093 from none [primary] to linear [alternative …]
FAIL R40.3-2 D1 beacons | … expected at 8000 | observed: observed at 9093
```

(`logs/r403-rest*.txt`; load average 2.5–3.0.)

### Step B — the held frame before another presentation is a transition

Reproduced first, with the vector of step A on the clock as it was
(`logs/r403-base-load4-{1,2,3}.txt`, 4 busy loops): **FAIL ×3**,
`presentation` and `beacons`, the alternative from 8394 / 8327 / 8328. From
`base-load4-1`'s record (wall ms since load, session ms, what drove the
clock):

```
   10880 st=8045.6 LOG linear:resolve  …/b/r40-3-2/break
   10884 st=8049.6 PT  no-playing-video     ← the primary paused, its frame on screen
   10902 st=8067.6 LOG linear:execute       ← the alternative's <video> is on the page
   11279 st=8393.9 PT  linear-ad            ← its first frame: 395 ms of wall, all counted
```

The rule, decided by the coordinator (instrument rule, ADR 0103), in
`sgai-clock.js` (`driverOf`, case 5) and `spec-source/scenarios/README.md`
("Times"):

> It advances with wall-clock time while the viewer has paused (a pause has
> no media time) and while what is shown has none (an image or HTML ad in
> place of the content, the content held by the Player with no other
> presentation starting). It stands still in a transition: while the viewer
> has not paused, one presentation has ended and the next has not shown its
> first frame, and what is on screen is nothing in place of the content or
> the primary content's last frame held (not advancing) while the Player
> starts the next presentation (its video is on the page, with no frame
> yet); up to 1000 ms per transition, and runs on wall-clock time past that
> bound, so the time a Player takes to switch is not presented time, as its
> start-up is not, and a Player that switches for longer is still late. The
> clock cannot know what follows: a presentation put on the page and
> dropped before its first frame was a transition all the same.

What the page says, and nothing the module reports: the primary shown and
paused, the viewer not paused, and an `ad`-role <video> (`ad` or
`alternative`, `sgai.js` `clockState`) in the viewport with no frame. A
held frame and a blank that follow each other are one transition with one
bound. `sgai.js` needed no new field (it already reports every `ad`
<video>, shown or not); only its comments changed.

**Decided here, two edges.** (1) *A held frame not followed by a new
presentation*: with no linear <video> on the page (an execution that fails
before its document arrives, the primary held for anything else) it is not
a transition — wall time, as before. One that was put on the page and
dropped before its first frame is counted as a transition up to the bound:
the clock reads the page at each tick and cannot know what follows, as with
a blank transition followed by the primary. (2) *Whether the next <video>
must already be playing*: no. Probed under the same load with the rule
requiring it not paused (`logs/probe-notpaused-load4.txt`): FAIL, the
alternative at 8505, because the reference tells it to play only once
dash.js has initialised it — from the primary's pause, 298 ms ran on wall
as `no-playing-video` and only the last 206 ms were held. With the
<video> on the page, paused or not (`logs/probe-exists-load4.txt`): PASS,
held 375 ms from the tick before `linear:execute`.

Unit tests (`bin/test_behaviour_harness.py`, class `HeldFrame`, 9; they
replace `TransitionHold.test_something_shown_is_not_a_transition`, whose
image case is kept in `test_an_image_in_place_of_the_content_is_wall`):
a held frame before the next one frozen (900 ms held), the next one paused
or playing, past the bound on wall (1600 ms long, 1000 held), held then
blank one transition, the next one's frame ends it, held with nothing
starting on wall, a viewer pause on wall, an image in place of the content
on wall with or without a hidden <video>, a preloaded <video> under a
playing primary changes nothing.

Scoped mutations of the rule (`logs/unit-mutations-held.txt`), each red:

| Mutation | Red |
|---|---|
| rule removed (held frame on wall) | 5 |
| `primary.shown` dropped | 1 |
| the next one's "no frame" dropped | 1 |
| held without a bound (a stall) | 4 |
| a viewer pause with a switch on the page taken as a switch | 2 |
| held and blank bounded apart | 1 |
| no next <video> needed | 3 |
| the next <video> must be playing | 1 |

Suite (`logs/suite-held.txt`, as `SETUP.md` runs it under `uv`): 30 files,
0 non-zero; `test_behaviour_harness.py` 104 tests.

### Step C — R40.3-2 D1 under the load that reproduced it

4 busy loops, as `r403-base-load4-*` (load average 7–14 in these runs:
others were also using the machine).

| Run | Reference | Verdict | Transition held (`clock.holds`: wall start, session start, ms held, ms long) |
|---|---|---|---|
| `r403-held-load4-1` | HEAD | **4 PASS** | `[10255, 8158.7, 402, 402]` |
| `r403-held-load4-2` | HEAD | **4 PASS** | `[10065, 8035.6, 293, 293]` |
| `r403-held-load4-3` | HEAD | **4 PASS** | `[11002, 8066.9, 307, 307]` |
| `r403-held-load4-mut-delay` | `m-delay` (execution 1 s late, the primary plays on) | **1 PASS, 3 FAIL** | `[12382, 8920.4, 296, 296]` |
| `r403-held-load4-mut-hold` | `m-hold` (the switch 1 s longer: `go()` 1 s after dash.js is ready, the primary's frame held) | **2 PASS, 2 FAIL** | `[10370, 8109.5, 1000, 1297]` |

```
r403-held-load4-mut-delay:
FAIL R40.3-2 D1 requests | … break expected at 8000 … observed … at 8915
FAIL R40.3-2 D1 presentation | … a change at 8934 from none [primary] to linear [alternative …]
FAIL R40.3-2 D1 beacons | … expected at 8000 | observed: observed at 8942
r403-held-load4-mut-hold:
FAIL R40.3-2 D1 presentation | … a change at 8413 from none [primary (paused)] to linear [alternative …]
FAIL R40.3-2 D1 beacons | … expected at 8000 | observed: observed at 8415
```

`m-hold` is the rule's own edge: a switch that holds the frame longer is
forgiven up to 1000 ms and no more (held 1000 of 1297 ms; the 297 past the
bound plus what ran before the hold make it 413 ms late). A Player that
holds the primary's frame up to 1 s while it starts the next presentation
is on time by this rule, as one that shows black for up to 1 s already was.

### Step D — regression sample, after the held-frame rule

Ambient load 3–11 (`uptime` in each summary), no load generator. Before:
this task's `regress-a`/`-b`/`-c` (the same reference, before the
held-frame rule) and, for R40.6 and R36.8-1, T-03's `after-targets`.

| Run | Jobs | After | Before |
|---|---|---|---|
| `held-regress-1` | D1 of UC-02, UC-14, UC-21, R34.6 (-1 to -4), R1.9-1 | 48 PASS, 3 NOT_VERIFIABLE (UC-21 `audio`) | all PASS, UC-21 `audio` NOT_VERIFIABLE |
| `held-regress-2` | R40.6 (D1, D4), R16.3-1 (D4), R36.8-1 (D4) | 16 PASS | all PASS |
| `held-regress-3` | UC-01 (D1–D5) | 20 PASS | all PASS |

### Not verified

- A held frame whose next presentation is put on the page and dropped
  before its first frame: covered by unit tests only (counted as a
  transition, by decision); no reference case does it.
- Vectors outside the sample where a switch now has its held frame
  forgiven (any mid-content linear or nonlinear `linear`-layout video
  takeover): not run here; T-08's run is where they show.
- R40.3-2 at throttle 8 and under 8 loops: not run after the rule (the
  dispatch's condition was `load4`).

### Findings for others

- `bin/conformance/behaviour.py` (lines ~38 and 716–724) still describes a
  transition hold as "nothing on screen" and cites `sgai-clock.js` "case
  4"; the run note now reads "with nothing on screen" for a held frame too
  (`r403-held-load4-1`: "402 ms with nothing on screen"). Its words, not
  its numbers; not touched.
