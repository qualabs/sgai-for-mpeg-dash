# T-03 — The reference follows each decided reading

(in progress; results below are filled as the runs finish)

Runs: `run.sh NAME [--reference DIR] [--class C] SELECTOR`, one at a time,
`--concurrency 1`, summary in `logs/NAME.txt` (with `uptime` before and
after), full log in `logs/NAME/behaviour.log`. Every run used a frozen copy
of `reference-player/src/` under `$XDG_RUNTIME_DIR/cto/` (`--reference`):
`head` = HEAD before T-03 (2513984), `final` = after the last code commit
(c072962), `mut/<change>` = `final` with that one change reversed
(`git diff <commit>^ <commit> -- reference-player/src | patch -R`).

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
