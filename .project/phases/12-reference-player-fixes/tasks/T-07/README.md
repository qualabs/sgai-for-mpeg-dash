# T-07 — Sin inestables (D-4, ADR 0103)

Work in progress; written as it goes.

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
