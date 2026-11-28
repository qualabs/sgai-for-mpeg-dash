# T-08 follow-up — the five vectors with a stale `ad`, and the check that catches them

**Conclusion.** The five behaviour tests T-08 found writing a non-List
alternative MPD as `ad` (R4.8, R20.1-7, R20.3-2, R30.2, R40.3-1) now write it
`{element: alternative, document}` in `presentation` and `{document, layout:
linear}` in `selection`, with the header note R40.6 carries; nothing else in
them changed (no times, no hashes). Their criteria's tests, run on the
reference: **52 PASS, 0 FAIL** (13 tests × 4 fields). The cause is closed at
the instrument: S-REF in `bin/check-scenarios.py` (shared with
`bin/check-behaviour.py`) now finds an `ad` — shown, or a `presented`
candidate — whose candidate is in an MPD that is not a List MPD. On the
pre-edit tree it finds exactly the five vectors (10 findings, one in
`selection` and one in `presentation` each) and no UC vector; after the edit,
0 on every vector.

## The rule

`is_alternative_mpd(d)`: the fixture's root is an `MPD`, its declared class
is not `list-mpd`, and its `MPD@type` is not `list`. That is the test
`bin/conformance/extract.py` deduces the class by and
`reference-player/src/sgai-linear.js` branches on (`type === 'list'`). The
same predicate now backs the existing converse rule (an `alternative` must
name such an MPD). A `background` and a beacon's `candidate` are not judged.
Written in `--help` (S-REF) and in `spec-source/scenarios/README.md`
(`presentation`).

Why not "no `ImportedMPD`" (the T-08 scan's heuristic): the empty List MPD of
§5.2.3 (`examples/chapter-5/5.2.3-1.mpd`, used by R30.2) has none and is a List
MPD.

## Before / after

Pre-edit tree = a detached worktree at `d9fe4d5`, checked with the new script:

```
python3 bin/check-behaviour.py --source <wt>/spec-source --context <wt>/context   # exit 1
S-REF	R20.1-7.yaml	outcomes.D1.selection[0].presented[0].candidate: a candidate of behaviour/fixtures/R20.1/r20-1-7-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R20.1-7.yaml	outcomes.D1.presentation[1].shows[0].candidate: a candidate of behaviour/fixtures/R20.1/r20-1-7-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R20.3-2.yaml	outcomes.D1.selection[0].presented[0].candidate: a candidate of behaviour/fixtures/R20.3/r20-3-2-replace-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R20.3-2.yaml	outcomes.D1.presentation[0].shows[0].candidate: a candidate of behaviour/fixtures/R20.3/r20-3-2-replace-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R30.2.yaml	outcomes.D1.selection[0].presented[0].candidate: a candidate of behaviour/fixtures/R30.2/alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R30.2.yaml	outcomes.D1.presentation[2].shows[0].candidate: a candidate of behaviour/fixtures/R30.2/alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R4.8.yaml	outcomes.D1.selection[0].presented[0].candidate: a candidate of behaviour/fixtures/R4.8/alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R4.8.yaml	outcomes.D1.presentation[1].shows[0].candidate: a candidate of behaviour/fixtures/R4.8/alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R40.3-1.yaml	outcomes.D1.selection[0].presented[0].candidate: a candidate of behaviour/fixtures/R40.3/r40-3-1-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)
S-REF	R40.3-1.yaml	outcomes.D1.presentation[1].shows[0].candidate: a candidate of behaviour/fixtures/R40.3/r40-3-1-alt.mpd, an alternative MPD that is not a List MPD; it is `{element: alternative, document}` in presentation and `{document, layout}` in selection (ADR 0097)

python3 bin/check-scenarios.py --source <wt>/spec-source --context <wt>/context   # exit 0
23 vectors of 23 use cases; 0 findings; without a vector: none
```

The old script (before the rule) on the live tree, still at `d9fe4d5`: `check-behaviour.py`
exit 0, `0 findings` — the blindness this closes.

After the vector edits, live tree:

```
python3 bin/check-behaviour.py   # exit 0
population 82 (from the level-2 catalogue): 66 with a test, 16 NOT_VERIFIABLE in index.yaml, 0 uncovered; 0 findings
python3 bin/check-scenarios.py   # exit 0
23 vectors of 23 use cases; 0 findings; without a vector: none
```

## The tests of the rule, and the rule broken on purpose

`bin/test_check_scenarios.py` → `AdInAnAlternativeMpd`: planted on UC-14 (its
slate N.4-1.mpd rewritten as `ad` candidates: one S-REF per rewritten item),
the real case (R4.8 as committed is clean; rewritten the old way, 2 S-REF), a
List MPD candidate (A.3-1) clean, UC-14's OverlayList `ad`s clean, and the
predicate by type and by class.

Scoped mutations of `bin/check-scenarios.py` (restored after; `cmp` equal),
running `AdInAnAlternativeMpd` + `AlternativeElement` (11 tests):

| Mutation | Result |
|---|---|
| M1 the new finding never fires | FAILED (2): planted_on_uc14, the_real_case_r48 |
| M2 `MPD@type="list"` ignored | FAILED (1): list_mpd_by_type_or_class |
| M3 declared `list-mpd` ignored | FAILED (1): list_mpd_by_type_or_class |
| M4 any root counts as an MPD | FAILED (5): resolution_document_candidate_is_clean, list_mpd_by_type_or_class, and 3 of AlternativeElement |
| M5 shown `ad` not judged | FAILED (2): planted_on_uc14, the_real_case_r48 |
| M6 `selection` not judged | FAILED (2): planted_on_uc14, the_real_case_r48 |

## The run

```
python3 bin/check-dash-conformance.py --behaviour --only R4.8,R20.1,R20.3,R30.2,R40.3 \
  --concurrency 1 --log-dir .project/phases/12-reference-player-fixes/tasks/T-08/followup/logs/
52 PASS
exit 0; wall 152.6 s; 5 note(s) in the log; full log: .project/phases/12-reference-player-fixes/tasks/T-08/followup/logs/behaviour.log
```

`uptime`, start → end:

```
2026-11-28T17:48:26-03:00
 17:48:26 up 15 days, 23:43,  0 users,  load average: 5.52, 4.52, 4.48
2026-11-28T17:50:59-03:00
 17:50:59 up 15 days, 23:46,  0 users,  load average: 5.95, 5.10, 4.71
```

Per job (`logs/behaviour.log`), the five edited:

```
PASS            R4.8 D1                      requests      1 request(s) as expected
PASS            R4.8 D1                      selection     1 opportunit(y/ies) as expected
PASS            R4.8 D1                      presentation  3 segment(s) as expected; startup 388 before the first frame
PASS            R4.8 D1                      beacons       2 beacon(s) as expected
PASS            R20.1-7 D1                   requests      2 request(s) as expected
PASS            R20.1-7 D1                   selection     1 opportunit(y/ies) as expected
PASS            R20.1-7 D1                   presentation  2 segment(s) as expected; startup 280 before the first frame
PASS            R20.1-7 D1                   beacons       1 beacon(s) as expected
PASS            R20.3-2 D1                   requests      1 request(s) as expected
PASS            R20.3-2 D1                   selection     1 opportunit(y/ies) as expected
PASS            R20.3-2 D1                   presentation  1 segment(s) as expected; startup 405 before the first frame
PASS            R20.3-2 D1                   beacons       1 beacon(s) as expected
PASS            R30.2 D1                     requests      2 request(s) as expected
PASS            R30.2 D1                     selection     1 opportunit(y/ies) as expected
PASS            R30.2 D1                     presentation  4 segment(s) as expected; startup 287 before the first frame
PASS            R30.2 D1                     beacons       1 beacon(s) as expected
PASS            R40.3-1 D1                   requests      2 request(s) as expected
PASS            R40.3-1 D1                   selection     1 opportunit(y/ies) as expected
PASS            R40.3-1 D1                   presentation  3 segment(s) as expected; startup 322 before the first frame
PASS            R40.3-1 D1                   beacons       1 beacon(s) as expected
```

The other eight tests of those criteria (R20.1-1..6, R20.3-1, R40.3-2): 4 PASS
each. T-08's `logs/extra-alternative-scan` had these four criteria at 40 PASS,
8 FAIL; R4.8 at 2 PASS, 2 FAIL.

## Suite

```
for t in bin/test_*.py; do
  uv run -q --no-project --with lxml==6.1.3 --with pyyaml==6.0.3 \
    --with jsonschema==4.25.1 python3 "$t" || echo "FAIL $t"
done
suite rc=0
30
test_apply_spec_patch.py: Ran 35 tests in 2.756s OK 
test_assemble_spec.py: Ran 15 tests in 6.361s OK 
test_behaviour_compare.py: Ran 161 tests in 0.328s OK 
test_behaviour_harness.py: Ran 104 tests in 7.072s OK 
test_behaviour_opt_in.py: Ran 11 tests in 6.559s OK 
test_behaviour_summary.py: Ran 15 tests in 0.001s OK 
test_check_behaviour.py: Ran 62 tests in 118.791s OK 
test_check_context_interfaces.py: Ran 19 tests in 1.394s OK 
test_check_incremental.py: Ran 15 tests in 0.119s OK 
test_check_promotable_conformance.py: Ran 5 tests in 0.651s OK 
test_check_promotable_flags.py: Ran 1 test in 0.000s OK 
test_check_scenarios.py: Ran 89 tests in 71.829s OK 
test_check_trace.py: Ran 38 tests in 0.742s OK 
test_compare_candidates.py: Ran 11 tests in 1.062s OK 
test_conformance_core.py: Ran 9 tests in 1.223s OK 
test_conformance_dash.py: Ran 6 tests in 0.728s OK 
test_conformance_players.py: Ran 6 tests in 22.448s OK 
test_conformance_source.py: Ran 32 tests in 8.536s OK 
test_conformance_spec.py: Ran 63 tests in 5.335s OK 
test_gen_syntax_tables.py: Ran 37 tests in 5.136s OK 
test_lint_spec.py: Ran 32 tests in 1.676s OK 
test_measure_run.py: Ran 4 tests in 0.457s OK 
test_name_candidates.py: Ran 22 tests in 1.762s OK 
test_promote.py: Ran 6 tests in 0.041s OK 
test_reference_legacy.py: Ran 14 tests in 0.486s OK 
test_step_inputs.py: Ran 8 tests in 0.080s OK 
test_strip_legacy_annotations.py: Ran 9 tests in 2.369s OK 
test_validate.py: Ran 34 tests in 9.914s OK 
test_validation_summary.py: Ran 13 tests in 0.670s OK 
test_walk_batches.py: Ran 9 tests in 0.009s OK 

```

## Not verified

- The rule does not judge `background` elements nor a beacon's `candidate`; a
  non-List alternative written there would pass.
- A UC vector with the stale form would be found by the same code (shared
  `check_refs`), but no UC vector has one, so on the live tree that path is
  shown only by the planted UC-14 test.
