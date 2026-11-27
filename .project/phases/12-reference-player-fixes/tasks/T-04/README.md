# T-04 — Legacy is a Player of the 6th edition (D-1)

**Conclusion.** The `legacy` class now runs the pinned dash.js 5.3.0 with the
reference's skeleton and only its linear family (`sgai-linear.js`), every
`svta` construct ignored. **5 of the 6 legacy jobs PASS** (phase 11: all 6
FAIL, 18 FAIL in total). **UC-14 legacy** still FAILs, for another reason:
the legacy Player now plays the slate (event 31, a `ReplacePresentation`),
and the vector writes the slate as `shows: []` because the format has no
element for it (the `alternative` element of N-10, another task). The three
mutations of the battery go red as asked, and so do the 8 mutations of the
unit tests. The `sgai` regression sample gives the phase-11 verdict on every
job. Code: commit `fa11bff`.

## What changed

| File | Change |
|---|---|
| `reference-player/src/sgai-reference.js` | `new SgaiReference({..., legacy})`: with `legacy: true` it constructs only the families with `static sixthEdition = true` and no compositor, and exposes `ref.legacy`; it logs the families it built (`families`). With `legacy` false or absent it builds exactly what it built before |
| `reference-player/src/sgai-linear.js` | `static sixthEdition = true`; `clickOf()` returns null for `ref.legacy`, so `svta:ClickThrough` (the file's only `svta` construct) is ignored. No other behaviour change |
| `bin/players/adapters/sgai.js` | `mode: 'legacy'` builds the reference with `legacy: true`, a profile with no class or capability, and nothing disclosed; viewer actions go through `ref.act` (a pause during the break pauses the break). dash.js errors still go to the harness log as before |
| `bin/conformance/behaviour.py` | one docstring (`legacy` no longer runs dash.js "as is"); no code |
| `bin/test_reference_legacy.py` | 14 tests (node, stubbed page): the skeleton's filter (legacy, sgai, absent, a marker that is not `true`), no compositor, a pause reaching the primary and not a non-linear family, which real family is `sixthEdition`, the ClickThrough switch, what the adapter passes per mode, and the job behaviour.py builds per class |

Not changed: level 3a (`run.mjs`, the `dashjs` and `shaka` adapters), the
vectors and `spec-source/`. The family files are still all loaded on the
page (sgai-reference.js loads them before the adapter is configured); a family
that is not constructed has no behaviour, which is what the mutations below
measure.

## The 6 legacy jobs

```
python3 bin/check-dash-conformance.py --behaviour --only UC-07,UC-11,UC-14,UC-17,UC-22 \
  --class legacy --concurrency 2 --log-dir $D/legacy-after
```

```
 14:33:30 up 14 days, 20:28,  0 users,  load average: 1.31, 1.32, 1.31
18 PASS, 2 FAIL, 4 NOT_VERIFIABLE
FAIL UC-14 legacy selection | expected: (see log) | observed: ad presented for an opportunity the vector does not list: event 31 (urn:mpeg:dash:event:alternativeMPD:replace:2025) of examples/annex-n/N.2-1.mpd (linear [ad examples/annex-n/N.4-1.mpd:slate optio...
FAIL UC-14 legacy presentation | expected: presentation[1] 60000..90000 expected none [nothing] | observed: observed linear [ad examples/annex-n/N.4-1.mpd:slate option null] from 60013 to 90000 [startup 1746; observed: 0..60013 none [primary] from 2640005; 60013..90000 linear [ad examples/annex-n/N.4-1.m...
exit 1; wall 1140.5 s
EXIT 1
 14:52:31 up 14 days, 20:47,  0 users,  load average: 3.45, 3.21, 2.59
```

Per job (full log: [`logs/legacy-after.log`](logs/legacy-after.log)); before
is phase 11 (`11-reference-player/tasks/T-09/final/run2/before-after.md`):

| Job | Phase 11 | Now |
|---|---|---|
| UC-07 legacy | 3 FAIL, 1 NV | 3 PASS, 1 NV |
| UC-07 legacy [pause-requests-nothing] | 3 FAIL, 1 NV | 3 PASS, 1 NV |
| UC-11 legacy | 3 FAIL, 1 NV | 3 PASS, 1 NV |
| UC-14 legacy | 2 FAIL, 2 PASS | 2 FAIL (selection, presentation), 2 PASS |
| UC-17 legacy | 3 FAIL, 1 NV | 3 PASS, 1 NV |
| UC-22 legacy | 4 FAIL | 4 PASS |

The `NOT_VERIFIABLE` selection of UC-07, 11 and 17 is the vector's: "event 1
(<ambiguous>) … is in EventStreams of several schemes and the vector names
none". It was NV in phase 11 too.

UC-14 legacy: `requests` went from FAIL to PASS (the slate is now fetched);
`selection` and `presentation` FAIL because the slate is presented as a linear
ad and the vector writes it as nothing. `context/04` UC-14: "**Legacy
Player** — plays the slate, ignores the window it does not recognise". The
Player does what `context/04` says; the vector cannot write it.

## Mutations

### Battery (each with `--reference` on a copy of `reference-player/src/`, the repo untouched)

| Mutation | Jobs | Result |
|---|---|---|
| M1: legacy constructs every family and the compositor (the non-linear family in) | UC-11 legacy | **FAIL** `requests`: `unexpected request https://aps.example.com/nl/overlay?s=15&e=3&sgai-allowed-layouts=overlay-corner at 919984` |
| M2: the linear family reads `svta:ClickThrough` in legacy | UC-11 legacy | **FAIL** `beacons`: `unexpected beacon https://t.example.com/click?cr=1101 at 68033; unexpected beacon https://verify.example.net/c?id=1101 at 68033` |
| M3: the linear family is not `sixthEdition` (legacy without it) | the 6 legacy jobs | **18 FAIL, 2 PASS, 4 NV — all 6 jobs FAIL**, the same 18 FAILs as phase 11 (`requests[0] … not observed` in each) |

```
M1  2 PASS, 1 FAIL, 1 NOT_VERIFIABLE   exit 1; wall 1047.3 s
M2  2 PASS, 1 FAIL, 1 NOT_VERIFIABLE   exit 1; wall 1047.5 s
M3  2 PASS, 18 FAIL, 4 NOT_VERIFIABLE  exit 1; wall 1131.4 s
```

Logs: [`logs/M1-nonlinear.log`](logs/M1-nonlinear.log),
[`logs/M2-click.log`](logs/M2-click.log),
[`logs/M3-nolinear.log`](logs/M3-nolinear.log). In M1 the overlay window was
requested but not shown (`presentation` PASS): the legacy profile has no
capabilities. The request alone is what makes it red.

### Unit tests (`bin/test_reference_legacy.py` on a copy of the tree, one break at a time)

```
U1 legacy builds every family: exit 1 :: FAIL: test_legacy_constructs_only_the_sixth_edition_families | FAIL: test_legacy_pause_reaches_the_primary_not_a_non_linear_family | FAIL: test_the_families_built_are_logged | FAILED (failures=3)
U2 legacy builds the compositor: exit 1 :: FAIL: test_legacy_has_no_compositor | FAILED (failures=1)
U3 linear reads ClickThrough in legacy: exit 1 :: FAIL: test_linear_ignores_the_clickthrough_only_in_legacy | FAIL: test_the_list_mpd_reads_its_click_through_the_switch | FAILED (failures=2)
U4 linear not sixthEdition: exit 1 :: FAIL: test_only_the_linear_family_is_sixth_edition | FAILED (failures=1)
U5 adapter passes legacy false: exit 1 :: FAIL: test_legacy_builds_the_reference_as_legacy | FAILED (failures=1)
U6 adapter discloses capabilities in legacy: exit 1 :: FAIL: test_legacy_builds_the_reference_as_legacy | FAILED (failures=1)
U7 adapter legacy act bypasses ref: exit 1 :: FAIL: test_legacy_actions_go_through_the_reference | FAILED (failures=1)
U8 job mode always sgai: exit 1 :: FAIL: test_legacy_job | FAILED (failures=1)
```

No break stayed green.

## Regression sample, `sgai` mode

```
python3 bin/check-dash-conformance.py --behaviour --only UC-01,UC-02,UC-11,UC-22,R34.6 \
  --class D1 --concurrency 2 --reference <git archive of fa11bff's reference-player/src>
```

```
 15:29:51 up 14 days, 21:25,  0 users,  load average: 1.64, 2.41, 3.12
30 PASS, 1 FAIL, 2 NOT_VERIFIABLE
FAIL UC-11 D1 beacons | expected: (see log) | observed: unexpected beacon https://t.example.com/click?cr=1101 at 68065; unexpected beacon https://verify.example.net/c?id=1101 at 68066
exit 1; wall 1089.3 s; 3 note(s) in the log
EXIT 1
 15:48:00 up 14 days, 21:43,  0 users,  load average: 4.54, 3.48, 3.28
```

| Job | Phase 11 | Now |
|---|---|---|
| UC-01 D1 | 4 PASS | 4 PASS |
| UC-02 D1 | 4 PASS | 4 PASS |
| UC-02 D1 [trick-play-2x] | 4 PASS | 4 PASS |
| UC-11 D1 | 1 FAIL (beacons), 1 NV, 2 PASS | 1 FAIL (beacons, same click beacons), 1 NV, 2 PASS |
| UC-22 D1 | 1 NV, 4 PASS | 1 NV, 4 PASS |
| R34.6 D1, R34.6-2 D1, R34.6-3 D1 | 4 PASS each | 4 PASS each |

Log: [`logs/sgai-regression.log`](logs/sgai-regression.log).

## Checked against an independent source: UC-22 legacy

The vector's legacy outcome: primary from `1190000` until 30 000, the linear
ad `ad-201` (B.3-1) from 30 000 to 60 000, the primary from `1220000` after,
event 1 (the overlay window) `ignored`, the break's 5 beacons. `context/04`
UC-22 dictates it:

- "At 20:20 the programme carries an inherited linear insertion
  (`InsertPresentation`, UC-02) of 30 s." — play starts at 19:50
  (`play_from: 1190000`), so the break is at session 30 000 and lasts 30 s
  (`B.3-1.mpd` and `B.4-1.mpd`: `duration="PT30S"`).
- "an insertion resumes the programme where it stopped (`RT = PRTA`,
  §5.16.2.2, Table 57)" — the primary returns at `from: 1220000`, 20:20.
- "**Legacy Player** — plays the break and ignores the window (UC-07)." —
  event 1 `ignored`, no request for the overlay.

The run gives `4 PASS` on that job.

## Suite

```
for t in bin/test_*.py; do uv run -q --no-project --with lxml==6.1.3 --with pyyaml==6.0.3 \
  --with jsonschema==4.25.1 python3 "$t" || echo "FAIL $t"; done
```

```
FAIL bin/test_check_behaviour.py   Ran 62 tests  FAILED (failures=43)
FAIL bin/test_check_scenarios.py   Ran 56 tests  FAILED (failures=32)
files 30 failed 2
```

Both fail identically at `34ba2da`, the commit before this task's (a detached
worktree, same command): `FAILED (failures=43)` and `FAILED (failures=32)`.
Every failure carries the same extra finding, which the tests do not expect:
`B-HASH R4.5` (77 times), `S-HASH UC-05` (56), `S-COVER UC-23` (1), i.e. the
vectors and tests whose hash went stale with T-01's `context/` changes (D-5).
Nothing of this task touches them. The other 28 files exit 0, including
`test_reference_legacy.py` (14 tests OK).

## What was not verified

- The ADR of D-1 that TASKS.md's definition of done asks for: not written,
  `.project/decisions/` was outside this task's files.
- UC-14 legacy PASS: depends on the vector being able to write the slate
  (N-10, another task).
- `sgai` mode beyond the regression sample (D1 only; the other classes and
  UCs were not re-run).
