# T-08 — The cases the phase touched and the linear controls (D-7, ADR 0106)

**Conclusion.** 166 jobs ran on the final code of the phase (HEAD `1927644`),
concurrency 2: **676 PASS, 2 FAIL, 0 SHOULD_NOT_MET, 13 NOT_VERIFIABLE,
3 NOT_APPLICABLE**, 12 452 s of wall clock. **No FAIL is the reference's, and
none is unstable.** The 2 FAIL are one job, the control **R4.8 D1**
(`selection`, `presentation`): the reference now marks a non-List alternative
MPD `alternative` (N-10, ADR 0097, `949742e`) and the vector, untouched by the
phase, still writes it `ad`. It fails alone twice the same way. Class: test
(vector not migrated to the format of T-06). Every other control gives its
phase-11 verdict. On the 142 jobs that existed in phase 11: **49 FAIL → 2**;
the 11 jobs that stopped existing (UC-07 D1–D5 ×2, R6.5-3) are counted apart.

Out of the measured set, the same stale `ad` is in four more criterion tests
(R20.1-7, R20.3-2, R30.2, R40.3-1): a static scan predicted them, and a run
confirmed all four FAIL the same way (below, "Finding").

## Environment

| | |
|---|---|
| Machine | 2 cores (`nproc`) |
| Code | HEAD `1927644` (T-07 done). Runs 4–5 started at `e91263c`, which only adds this task's logs: `git diff --name-only 1927644 HEAD` outside `tasks/T-08/` is empty. `reference-player/src`, `bin/`, `spec-source/` clean in every run (`logs/*/commit.txt`) |
| Players | reference = dash.js 5.3.0 + `reference-player/src/`; legacy = the same with the linear family alone (T-04) |
| Clock | `presentation` |
| Other load | processes of other users/sessions (another Chrome, a Playwright job seen at start); none touched. Only browser battery running was mine |

| Run | Jobs | `uptime` start (1/5/15 min) | `uptime` end | wall s | Result |
|---|---|---|---|---|---|
| run1-criteria | 64 | 14:11:25 · 4.43 5.23 6.38 | 14:21:31 · 6.38 7.18 7.09 | 605.0 | 262 PASS |
| run2-controls | 28 | 14:21:31 · 6.38 7.18 7.09 | 14:30:32 · 2.95 5.76 6.62 | 540.8 | 108 PASS, 2 FAIL |
| run3-ucs | 55 | 14:30:49 · 2.43 5.51 6.53 | 15:13:20 · 6.66 4.68 4.95 | 2 550.8 | 220 PASS, 13 NOT_VERIFIABLE |
| run4-uc11 | 6 | 15:13:34 · 6.08 4.66 4.94 | 16:04:45 · 6.96 6.12 5.74 | 3 070.4 | 34 PASS |
| run5-uc05 | 13 | 16:04:45 · 6.96 6.12 5.74 | 17:39:30 · 2.22 3.21 4.21 | 5 684.7 | 52 PASS |
| **Total** | **166** | | | **12 451.7** (3 h 28 min) | **676 PASS, 2 FAIL, 13 NV, 3 NA** |

(NOT_APPLICABLE is counted by the log, not by the runner's summary line.)

## Commands

Each run: `logs/<run>/command.txt` (exact line), `summary.txt`, `behaviour.log`,
`results.json`, `uptime-start.txt`, `uptime-end.txt`, `commit.txt`. The form:

```
PYTHONDONTWRITEBYTECODE=1 python3 -B bin/check-dash-conformance.py --behaviour --clock presentation \
    --concurrency 2 --log-dir <T-08>/logs/<run> --out-json <T-08>/logs/<run>/results.json <selector>

run1-criteria  --only R1.7,R1.8,R1.9,R4.5,R4.12,R12.5,R27.1,R13.1,R13.3,R34.6,R36.1,R36.8,R16.3,R6.5,R32.1,R40.9,R40.6
               --vector spec-source/behaviour/R40.3-2.yaml
run2-controls  --only UC-01,UC-02,R1.4,R4.2,R4.7,R4.8,R4.9,R4.10,R17.1,R17.2,R17.5
run3-ucs       --only UC-06,UC-07,UC-08,UC-13,UC-14,UC-17,UC-19,UC-21,UC-22,UC-23
run4-uc11      --only UC-11
run5-uc05      --only UC-05

# the FAIL job alone, twice: same, --concurrency 1, --only R4.8 (logs/repeat-r4.8-r{1,2})
# the finding: same, --concurrency 2, --only R20.1,R20.3,R30.2,R40.3 (logs/extra-alternative-scan)

# before/after table (this file's table is its output)
python3 <T-08>/compare.py --vectors <the vectors run> logs/run{1-criteria,2-controls,3-ucs,4-uc11,5-uc05}/behaviour.log
```

`--only R<n>.<m>` takes every test of the criterion, so R13.1 covers R13.1,
R13.1-2, R13.1-3; R34.6 covers R34.6-2..4; R12.5, R13.3, R16.3, R32.1, R36.1,
R40.9 their -1..-n. R40.3-2 went by `--vector` so R40.3-1 stays out of the
comparison.

**Controls, the linear criterion tests present in `spec-source/behaviour/`**
(`ls spec-source/behaviour/R{1,4,17}.*`): R1.4, R1.7-1, R1.8-1, R1.9-1,
R4.2-1, R4.2-2, R4.5-1, R4.5-2, R4.7-1, R4.7-2, R4.8, R4.9, R4.10, R4.12-1,
R17.1, R17.2, R17.2-2, R17.5 (R1.7-1, R1.8-1, R1.9-1, R4.5-*, R4.12-1 are also
new tests of the phase and ran in run1).

## How the before is read, and the check that it reads the right one

`compare.py` takes each job's phase-11 verdict from the `final` column of
`phases/11-reference-player/tasks/T-09/final/run2/before-after.md` when the
job was re-run there (on the phase-11 final code); otherwise from the job's
lines in the T-09 battery's `battery/full-log/behaviour.log` (the run
`battery/battery.md` summarizes; `battery.md` itself lists only FAILs). The
table cites the line.

Self-checks of the instrument:

- On phase 11's own `final/run2/log/behaviour.log` as "now", it reproduces
  `before-after.md`'s final column on all 111 jobs (0 rows differ; totals 366
  PASS, 62 FAIL, 36 NV = `battery-final.md` line 6–7).
- On the T-09 full log as "now", it gives 1 155 PASS, 132 FAIL (=
  `battery.md`'s totals) against before 1 225 / 62: it does report a
  difference when there is one.
- The first version matched no `before-after.md` row (a regex read `UC-05` as
  not a job) and dropped jobs with long subjects and the `clicks` /
  `destinations` fields; the first check above caught both before any number
  here was taken.

Three jobs, the phase-11 line next to mine:

| Job | Phase 11 (verbatim) | Now (verbatim) |
|---|---|---|
| UC-14 D2 | `before-after.md:88` — `\| UC-14 D2 \| 2 FAIL, 2 PASS \| 2 FAIL, 2 PASS \| presentation, selection \|` | `run3-ucs/behaviour.log:73-76` — `PASS UC-14 D2 requests 2 request(s) as expected` · `selection 2 opportunit(y/ies) as expected` · `presentation 2 segment(s) as expected` · `beacons no beacon, as expected` |
| UC-07 legacy | `before-after.md:58` — `\| UC-07 legacy \| 3 FAIL, 1 NOT_VERIFIABLE \| 3 FAIL, 1 NOT_VERIFIABLE \| beacons, presentation, requests \|` | `run3-ucs/behaviour.log:21-24` — 4 PASS: `requests 2 request(s)`, `selection 1 opportunit(y/ies)`, `presentation 3 segment(s)`, `beacons 2 beacon(s) as expected` |
| R4.8 D1 | `battery/full-log/behaviour.log:558-561` — 4 PASS (`requests 1`, `selection 1 opportunit(y/ies)`, `presentation 3 segment(s)`, `beacons 2 beacon(s)`); not re-run in final, not in `battery.md`'s FAIL list | `run2-controls/behaviour.log:81-84` — PASS requests, **FAIL selection, FAIL presentation**, PASS beacons |

## Totals, before → after

| Set | Jobs | Phase 11 | Now |
|---|---|---|---|
| Jobs that existed in phase 11 | 142 | 505 PASS, 49 FAIL, 32 NV, 2 NA | 581 PASS, 2 FAIL, 13 NV, 2 NA |
| New jobs (no before) | 24 | — | 95 PASS, 1 NA |
| **Run now** | **166** | | **676 PASS, 2 FAIL, 0 SHOULD_NOT_MET, 13 NV, 3 NA** |
| Stopped existing | 11 | 24 PASS, 10 FAIL, 10 NV | — (not counted as PASS) |

The result count per job grew where vectors gained fields: UC-11 D1–D5 now
judge `clicks` and `destinations` (6 results, T-05), and the NOT_VERIFIABLE
"opportunity is ambiguous" of UC-07, 08, 11, 17 are judged now (T-05).

**Stopped existing** (vectors changed by the phase):

- UC-07 D1–D5 and D1–D5 [pause-requests-nothing]: 10 jobs, each 1 FAIL, 1 NV,
  2 PASS in phase 11 (`before-after.md:48-57`). UC-07 is `legacy` only now
  (N-11, `6e72c28`).
- R6.5-3 D4: 4 PASS (`before-after.md:36`); the test was removed and its
  fixture moved to R13.1 (`R13.1/r13-1-seek-main.mpd`).

## FAILs by class

| Class | FAIL | Jobs | Alone ×2 | Evidence |
|---|---|---|---|---|
| **reference** | **0** | | | |
| unstable | 0 | | | |
| test — vector not migrated to `alternative` (N-10 / T-06) | 2 | R4.8 D1 | FAIL / FAIL | `run2-controls/behaviour.log:82` — `selection[0] event 1 … (presented): expected linear behaviour/fixtures/R4.8/alt.mpd:alt option null` · observed `linear [alternative behaviour/fixtures/R4.8/alt.mpd]`; `:83` presentation `2000..10000 expected linear [ad …R4.8/alt.mpd…]`, observed `linear [alternative …R4.8/alt.mpd] from 2002 to 9980` |
| standard | 0 | | | |
| SHOULD_NOT_MET | 0 | | | |

Why test and not reference: `alt.mpd` is a single-Period alternative MPD, not
a List MPD. ADR 0097 and T-06's decision ("only an alternative MPD that is not
a List MPD is `alternative`") make the reference mark it `alternative`
(`reference-player/src/sgai-linear.js` 579–584, commit `949742e`). Timing,
requests and beacons all PASS: the 8 s alternative is played from 2 002 to
9 980 and the primary resumes, which is what R4.8 asks. Only the label the
vector expects is the pre-phase one (`git log -- spec-source/behaviour/R4.8.yaml`:
last change `b306fe4`, phase 11). The control therefore changed verdict
because of an intended change of the phase, through a vector the phase did not
update.

### The re-runs alone

| Run | `uptime` start → end | Result |
|---|---|---|
| repeat-r4.8-r1, concurrency 1 | 17:39:47 · 2.85 → 17:40:02 · 3.22 | 2 PASS, 2 FAIL (selection, presentation; same observed `alternative`, 2010–9980) |
| repeat-r4.8-r2, concurrency 1 | 17:40:02 · 3.22 → 17:40:17 · 3.89 | 2 PASS, 2 FAIL (same; 2005–9980) |

Not unstable: deterministic, as a label mismatch has to be.

## Controls

Every control gives its phase-11 verdict except R4.8 D1 (above): UC-01 D1–D5,
UC-02 D1–D5 and [trick-play-2x] D1–D5, R1.4, R4.2-1, R4.2-2, R4.7-1, R4.7-2,
R4.9, R4.10 D1/D4 (3 PASS + 1 NOT_APPLICABLE, as before), R17.1, R17.2,
R17.2-2, R17.5 — all PASS as in phase 11 (rows below, each with its line).

## NOT_VERIFIABLE and NOT_APPLICABLE

- 13 NOT_VERIFIABLE, all `audio` — "the observation carries no audio state:
  what is heard is not measured": UC-19 D1; UC-21 D1, D3, D4 and their
  [seek-to-1015] and [dismiss-then-rewind]; UC-22 D1, D3, D4. Same jobs and
  reason as phase 11.
- 3 NOT_APPLICABLE, `requests`: R4.10 D1/D4 ("R4.10 forbids presenting ads
  from the slot, not requesting its resolution document", as in phase 11) and
  the new R36.8-2 D4 ("R36.8 binds what is on screen; whether a Player that got
  no answer asks again within the pause is its own choice").
- No `index.yaml` criterion entered: none of the criteria run has one.

## Finding: four more tests with the stale `ad` (outside the comparison)

A scan of every vector for a `shows` item `element: ad` whose candidate is an
`.mpd` with no `ImportedMPD` (i.e. not a List MPD) returned R4.8 — the known
FAIL, so the scan finds — and R20.1-7, R20.3-2, R30.2, R40.3-1; no UC vector.
Run (`logs/extra-alternative-scan`, `--only R20.1,R20.3,R30.2,R40.3`,
concurrency 2, load 3.89 → 5.68): **40 PASS, 8 FAIL** — the 8 are exactly
`selection` + `presentation` of those four, each "observed linear
[alternative …]"; every other test of those criteria PASS. Not migrated by
T-06, same class as R4.8. Not fixed here (ownership): one edit per vector,
`element: ad` → `alternative` with `document`, and the `selection.presented`
form T-06 gives.

## Before → now, per job

Phase 11 sources abbreviated `p11:` = `.project/phases/11-reference-player/tasks/T-09/`;
now sources are under `logs/`.

| Job | Phase 11 | Phase 11 source | Now | Now FAIL/SNM fields | Now source |
|---|---|---|---|---|---|
| R1.4 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:18-21` | 4 PASS |  | `run2-controls/behaviour.log:61` |
| R1.7-1 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:1` |
| R1.8-1 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:5` |
| R1.9-1 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:9` |
| R4.2-1 D4 | 4 PASS | `p11:final/run2/before-after.md:25` | 4 PASS |  | `run2-controls/behaviour.log:65` |
| R4.2-2 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:546-549` | 4 PASS |  | `run2-controls/behaviour.log:69` |
| R4.5-1 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:13` |
| R4.5-2 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:17` |
| R4.7-1 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:550-553` | 4 PASS |  | `run2-controls/behaviour.log:73` |
| R4.7-2 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:554-557` | 4 PASS |  | `run2-controls/behaviour.log:77` |
| R4.8 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:558-561` | 2 FAIL, 2 PASS | selection FAIL, presentation FAIL | `run2-controls/behaviour.log:81` |
| R4.9 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:562-565` | 4 PASS |  | `run2-controls/behaviour.log:85` |
| R4.10 D1 | 1 NOT_APPLICABLE, 3 PASS | `p11:battery/full-log/behaviour.log:534-537` | 1 NOT_APPLICABLE, 3 PASS |  | `run2-controls/behaviour.log:89` |
| R4.10 D4 | 1 NOT_APPLICABLE, 3 PASS | `p11:battery/full-log/behaviour.log:538-541` | 1 NOT_APPLICABLE, 3 PASS |  | `run2-controls/behaviour.log:93` |
| R4.12-1 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:21` |
| R6.5-1 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:706-709` | 4 PASS |  | `run1-criteria/behaviour.log:184` |
| R6.5-2 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:710-713` | 4 PASS |  | `run1-criteria/behaviour.log:188` |
| R12.5-1 D1 | 5 PASS | `p11:final/run2/before-after.md:3` | 5 PASS |  | `run1-criteria/behaviour.log:25` |
| R12.5-2 D1 | 5 PASS | `p11:battery/full-log/behaviour.log:27-31` | 5 PASS |  | `run1-criteria/behaviour.log:30` |
| R12.5-3 D1 | 5 PASS | `p11:battery/full-log/behaviour.log:32-36` | 5 PASS |  | `run1-criteria/behaviour.log:35` |
| R12.5-4 D1 | 5 PASS | `p11:battery/full-log/behaviour.log:37-41` | 5 PASS |  | `run1-criteria/behaviour.log:40` |
| R12.5-4 D5 | 5 PASS | `p11:battery/full-log/behaviour.log:42-46` | 5 PASS |  | `run1-criteria/behaviour.log:45` |
| R13.1 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:47-50` | 4 PASS |  | `run1-criteria/behaviour.log:68` |
| R13.1-2 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:60` |
| R13.1-3 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:64` |
| R13.3-1 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:51-54` | 4 PASS |  | `run1-criteria/behaviour.log:72` |
| R13.3-2 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:55-58` | 4 PASS |  | `run1-criteria/behaviour.log:76` |
| R13.3-3 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:59-62` | 4 PASS |  | `run1-criteria/behaviour.log:80` |
| R13.3-4 D4 | 4 PASS | `p11:final/run2/before-after.md:4` | 4 PASS |  | `run1-criteria/behaviour.log:84` |
| R16.3-1 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:168` |
| R16.3-2 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:172` |
| R16.3-2 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:176` |
| R16.3-3 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:180` |
| R17.1 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:79-82` | 4 PASS |  | `run2-controls/behaviour.log:97` |
| R17.2 D1 | 4 PASS | `p11:final/run2/before-after.md:5` | 4 PASS |  | `run2-controls/behaviour.log:105` |
| R17.2-2 D1 | 4 PASS | `p11:final/run2/before-after.md:6` | 4 PASS |  | `run2-controls/behaviour.log:101` |
| R17.5 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:87-90` | 4 PASS |  | `run2-controls/behaviour.log:109` |
| R27.1 D1 | 5 PASS | `p11:battery/full-log/behaviour.log:210-214` | 5 PASS |  | `run1-criteria/behaviour.log:50` |
| R27.1 D3 | 5 PASS | `p11:battery/full-log/behaviour.log:215-219` | 5 PASS |  | `run1-criteria/behaviour.log:55` |
| R32.1-1 D1 | 4 PASS | `p11:final/run2/before-after.md:12` | 4 PASS |  | `run1-criteria/behaviour.log:192` |
| R32.1-1 D3 | 4 PASS | `p11:final/run2/before-after.md:13` | 4 PASS |  | `run1-criteria/behaviour.log:196` |
| R32.1-1 D4 | 4 PASS | `p11:final/run2/before-after.md:14` | 4 PASS |  | `run1-criteria/behaviour.log:200` |
| R32.1-2 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:328-331` | 4 PASS |  | `run1-criteria/behaviour.log:204` |
| R32.1-2 D3 | 4 PASS | `p11:battery/full-log/behaviour.log:332-335` | 4 PASS |  | `run1-criteria/behaviour.log:208` |
| R32.1-2 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:336-339` | 4 PASS |  | `run1-criteria/behaviour.log:212` |
| R32.1-3 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:340-343` | 4 PASS |  | `run1-criteria/behaviour.log:216` |
| R32.1-3 D3 | 4 PASS | `p11:battery/full-log/behaviour.log:344-347` | 4 PASS |  | `run1-criteria/behaviour.log:220` |
| R32.1-3 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:348-351` | 4 PASS |  | `run1-criteria/behaviour.log:224` |
| R34.6 D1 | 4 PASS | `p11:final/run2/before-after.md:15` | 4 PASS |  | `run1-criteria/behaviour.log:124` |
| R34.6 D3 | 4 PASS | `p11:final/run2/before-after.md:16` | 4 PASS |  | `run1-criteria/behaviour.log:128` |
| R34.6 D4 | 4 PASS | `p11:final/run2/before-after.md:17` | 4 PASS |  | `run1-criteria/behaviour.log:132` |
| R34.6-2 D1 | 4 PASS | `p11:final/run2/before-after.md:18` | 4 PASS |  | `run1-criteria/behaviour.log:88` |
| R34.6-2 D3 | 4 PASS | `p11:final/run2/before-after.md:19` | 4 PASS |  | `run1-criteria/behaviour.log:92` |
| R34.6-2 D4 | 4 PASS | `p11:final/run2/before-after.md:20` | 4 PASS |  | `run1-criteria/behaviour.log:96` |
| R34.6-3 D1 | 4 PASS | `p11:final/run2/before-after.md:21` | 4 PASS |  | `run1-criteria/behaviour.log:100` |
| R34.6-3 D4 | 4 PASS | `p11:final/run2/before-after.md:22` | 4 PASS |  | `run1-criteria/behaviour.log:104` |
| R34.6-4 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:108` |
| R34.6-4 D1 [from-beyond-end] | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:116` |
| R34.6-4 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:112` |
| R34.6-4 D4 [from-beyond-end] | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:120` |
| R36.1-1 D1 | 4 PASS | `p11:final/run2/before-after.md:23` | 4 PASS |  | `run1-criteria/behaviour.log:136` |
| R36.1-1 D4 | 4 PASS | `p11:final/run2/before-after.md:24` | 4 PASS |  | `run1-criteria/behaviour.log:140` |
| R36.1-2 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:456-459` | 4 PASS |  | `run1-criteria/behaviour.log:144` |
| R36.1-2 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:460-463` | 4 PASS |  | `run1-criteria/behaviour.log:148` |
| R36.1-3 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:464-467` | 4 PASS |  | `run1-criteria/behaviour.log:152` |
| R36.1-3 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:468-471` | 4 PASS |  | `run1-criteria/behaviour.log:156` |
| R36.8-1 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run1-criteria/behaviour.log:160` |
| R36.8-2 D4 | — | `(no job in phase 11)` | 1 NOT_APPLICABLE, 3 PASS |  | `run1-criteria/behaviour.log:164` |
| R40.3-2 D1 | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:26` | 4 PASS |  | `run1-criteria/behaviour.log:260` |
| R40.6 D1 | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:29` | 4 PASS |  | `run1-criteria/behaviour.log:252` |
| R40.6 D4 | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:30` | 4 PASS |  | `run1-criteria/behaviour.log:256` |
| R40.9-1 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:614-617` | 4 PASS |  | `run1-criteria/behaviour.log:228` |
| R40.9-1 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:618-621` | 4 PASS |  | `run1-criteria/behaviour.log:232` |
| R40.9-2 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:622-625` | 4 PASS |  | `run1-criteria/behaviour.log:236` |
| R40.9-2 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:626-629` | 4 PASS |  | `run1-criteria/behaviour.log:240` |
| R40.9-3 D1 | 4 PASS | `p11:battery/full-log/behaviour.log:630-633` | 4 PASS |  | `run1-criteria/behaviour.log:244` |
| R40.9-3 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:634-637` | 4 PASS |  | `run1-criteria/behaviour.log:248` |
| UC-01 D1 | 4 PASS | `p11:final/run2/before-after.md:37` | 4 PASS |  | `run2-controls/behaviour.log:1` |
| UC-01 D2 | 4 PASS | `p11:battery/full-log/behaviour.log:730-733` | 4 PASS |  | `run2-controls/behaviour.log:5` |
| UC-01 D3 | 4 PASS | `p11:battery/full-log/behaviour.log:734-737` | 4 PASS |  | `run2-controls/behaviour.log:9` |
| UC-01 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:738-741` | 4 PASS |  | `run2-controls/behaviour.log:13` |
| UC-01 D5 | 4 PASS | `p11:battery/full-log/behaviour.log:742-745` | 4 PASS |  | `run2-controls/behaviour.log:17` |
| UC-02 D1 | 4 PASS | `p11:final/run2/before-after.md:38` | 4 PASS |  | `run2-controls/behaviour.log:21` |
| UC-02 D1 [trick-play-2x] | 4 PASS | `p11:final/run2/before-after.md:39` | 4 PASS |  | `run2-controls/behaviour.log:41` |
| UC-02 D2 | 4 PASS | `p11:battery/full-log/behaviour.log:750-753` | 4 PASS |  | `run2-controls/behaviour.log:25` |
| UC-02 D2 [trick-play-2x] | 4 PASS | `p11:battery/full-log/behaviour.log:770-773` | 4 PASS |  | `run2-controls/behaviour.log:45` |
| UC-02 D3 | 4 PASS | `p11:battery/full-log/behaviour.log:754-757` | 4 PASS |  | `run2-controls/behaviour.log:29` |
| UC-02 D3 [trick-play-2x] | 4 PASS | `p11:battery/full-log/behaviour.log:774-777` | 4 PASS |  | `run2-controls/behaviour.log:49` |
| UC-02 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:758-761` | 4 PASS |  | `run2-controls/behaviour.log:33` |
| UC-02 D4 [trick-play-2x] | 4 PASS | `p11:battery/full-log/behaviour.log:778-781` | 4 PASS |  | `run2-controls/behaviour.log:53` |
| UC-02 D5 | 4 PASS | `p11:battery/full-log/behaviour.log:762-765` | 4 PASS |  | `run2-controls/behaviour.log:37` |
| UC-02 D5 [trick-play-2x] | 4 PASS | `p11:battery/full-log/behaviour.log:782-785` | 4 PASS |  | `run2-controls/behaviour.log:57` |
| UC-05 D1 | 4 PASS | `p11:final/run2/before-after.md:42` | 4 PASS |  | `run5-uc05/behaviour.log:1` |
| UC-05 D1 [dismiss-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:882-885` | 4 PASS |  | `run5-uc05/behaviour.log:37` |
| UC-05 D1 [resume-at-734] | 4 PASS | `p11:final/run2/before-after.md:43` | 4 PASS |  | `run5-uc05/behaviour.log:21` |
| UC-05 D2 | 4 PASS | `p11:final/run2/before-after.md:44` | 4 PASS |  | `run5-uc05/behaviour.log:5` |
| UC-05 D2 [dismiss-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:886-889` | 4 PASS |  | `run5-uc05/behaviour.log:41` |
| UC-05 D2 [resume-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:870-873` | 4 PASS |  | `run5-uc05/behaviour.log:25` |
| UC-05 D3 | 4 PASS | `p11:final/run2/before-after.md:45` | 4 PASS |  | `run5-uc05/behaviour.log:9` |
| UC-05 D3 [dismiss-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:890-893` | 4 PASS |  | `run5-uc05/behaviour.log:45` |
| UC-05 D3 [resume-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:874-877` | 4 PASS |  | `run5-uc05/behaviour.log:29` |
| UC-05 D4 | 4 PASS | `p11:final/run2/before-after.md:46` | 4 PASS |  | `run5-uc05/behaviour.log:13` |
| UC-05 D4 [dismiss-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:894-897` | 4 PASS |  | `run5-uc05/behaviour.log:49` |
| UC-05 D4 [resume-at-734] | 4 PASS | `p11:battery/full-log/behaviour.log:878-881` | 4 PASS |  | `run5-uc05/behaviour.log:33` |
| UC-05 D5 | 4 PASS | `p11:battery/full-log/behaviour.log:862-865` | 4 PASS |  | `run5-uc05/behaviour.log:17` |
| UC-06 D1 | 4 PASS | `p11:final/run2/before-after.md:47` | 4 PASS |  | `run3-ucs/behaviour.log:1` |
| UC-06 D2 | 4 PASS | `p11:battery/full-log/behaviour.log:902-905` | 4 PASS |  | `run3-ucs/behaviour.log:5` |
| UC-06 D3 | 4 PASS | `p11:battery/full-log/behaviour.log:906-909` | 4 PASS |  | `run3-ucs/behaviour.log:9` |
| UC-06 D4 | 4 PASS | `p11:battery/full-log/behaviour.log:910-913` | 4 PASS |  | `run3-ucs/behaviour.log:13` |
| UC-06 D5 | 4 PASS | `p11:battery/full-log/behaviour.log:914-917` | 4 PASS |  | `run3-ucs/behaviour.log:17` |
| UC-07 legacy | 3 FAIL, 1 NOT_VERIFIABLE | `p11:final/run2/before-after.md:58` | 4 PASS |  | `run3-ucs/behaviour.log:21` |
| UC-07 legacy [pause-requests-nothing] | 3 FAIL, 1 NOT_VERIFIABLE | `p11:final/run2/before-after.md:59` | 4 PASS |  | `run3-ucs/behaviour.log:25` |
| UC-08 D1 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:60` | 4 PASS |  | `run3-ucs/behaviour.log:29` |
| UC-08 D2 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:61` | 4 PASS |  | `run3-ucs/behaviour.log:33` |
| UC-08 D3 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:62` | 4 PASS |  | `run3-ucs/behaviour.log:37` |
| UC-08 D4 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:63` | 4 PASS |  | `run3-ucs/behaviour.log:41` |
| UC-08 D5 | 1 NOT_VERIFIABLE, 3 PASS | `p11:final/run2/before-after.md:64` | 4 PASS |  | `run3-ucs/behaviour.log:45` |
| UC-11 D1 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:67` | 6 PASS |  | `run4-uc11/behaviour.log:1` |
| UC-11 D2 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:68` | 6 PASS |  | `run4-uc11/behaviour.log:7` |
| UC-11 D3 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:69` | 6 PASS |  | `run4-uc11/behaviour.log:13` |
| UC-11 D4 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:70` | 6 PASS |  | `run4-uc11/behaviour.log:19` |
| UC-11 D5 | 1 FAIL, 1 NOT_VERIFIABLE, 2 PASS | `p11:final/run2/before-after.md:71` | 6 PASS |  | `run4-uc11/behaviour.log:25` |
| UC-11 legacy | 3 FAIL, 1 NOT_VERIFIABLE | `p11:final/run2/before-after.md:72` | 4 PASS |  | `run4-uc11/behaviour.log:31` |
| UC-13 D1 | 4 PASS | `p11:final/run2/before-after.md:82` | 4 PASS |  | `run3-ucs/behaviour.log:49` |
| UC-13 D2 | 4 PASS | `p11:final/run2/before-after.md:83` | 4 PASS |  | `run3-ucs/behaviour.log:53` |
| UC-13 D3 | 1 FAIL, 3 PASS | `p11:final/run2/before-after.md:84` | 4 PASS |  | `run3-ucs/behaviour.log:57` |
| UC-13 D4 | 1 FAIL, 3 PASS | `p11:final/run2/before-after.md:85` | 4 PASS |  | `run3-ucs/behaviour.log:61` |
| UC-13 D5 | 4 PASS | `p11:final/run2/before-after.md:86` | 4 PASS |  | `run3-ucs/behaviour.log:65` |
| UC-14 D1 | 3 FAIL, 1 PASS | `p11:final/run2/before-after.md:87` | 4 PASS |  | `run3-ucs/behaviour.log:69` |
| UC-14 D2 | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:88` | 4 PASS |  | `run3-ucs/behaviour.log:73` |
| UC-14 D3 | 3 FAIL, 1 PASS | `p11:final/run2/before-after.md:89` | 4 PASS |  | `run3-ucs/behaviour.log:77` |
| UC-14 D4 | 3 FAIL, 1 PASS | `p11:final/run2/before-after.md:90` | 4 PASS |  | `run3-ucs/behaviour.log:81` |
| UC-14 D5 | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:91` | 4 PASS |  | `run3-ucs/behaviour.log:85` |
| UC-14 legacy | 2 FAIL, 2 PASS | `p11:final/run2/before-after.md:92` | 4 PASS |  | `run3-ucs/behaviour.log:89` |
| UC-17 D1 | 1 NOT_VERIFIABLE, 3 PASS | `p11:final/run2/before-after.md:98` | 4 PASS |  | `run3-ucs/behaviour.log:93` |
| UC-17 D2 | 1 NOT_VERIFIABLE, 3 PASS | `p11:battery/full-log/behaviour.log:1208-1211` | 4 PASS |  | `run3-ucs/behaviour.log:97` |
| UC-17 D3 | 1 NOT_VERIFIABLE, 3 PASS | `p11:battery/full-log/behaviour.log:1212-1215` | 4 PASS |  | `run3-ucs/behaviour.log:101` |
| UC-17 D4 | 1 NOT_VERIFIABLE, 3 PASS | `p11:battery/full-log/behaviour.log:1216-1219` | 4 PASS |  | `run3-ucs/behaviour.log:105` |
| UC-17 D5 | 1 NOT_VERIFIABLE, 3 PASS | `p11:battery/full-log/behaviour.log:1220-1223` | 4 PASS |  | `run3-ucs/behaviour.log:109` |
| UC-17 legacy | 3 FAIL, 1 NOT_VERIFIABLE | `p11:final/run2/before-after.md:99` | 4 PASS |  | `run3-ucs/behaviour.log:113` |
| UC-19 D1 | 1 FAIL, 1 NOT_VERIFIABLE, 3 PASS | `p11:final/run2/before-after.md:101` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:117` |
| UC-21 D1 | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:103` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:122` |
| UC-21 D1 [dismiss-then-rewind] | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:104` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:168` |
| UC-21 D1 [seek-to-1015] | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:105` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:145` |
| UC-21 D2 | 4 PASS | `p11:final/run2/before-after.md:106` | 4 PASS |  | `run3-ucs/behaviour.log:137` |
| UC-21 D2 [seek-to-1015] | 4 PASS | `p11:battery/full-log/behaviour.log:1312-1315` | 4 PASS |  | `run3-ucs/behaviour.log:160` |
| UC-21 D3 | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:107` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:127` |
| UC-21 D3 [dismiss-then-rewind] | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:108` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:173` |
| UC-21 D3 [seek-to-1015] | 1 NOT_VERIFIABLE, 4 PASS | `p11:battery/full-log/behaviour.log:1302-1306` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:150` |
| UC-21 D4 | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:109` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:132` |
| UC-21 D4 [dismiss-then-rewind] | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:110` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:178` |
| UC-21 D4 [seek-to-1015] | 1 NOT_VERIFIABLE, 4 PASS | `p11:battery/full-log/behaviour.log:1307-1311` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:155` |
| UC-21 D5 | 4 PASS | `p11:final/run2/before-after.md:111` | 4 PASS |  | `run3-ucs/behaviour.log:141` |
| UC-21 D5 [seek-to-1015] | 4 PASS | `p11:battery/full-log/behaviour.log:1316-1319` | 4 PASS |  | `run3-ucs/behaviour.log:164` |
| UC-22 D1 | 1 NOT_VERIFIABLE, 4 PASS | `p11:final/run2/before-after.md:112` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:183` |
| UC-22 D2 | 4 PASS | `p11:battery/full-log/behaviour.log:1350-1353` | 4 PASS |  | `run3-ucs/behaviour.log:198` |
| UC-22 D3 | 1 NOT_VERIFIABLE, 4 PASS | `p11:battery/full-log/behaviour.log:1340-1344` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:188` |
| UC-22 D4 | 1 NOT_VERIFIABLE, 4 PASS | `p11:battery/full-log/behaviour.log:1345-1349` | 1 NOT_VERIFIABLE, 4 PASS |  | `run3-ucs/behaviour.log:193` |
| UC-22 D5 | 4 PASS | `p11:battery/full-log/behaviour.log:1354-1357` | 4 PASS |  | `run3-ucs/behaviour.log:202` |
| UC-22 legacy | 4 FAIL | `p11:final/run2/before-after.md:113` | 4 PASS |  | `run3-ucs/behaviour.log:206` |
| UC-23 D1 | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:210` |
| UC-23 D2 | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:214` |
| UC-23 D3 | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:218` |
| UC-23 D4 | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:222` |
| UC-23 D5 | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:226` |
| UC-23 legacy | — | `(no job in phase 11)` | 4 PASS |  | `run3-ucs/behaviour.log:230` |


## What I did not verify

- The jobs outside D-7's set keep their phase-11 verdicts here only by the
  argument of ADR 0106; I ran none of them except the finding's four tests.
- The scan for stale `ad` labels is a heuristic (`ImportedMPD` in the
  candidate MPD); a vector writing a non-List alternative another way would
  escape it.
- Wall time compares with phase 11 only roughly: different job sets, and the
  ambient load (2.2–7.2 here; 3.2–30 in phase 11's run2) was not controlled.
