---
id: "0094"
title: Detection latency is not a late start that @clip subtracts
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0094: Detection latency is not a late start that @clip subtracts

## Context

MPEG-DASH 6th edition Table 57: *"APDadj = max(APDmax -PRTA + PRT, 0)"*; §5.16.2.2.1 step 4: *"Typically, the event is executed at its scheduled time, i.e. PRTA = PRT"*; §5.16.2.2.6 names the delays: join, seek, a previous alternative. R4.6 says *"a late start shortens it"*. A Player sees the PRT one tick late, cuts the ad by that difference and the `complete` never fires (phase 11 mutant M1: *"complete expected at 8000 | observed at never"*). The reference hides it with a tolerance (`sgai-linear.js:789`).

## Decision

Option A, with an "Implementation note" (that label, literally). New criterion **R4.12**, written right after R4.6 (R4 uses R4.1–R4.11 and retires R4.3; ids stay stable, so it is the next free one). Exact text:

> **R4.12** (Player): In normal playback an event counts as executed at its scheduled time (PRTA = PRT, MPEG-DASH 6th edition §5.16.2.2.1 step 4). The delay that @clip subtracts is only the one the base names: a join, a seek, or a previous alternative still playing.
>
> Implementation note: a real Player always executes an event slightly after its scheduled time, by the latency of the loop that detects it (a few to a few hundred milliseconds). That latency is an implementation tolerance, not a late start: it MUST NOT shorten the ad. Otherwise an 8 s ad started 1 ms late is cut at 7.999 s and its complete beacon never fires.

No WG.

## Consequences

- Test: an 8 s ad started with the loop's latency fires its `complete` at 8 s; a Player that shortens it fails (mutant M1, today caught by E12).
- The reference removes its ad hoc tolerance (`Math.max(EPS, alt.lag)`) and applies the rule. That patch also covers today the event at the end of the Period, so R1.8 (ADR 0093) must still hold, and its test checks it.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-7.
