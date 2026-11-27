---
id: "0103"
title: Flaky results are fixed at their cause, not by widening the tolerance
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0103: Flaky results are fixed at their cause, not by widening the tolerance

## Context

R40.3-2 D1 (ad 445 ms late), R28.1-1 D1 [no-activation] (264 ms) and UC-12 D1 (`complete` 7 213 ms late) fail in the full battery and pass alone: they are unstable under load.

## Decision

They are reproduced with `--cpu-throttle` (or a load of our own, stopped by its PID), the place where wall-clock time enters what the presentation clock should not count is found (a network wait, a timer, a stall), and it is fixed there.

## Consequences

- Rejected: widening the tolerance. A real 1 s delay must still give FAIL.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-4.
