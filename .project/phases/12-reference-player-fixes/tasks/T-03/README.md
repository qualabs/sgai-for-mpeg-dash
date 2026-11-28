# T-03 — The reference follows each decided reading

**Conclusion.** The reference implements N-2, N-3, N-7, N-9 and N-10, and its
module headers say which reading and which criterion. The UC-14 gap (the
overlay over the slate never firing its `complete`) was the reference's, in
two places (the slate's start and the window's resolution), and is fixed.
E2 is gone. On the targets: HEAD 119 PASS, 32 FAIL, 4 SHOULD_NOT_MET; after
**155 PASS**. The 6 legacy jobs: **24 PASS**. Unit suite: 31 files, exit 0.
(Regression set, edges and mutations: sections below, filled as they ran.)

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
