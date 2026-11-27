---
id: "0088"
title: R12.5 squeezeback sizes are explicit rectangles per token, read as area
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0088: R12.5 squeezeback sizes are explicit rectangles per token, read as area

## Context

R12.5 in `context/03` says *"the upper-left 60% of the frame"*, *"the centre-left 25% of the frame"* and *"the centre 60% of the frame"*: neither area nor side, nor where the double box goes. No FAIL: the reference (`sgai-compositor.js:39`, *"read as AREA … sqrt(0.60) = 77.46%"*) and R12.5-1/R27.1 read area, marked `[inferred]`. The source is the final IAB *Ad Format Guidelines for Digital Video and CTV* (`v2.0.md`, final since 2026-07-22), whose line 121 says *"L-Shape - The content will take up 60% of the 1920 x 1080 screen…"* and *"Double Box Video - Each box … 25%"*, with no area, side or coordinates. The IAB landing videos (1920×1080), measured, give the area reading; they are illustrative, not normative.

## Decision

Explicit rectangles per token, with the values of the area reading, each value with its reference and where it comes from (x, y, width, height in % of the viewport):

- `squeezeback-l-shape-upper-left`: 0, 0, 77.46, 77.46 (√0.60);
- double box: 0, 25, 50, 50 and 50, 25, 50, 50 (√0.25 = 50%);
- `squeezeback-frame`: 11.27, 11.27, 77.46, 77.46 (centred, √0.60).

The measured Frame (≈ 52%) differs from the text's 60%; the text is followed and the difference noted.

## Consequences

- The R12.5 table in `context/03` changes (T-01), citing `v2.0.md` pinned to a commit (T-09, ADR 0105); R12.5-1 and R27.1 lose `[inferred]` (T-02).
- The reference does not change, except adding the frame once its token exists (Y-1).
- Rejected: "area" in the header with no coordinates (leaves the placement inferred); "side" (changes the reference and the tests, and still does not fix where the double box goes).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-1.
