---
id: "0093"
title: An event at the end of its Period still fires
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0093: An event at the end of its Period still fires

## Context

MPEG-DASH 6th edition §5.10.2.1: *"Events shall terminate at the end of a Period"*; A.13.7 dispatches *"at the presentation time of the corresponding media sample"*, and at the end there is no sample. `context/05` puts the `complete` at 15000 in a 15 s Period. The `complete` of every ad converted from VAST falls on that boundary, and a Player may never fire it. No FAIL (the reference uses `≤`); the non-linear case is already resolved.

## Decision

Option A, with a note, no WG. Exact text for `context/03`:

> **R1.8** (Player): An event at the end of its Period still fires: an on-start event whose presentation time equals the end of its Period is dispatched when the presentation reaches that end.
>
> Note: this looks obvious. It is stated because MPEG-DASH 6th edition dispatches an on-start event at the presentation time of its media sample (Annex A.13.7), and at the very end of a Period there is no sample: the last frame starts slightly before it. Read literally, a Player could never fire such an event, and that is where the `complete` beacon of every ad converted from VAST falls.

## Consequences

- `context/05` stays as is: the beacon remains at the end of the Period.
- Test: a 15 s ad with `complete` at 15 s fires it; seen failing with the reference mutated to require the instant strictly before the end (`fireCallbacks`, `sgai-linear.js:729`).
- The reference already does this: no change. Removing its ad hoc tolerance (ADR 0094) must keep R1.8 met.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-6.
