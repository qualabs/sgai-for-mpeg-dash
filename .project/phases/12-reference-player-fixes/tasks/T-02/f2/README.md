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
