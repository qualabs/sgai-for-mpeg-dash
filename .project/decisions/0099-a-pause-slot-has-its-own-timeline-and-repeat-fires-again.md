---
id: "0099"
title: A pause slot has its own timeline, and each repeat pass fires its beacons again
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0099: A pause slot has its own timeline, and each repeat pass fires its beacons again

## Context

Spec §3.1: *"For a pause slot it is the timeline of the pause ad itself, which advances while the pause ad plays … In every case it advances at the playback speed of the primary content (§4.5.12)."* An image or HTML has no timeline of its own, and in pause the primary is still: the rule does not say what its beacons and `dismissAfter` are measured on, and "at the playback speed of the primary" makes no sense with the primary paused. R32.1 `repeat` (*"the sequence is presented again from the start"*) does not say whether beacons fire again.

## Decision

1. Spec §3.1, pause part, becomes: *"For a pause slot it is the timeline of the pause ad itself, which advances while the pause ad is on screen even though the primary content's presentation time is frozen (§4.5.10). A pause ad with no media timeline of its own (an image, an HTML document) gets one from the Player: it starts at zero when the ad is first rendered and advances at the rate of the wall clock while the ad stays on screen. For a linear or an overlay slot it advances at the playback speed of the primary content (§4.5.12); a pause slot advances at normal speed, since the primary content is paused."* In `context/03`: a closing sentence in R16's introduction and a new Player criterion, **R16.3** (R16.2 is retired), saying the same for a pause ad with no media timeline.
2. R32.1 `repeat` adds *"each pass is a new presentation of each candidate, and its beacons fire again"*; PLY-65 likewise.
3. A worked example: one image candidate with `@duration` (30 s) and `onExhausted="repeat"` covering the whole pause, beacons per pass, the last pass cut on resume (R13.3). It goes to UC-05 in `context/04` as a `repeat` variant; the v13 writes it into Annex E as a variant of E.7.

For a sequence of candidates: one continuous timeline per slot, made of one stretch per ad, starting at zero when the slot's first ad renders and continuing through the sequence and the `repeat` passes. An ad's beacons are measured from the start of its stretch; `dismissAfter` on the continuous line, since it belongs to the slot (PLY-74: *"from the moment the slot begins rendering"*).

## Consequences

- `spec-source/` is not touched in this phase (ADR 0104): the exact §3.1 and PLY-65 text goes to `roadmap/major-build-v13` as decided text for the build.
- Tests: an image pause ad with a 2 s beacon fires it 2 s after render with the primary at 2x; `repeat` over two passes fires beacons once per pass and cuts the last on resume; a two-image sequence measures the second ad's beacon from its render and `dismissAfter` from the first's.
- The reference (`sgai-nonlinear.js:717`) must not advance a pause slot's wall clock by the primary's `playbackRate`, and `repeat` must open a new presentation per pass (T-03).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-12.
