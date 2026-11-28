# T-03 — The reference follows each decided reading

**Conclusion.** The reference implements N-2, N-3, N-7, N-9 and N-10, and its
module headers say which reading and which criterion. The UC-14 gap (the
overlay over the slate never firing its `complete`) was the reference's, in
two places (the slate's start and the window's resolution), and is fixed.
E2 is gone. On the targets: HEAD 119 PASS, 32 FAIL, 4 SHOULD_NOT_MET; after
**155 PASS**. The 6 legacy jobs: **24 PASS**. Unit suite: 31 files, exit 0.
Regression set: 241 PASS, 1 FAIL (UC-21 D3, unstable: passes alone), 12 NOT_VERIFIABLE; edges E1, E3–E18: 67 PASS; each scoped mutation turns only its tests red (or SHOULD_NOT_MET where the field is `should`).

Runs: `run.sh NAME [--reference DIR] [--class C] SELECTOR`, one at a time,
`--concurrency 1`, summary in `logs/NAME.txt` (with `uptime` before and
after), full log in `logs/NAME/behaviour.log`. Every run used a frozen copy
of `reference-player/src/` under `$XDG_RUNTIME_DIR/cto/` (`--reference`):
`head` = before T-03 (2513984), `final` = after the last code commit
(c072962), `mut/<change>` = `final` with that one change reversed
(`git diff <commit>^ <commit> -- reference-player/src | patch -R`; N-2 by
hand, see below). Machine: 2 CPUs; other users' processes kept the load at
2–6 throughout (a Chrome renderer of another profile at ~20% CPU, a Django
dev server, the panel's backend, periodic Playwright checks): nothing of
theirs was touched.

## Commits

| Change | Commit(s) | Files |
|---|---|---|
| N-2 | a89eed5 | `sgai-nonlinear.js` |
| N-3 | 792a9c5 | `sgai-nonlinear.js` |
| N-7 | bf6a1c2 | `sgai-linear.js` |
| N-9 | deea341, fe024fa | `sgai-linear.js` |
| N-10 | 949742e (reference), a9a09c5 (edge vectors) | `sgai-linear.js`, `sgai-reference.js`, `test/edges/` |
| UC-14 | c072962 | `sgai-nonlinear.js` |
| E2 | 657d9b2 | `test/edges/` |

`bin/players/adapters/sgai.js` was not touched: it already reads
`alternative` (its `LINEAR_ROLES`).

## What each change does

- **N-2** (R36.1, R36.8, ADR 0089): `preResolvePause` no longer skips an
  offset of zero; a pause window is resolved from PT − offset, so from its
  start. The header's bullet that attributed "resolved only at the pause" to
  Annex H.3 is replaced by the new reading.
- **N-3** (R13.1, R34.6, ADR 0090): `onSeek` tells a seek whose origin and
  destination both lie in the window's range from an entry. `innerSeek`
  keeps the execution, brings the slot clock up to the origin and moves it
  by the seek, requests nothing, and re-arms the callback events per
  §5.10.2.4: those whose @duration holds the landing point fire at once,
  later ones as reached, earlier ones never. A landing in another candidate
  of a sequence presents that one anew (video forms sought to the landing
  point). `trackingOf` now reads Event@duration.
- **N-7** (R4.12, ADR 0094): an event crossed in course of playback executes
  at PRTA = PRT, so @clip takes nothing off for the tick's latency; the
  `Math.max(EPS, alt.lag)` tolerance at the termination is gone and the
  callbacks are dispatched up to and including APDA (R1.8). An insertion
  resumes where the primary was paused.
- **N-9** (R1.9, ADR 0096): a live Part starts at the instant of its timeline
  that the wall clock puts at PRTA (primary's AST + PRTA − Part's AST: its
  live edge minus the primary's delay as played, taken at the execution).
  First version (deea341) used the primary's dash.js *target* delay:
  measured on UC-14 D1 the primary played 10.46 s behind its edge against a
  target of 8, and the slate entered at 62.16 s, not 60 (SHOULD_NOT_MET on
  presentation and complete). fe024fa replaced it. A primary that is not
  live keeps the old start (edge minus one segment), so E15–E18 are
  unaffected.
- **N-10** (ADR 0097): an alternative MPD that is not a List MPD is
  `data-sgai-element="alternative"`; List MPD candidates stay `ad`. Contract
  updated in `sgai-reference.js` and in the linear family's header. The
  edge vectors were regenerated in the T-06 format (`{element: alternative,
  document}`, selection `{document, layout: linear}`); no expected time
  changed.
- **UC-14** (diagnosis below): an alternative's overlay windows are resolved
  ahead while it is preloaded, and a window whose start is the
  alternative's first frame begins at PT.
- **E2** removed (R1.7-1 covers both halves), with its two fixtures used by
  no other vector; README and `run-edges.py` say E1, E3–E18.
- **N-12**: no change (the reference already complies; R16.3 in the
  regression set).

## UC-14: why the `complete` never fired (the reference's)

Diagnosis runs on UC-14 D1 with `--save-raw` (module log):

1. After deea341 (`diag1`): `linear:live-seek {"edge": 70.4575, "delay": 8,
   "from": 62.1575, "sought": false}`, `nonlinear:execute {"PRTA":
   62.17741}`, `nonlinear:end {"php": 79.982484, "slotT":
   17.805073999999998}` → 2 SHOULD_NOT_MET (presentation, beacons). The
   primary's actual delay was not its target: fixed by fe024fa.
2. After fe024fa (`diag2`): `linear:live-seek {"at": 60, "from": 60,
   "sought": true}`, `live-start origin 60.001235`, `nonlinear:execute
   {"PRTA": 60.015142}`, `nonlinear:end {"php": 79.992167, "slotT":
   19.977024999999998}` → presentation PASS, beacons SHOULD_NOT_MET. The
   slate's window was resolved only once the slate was on screen (its
   document arrived 10 ms after the first frame), so the window was first
   seen inside its range and taken as a late entry: the slot timeline began
   at 60.015, the candidate reached 19.985 s at the span's end and the
   `complete` (at 20 s) was not reached.
3. After c072962 (`diag3`): `nonlinear:request … "why": "early"` at session
   30.8 s (inside the vector's 30000–60000), `nonlinear:execute {"PRTA":
   60.00666}`, `nonlinear:beacon {"id": "2", "at": 20}`, `nonlinear:end
   {"php": 79.988461, "slotT": 19.988461}` → **4 PASS**.

Neither the vector nor the format needed a change.

## Targets: before (HEAD) and after

```
$ python3 bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir …/logs/head-targets --reference …/head --only R36.1,R36.8,UC-08,R13.1,R34.6,R4.12,R1.8,R1.9,R40.6,UC-14
 01:30:11 up 15 days,  7:25,  0 users,  load average: 2.29, 3.05, 3.60
119 PASS, 32 FAIL, 4 SHOULD_NOT_MET
$ … --log-dir …/logs/after-targets --reference …/final --only (the same)
 01:57:29 up 15 days,  7:52,  0 users,  load average: 2.58, 3.57, 3.93
155 PASS
exit 0
```

Per test (verdicts of `logs/head-targets/behaviour.log` → `logs/after-targets/behaviour.log`):

| Test | HEAD | After |
|---|---|---|
| R13.1-2 | 3 FAIL (D4 requests, selection, beacons), 1 PASS | 4 PASS |
| R13.1-3 | 3 FAIL (D4 requests, selection, beacons), 1 PASS | 4 PASS |
| R34.6-4 (main run D1, D4; `from-beyond-end`) | 8 FAIL, 8 PASS | 16 PASS |
| R34.6 (all, incl. R34.6, -2, -3) | 8 FAIL (all R34.6-4), 40 PASS | 48 PASS |
| R1.9-1 | 2 FAIL (selection, presentation), 1 SHOULD_NOT_MET, 1 PASS | 4 PASS |
| R40.6 | 4 FAIL (D1, D4 selection, presentation), 4 PASS | 8 PASS |
| UC-14 (D1–D5, legacy) | 12 FAIL, 3 SHOULD_NOT_MET, 9 PASS | 24 PASS (the `should` fields PASS) |
| UC-08 | 20 PASS | 20 PASS |
| R36.1-1..3 | 24 PASS | 24 PASS |
| R36.8-1/-2 | 7 PASS, 1 NOT_APPLICABLE | the same |
| R4.12-1 | 4 PASS | 4 PASS |
| R1.8-1 | 4 PASS | 4 PASS |

Not seen failing on HEAD, and why:

- **UC-08 D1** passed on HEAD in this run: its FAIL is the load-dependent one
  (the pause ad 364 ms after the pause in T-02). What N-2 changes is visible
  in the request time instead (section N-2 below).
- **R4.12-1** passes on HEAD because HEAD hides the latency with the
  tolerance N-7 removes. Its scoped mutation is therefore the reading
  removed with the tolerance gone (`N-7-prta`, below), the phase-11 M1
  mutant; the plain revert of N-7 (the tolerance back) is expected green.
- **R36.1-*, R36.8-*** accept both readings by design (each request window
  runs from the floor to the end; R36.8 binds the screen, not the request).

## N-2: what changes, seen in the module log

No test of the battery separates the two readings on a quiet machine (the
R36.1 request windows run from the floor to the end; UC-08 accepts the
request from 0 to 30000; R36.8 binds the screen). What N-2 changes is when
the pause document arrives, so the evidence is the module log of UC-08 D1
(`--save-raw`), final against the N-2 mutant (the `if (!(w.ERT > 0))
return;` put back), both `4 PASS` (`logs/raw-UC-08-final.txt`,
`logs/raw-UC-08-mutN2.txt`):

```
final:   {"t": 161,   "type": "nonlinear:request", … "pause-trigger … "why": "early" …}
         {"t": 30535, "type": "nonlinear:pause", …}
         {"t": 30536, "type": "nonlinear:pause-show", …}          (1 ms after the pause)
mutant:  {"t": 30501, "type": "nonlinear:pause", …}
         {"t": 30501, "type": "nonlinear:request", … "pause-trigger …}
         {"t": 30540, "type": "nonlinear:resolved", …}
         {"t": 30541, "type": "nonlinear:pause-show", …}          (40 ms after the pause)
```

The 40 ms here is the local fixture server; under load it was 364 ms in
T-02, the UC-08 D1 FAIL that T-05 handed to T-07. With the preload it is
the time from the pause to the next tick.

## Scoped mutations

Each mutant is `final` with one change reversed; it runs that change's tests.

| Mutant | Selector | Verdict | Log |
|---|---|---|---|
| N-3 reversed | R13.1, R34.6 | **46 PASS, 14 FAIL**: R13.1-2 D4 and R13.1-3 D4 (requests, selection, beacons), R34.6-4 D1 and D4 main run (requests, selection, presentation, beacons). R34.6, -2, -3, R13.1-1 and R34.6-4 `from-beyond-end` stay PASS | `mut-N-3` |
| N-7: PRTA = php, tolerance still gone (`N-7-prta`) | R4.12, R1.8 | **7 PASS, 1 FAIL**: `R4.12-1 D1 beacons … complete (@id 2) expected at 10000 \| observed: observed at never`; R1.8-1 PASS | `mut-N-7-prta` |
| N-7 reversed (the tolerance back) | R4.12, R1.8 | 8 PASS (expected: the tolerance hides it, as on HEAD) | `mut-N-7` |
| N-9 reversed | R1.9 | **2 PASS, 2 SHOULD_NOT_MET** (presentation: image at 73794 instead of 80000; beacons `imp` at 73782, `complete` at 83763) | `mut-N-9` |
| N-9 reversed | UC-14 D1 | **2 PASS, 2 SHOULD_NOT_MET** (overlay ends at 73886; `complete` never) | `mut-N-9-UC14` |
| N-10 reversed | R40.6, R1.9 | **6 PASS, 6 FAIL**: R40.6 D1/D4 and R1.9-1 D1 selection and presentation (`observed linear [ad …alt.mpd…]`, expected `alternative`) | `mut-N-10` |
| UC-14 fix reversed | UC-14 D1 | **3 PASS, 1 SHOULD_NOT_MET** (`complete … observed at never`) | `mut-UC-14` |
| N-2 reversed | UC-08 D1 | 4 PASS (see N-2 above: the difference is in the request time) | `raw-UC-08-mutN2` |

A deviation in UC-14's and R1.9-1's alignment fields is `SHOULD_NOT_MET`
by design (R1.9 is a SHOULD, ADR 0096), not FAIL: those mutants are red in
the only colour those fields have.

## Regression set

| Run | Result | Log |
|---|---|---|
| 6 legacy jobs (UC-07, UC-07 [pause-requests-nothing], UC-11, UC-14, UC-17, UC-22, `--class legacy`) | **24 PASS**, exit 0 (UC-14 legacy: 2 FAIL on HEAD in `head-targets`, now PASS) | `after-legacy` |
| UC-01, UC-02, UC-05, UC-11, UC-21, UC-22 (D1–D5), R16.3-*, R1.7-1, R4.5-1/-2 | **241 PASS, 1 FAIL, 12 NOT_VERIFIABLE** (the NV: `audio`, "the observation carries no audio state") | `after-regress` |
| UC-21 D3 alone, final | 12 PASS, 3 NOT_VERIFIABLE | `rerun-UC-21-D3-final` |
| UC-21 D3 alone, HEAD | 12 PASS, 3 NOT_VERIFIABLE | `rerun-UC-21-D3-head` |
| Edge vectors E1, E3–E18 | **67 PASS** (+ E7 requests NOT_APPLICABLE by its own vector), exit 0 | `after-edges` |
| `bin/test_*.py` | 31 files, all exit 0 | `unit-suite.txt` |

Per test in `after-regress`: UC-01 20 PASS, UC-02 40, UC-05 52, UC-11 30,
UC-21 51 PASS + 1 FAIL + 9 NV, UC-22 20 PASS + 3 NV, R16.3 16, R1.7 4, R4.5 8.

The one FAIL, **unstable (for T-07)**:

```
FAIL UC-21 D3 presentation | observed a change at 10342 from none [primary] to overlay-lower-third [primary, ad scenarios/fixtures/UC-21/overlay-list.xml:#1 option #1], which the vector does not have; presentation[1] expected a change at 10000 …
```

342 ms late against a 250 ms tolerance, in a 5.1 h run (`wall 18493.5 s`;
`uptime` 02:50 load 2.41, 3.07, 3.27 → 07:58 load 3.07, 2.53, 2.53, with
other users' processes). Alone it passes on both final and HEAD (load
2.4–2.8). The window is on the primary's timeline, which none of T-03's
changes touch on that path.

## Not verified

- One run per verdict, except UC-21 D3 (three).
- No HEAD baseline for the regression set and the 5 other legacy jobs:
  dropped for time, since after T-03 they are all PASS but the unstable
  UC-21 D3, which passes alone on HEAD too.
- The mutants ran each change's own tests, not the whole target set.
- An inner seek that lands in another candidate of a sequence, and one with
  a video form: written (N-3) but no test exercises them.

## Out of scope, found

- The behaviour battery's regression set takes ~5 h at `--concurrency 1`
  on this machine (UC-21 and UC-05 alone are most of it).
- `R4.12-1` cannot fail on a Player that keeps a tolerance of its own at
  the end of the ad (HEAD passed it): it judges the `complete`, not the
  @clip arithmetic.
