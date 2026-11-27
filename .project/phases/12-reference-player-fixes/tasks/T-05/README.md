# T-05 — Miswritten vectors say what the text dictates

**Result.** The three fixes of D-3 are in `spec-source/scenarios/UC-07.yaml`,
`UC-08.yaml`, `UC-11.yaml` and `UC-17.yaml`. On the touched jobs: the 29
NOT_VERIFIABLE "opportunity is ambiguous" are now judged (29 PASS), the 4 FAIL
UC-08 `beacons` and the 5 FAIL UC-11 `beacons` are gone (PASS), and UC-11 now
judges `clicks` and `destinations` (PASS). Each fix seen failing again when
undone. `check-scenarios.py`: the same 14 findings before and after (exit 2,
the stale hashes and UC-07 covers left for T-02). No fixture was wrong.

Not touched (as dispatched): UC-08's pause request time and UC-07 D1–D5 (T-02),
any `uc_sha256`, UC-11 `legacy` (no `clicks` added: K.6 "The click is inert";
the legacy Player fires none, so its `beacons` already pass).

## The values and where they come from

### 1. UC-08 D1–D4, the restored overlay's `mid`: 85 000 → 75 000

- Fixture `spec-source/examples/annex-h/H.4-1.xml`:
  `<Event presentationTime="15000" id="2">https://t.example.com/mid?cr=801</Event>`
  — 15 s of the candidate's presented time.
- `context/04` UC-08 D1 (line 961): "The overlay continues from where it was
  suspended — its slot window clock followed the primary timeline and froze
  during the pause."
- The candidate is presented 20 000–30 000 (10 s), suspended, restored at
  70 000 (the vector's own presentation): 15 s presented = 70 000 + 5 000 =
  **75 000**. Annex H.7 says the same in words, "Beacon `2` of 801 (15 s into
  the candidate)" (`sgai-spec.src.md` line 4267).
- Where 85 000 came from: the same H.7 row puts it at "5:25 | 65 s" (+20 s of
  session offset = 85 000). 5:25 is 25 s into the candidate, which contradicts
  its own "(15 s into the candidate)" and the fixture. Out-of-scope finding
  below; the vector follows the fixture and says so in a comment.

### 2. UC-11 D1–D5, the ClickThrough tracking

- Fixture `examples/annex-k/K.3-1.mpd`:
  `<svta:ClickThrough uri="https://brand-f.example.com/trial" trackingUris="https://t.example.com/click?cr=1101 https://verify.example.net/c?id=1101"/>`.
  `K.4-1.xml`: `<svta:ClickThrough uri="https://brand-g.example.com/menu"/>` (no tracking).
- Annex K.5 step 1 (`sgai-spec.src.md` line 4500): the Player "hands
  `https://brand-f.example.com/trial` to the device, and issues one GET to each
  of the two tracking URLs". Step 2 (line 4504): "The Player opens
  `https://brand-g.example.com/menu`; there is nothing to fire."
- `context/04` UC-11: "On activation the Player opens the ClickThrough
  destination and fires every associated click-tracking URL once"; K.7: the
  overlay "renders on D1, D3 and D4 … and not on D2 and D5; where it does not
  render there is nothing to click".
- Written with the format's `clicks` / `destinations` (README "The fields"):
  `clicks` = both URLs at 68 000 (the activation) on candidate `ad-1101`, all
  of D1–D5; `destinations` = 1101's at 68 000, plus 1102's at 984 000 on D1,
  D3, D4. With `clicks` present, the comparator judges those URLs there and not
  as beacons.

### 3. The opportunity's `scheme` (UC-07, 08, 11, 17)

Each Event@id `1` named with its EventStream's `@schemeIdUri`, read off the
fixture (no EventStream of these documents has a `@value`, so no `value`):

| Vector | Fixture | Opportunity → scheme |
|---|---|---|
| UC-07 | G.2-1.mpd l.11 | the insertion → `urn:mpeg:dash:event:alternativeMPD:insert:2025` |
| UC-08 | H.2-1.mpd l.10, 17 | overlay → `urn:svta:dash:sgai-overlay:2026`; pause → `urn:svta:dash:sgai-pause-trigger:2026` |
| UC-11 | K.2-1.mpd l.10, 17 | linear → `…alternativeMPD:insert:2025`; overlay → `…sgai-overlay:2026` |
| UC-17 | Q.2-1.mpd l.10, 18 | overlay → `…sgai-overlay:2026`; break → `…alternativeMPD:insert:2025` |

The comments that said "the vector cannot tell them apart" were updated.

## Evidence

All under `logs/`. Machine: 2 CPUs; `uptime` at start/end of each run in
`*/start.txt`, `*/end.txt`.

### Before (old vectors), live

```
python3 -B bin/check-dash-conformance.py --behaviour --only UC-07,UC-08,UC-11,UC-17 \
    --concurrency 2 --log-dir logs/before --save-raw $XDG_RUNTIME_DIR/cto/t05-…/before-raw.json
65 PASS, 22 FAIL, 29 NOT_VERIFIABLE        (load 5.5 → 9.8; wall 4534.7 s)
```

The 29 NV: every job of the four vectors, `selection`, e.g.
`selection[0]: event 1 (<ambiguous>) of examples/annex-k/K.2-1.mpd is in EventStreams of several schemes and the vector names none`.
The FAILs of this task:

```
FAIL UC-08 D1 beacons | expected: beacons[3] https://t.example.com/mid?cr=801 (@id 2) expected at 85000 (its ad observed from 70003, written 70000) | observed: observed at 74967; …
FAIL UC-08 D2 beacons | … expected at 85000 (its ad observed from 70068 …) | observed: observed at 75026; …
FAIL UC-08 D3 beacons | … expected at 85000 (its ad observed from 70015 …) | observed: observed at 75018; …
FAIL UC-08 D4 beacons | … expected at 85000 (its ad observed from 70001 …) | observed: observed at 74994; …
FAIL UC-11 D1 beacons | expected: (see log) | observed: unexpected beacon https://t.example.com/click?cr=1101 at 68044; unexpected beacon https://verify.example.net/c?id=1101 at 68045
FAIL UC-11 D2..D5 beacons | (the same two, at 68011–68118)
```

Other FAILs, not this task's: UC-07 D1–D5 and [pause-requests-nothing] D1–D5
`requests` (10, T-02), UC-08 D1/D2 `presentation`, UC-17 D1 `beacons`
(classified below).

### After, the same record re-compared (`--replay`, vectors as committed)

```
python3 -B bin/check-dash-conformance.py --behaviour --replay …/before-raw.json --log-dir logs/replay-new
113 PASS, 13 FAIL
```

0 NOT_VERIFIABLE; the 13 FAIL are the 10 UC-07 `requests` (T-02) and the 3
out-of-scope ones above. Every `selection` of the 29 jobs PASS; UC-08 D1–D4
`beacons  5 beacon(s) as expected`; UC-11 D1–D5 `beacons`, `clicks` (`2
click-tracking fire(s) as expected`) and `destinations` (`2`, or `1` on D2/D5)
PASS. Lines: `logs/replay-new/behaviour.log`.

### After, live (new vectors)

```
python3 -B bin/check-dash-conformance.py --behaviour --only UC-08,UC-11,UC-17 --concurrency 2 --log-dir logs/after
75 PASS, 3 FAIL                            (load 8.5 → 3.0; wall 3721.8 s)
FAIL UC-08 D1 presentation | … observed a change at 30460 from pause-fullscreen [primary (paused)] to pause-fullscreen [ad …H.5-1.xml:#1 option #1] …
FAIL UC-08 D2 presentation | … observed a change at 30308 from overlay-lower-third […] to pause-fullscreen […] … none observed within 250 …
FAIL UC-17 D1 beacons | expected: beacons[2] https://t.example.com/complete?cr=1701 (@id 3) expected at 100000 | observed: observed at 100660; …
```

No NOT_VERIFIABLE; no FAIL in `selection`, UC-08/UC-11 `beacons`, `clicks`,
`destinations`. UC-07 was not re-run live: its only change is the `scheme`,
judged by the replay above (and its D1–D5 go away with T-02).

**The 3 remaining FAILs are unstable (load), not this task's.** They are in
fields this task did not touch, failed also before, with different numbers
(UC-08 pause ad 273/572 ms late before, 460/308 after; UC-17 `complete` 2 469
ms late before, 660 after), and pass alone:

```
python3 -B bin/check-dash-conformance.py --behaviour --only UC-08 --class D1,D2 --concurrency 1 --log-dir logs/alone/uc08
8 PASS        exit 0; wall 204.8 s
python3 -B bin/check-dash-conformance.py --behaviour --only UC-17 --class D1 --concurrency 1 --log-dir logs/alone/uc17
4 PASS        exit 0; wall 113.4 s
```

(load 2.96 → 2.07.) Phase 11 already recorded UC-08 D2 `presentation` failing
under load only (`battery-final.md`, "One observation outside the totals").

### Mutations (each fix undone, the same record replayed)

| Mutation | Result | Log |
|---|---|---|
| m1: UC-08 `mid` back to 85000 | 109 PASS, 17 FAIL: UC-08 D1–D4 `beacons` "expected at 85000 … observed at 74967 / 75026 / 75018 / 74994" | `logs/mutations/m1-uc08-mid-85000*` |
| m2: every `scheme` removed | 84 PASS, 13 FAIL, **29 NOT_VERIFIABLE** (the 29 back) | `logs/mutations/m2-no-scheme*` |
| m3: UC-17 schemes swapped (overlay ↔ insertion) | 107 PASS, 19 FAIL: UC-17 D1–D5 and legacy `selection` | `logs/mutations/m3-uc17-schemes-swapped*` |
| m4: UC-11 without `clicks`/`destinations` | 98 PASS, 18 FAIL: UC-11 D1–D5 `beacons` "unexpected beacon https://t.example.com/click?cr=1101 at 68044; …" (the old FAIL) | `logs/mutations/m4-uc11-no-clicks*` |
| m5: UC-11 one click-tracking URL dropped | 108 PASS, 18 FAIL: UC-11 D1–D5 `clicks` "unexpected click-tracking https://verify.example.net/c?id=1101 at 68045" | `logs/mutations/m5-uc11-one-click-dropped*` |

After the mutations the four files were restored and `cmp`'d equal to the
edited versions.

### check-scenarios

```
python3 bin/check-scenarios.py       # before: logs/check-scenarios-before.txt; after: logs/check-scenarios-after.txt
22 vectors of 23 use cases; 14 findings; without a vector: UC-23
exit 2
```

The findings, minus the `no executor` lines, are identical before and after
(`diff` empty): S-HASH UC-05/06/07/21/22, S-CARRIER R13.7 UC-06/21/22, S-COVER
UC-07 D1–D5, S-COVER UC-23.

Its instrument, checked: a wrong click URL in UC-11 gives `S-REF UC-11
outcomes.D1.clicks[1]: url https://verify.example.net/c?id=9999 is not one of
the ClickThrough's @trackingUris` (×5). A bogus `scheme` in UC-17
(`urn:example:bogus`) gives **no finding** (`logs/check-scenarios-mutation-bogus-scheme.txt`):
S-REF does not check that an opportunity's `scheme` exists in its fixture.

## Out-of-scope findings

1. **Annex H.7, `sgai-spec.src.md` line 4267**: "| 5:25 | 65 s | Beacon `2` of
   801 (15 s into the candidate). |" — 5:25 / 65 s is 25 s into the candidate;
   15 s is 5:15 / 55 s, as H.4-1's `presentationTime="15000"` says. For the v13
   (spec-source is not touched in this phase).
2. **`check-scenarios.py` S-REF does not check `scheme`/`value`** of an
   opportunity against its fixture (bogus scheme passes). A wrong scheme
   only shows at `--behaviour` (m3).
3. **Unstable under load**: UC-08 D1/D2 `presentation` (pause ad 300–570 ms
   late after the pause) and UC-17 D1 `beacons` (`complete` 660–2 469 ms late)
   at load 8–10; PASS alone. For T-07.
