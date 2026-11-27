---
id: "0106"
title: The phase close measures only what the phase touched, plus linear controls
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0106: The phase close measures only what the phase touched, plus linear controls

## Context

The full behaviour battery takes 4–5 h. What the phase does not touch does not change, except through the reference, which T-03 changes and every case uses.

## Decision

Decided by the lead (option A): the closing measurement runs the cases the phase touches, not the whole battery: UC-05, 07, 08, 11, 14, 17, 22 and 23, R40.6 and the new tests. As controls it adds the basic linear cases (UC-01, UC-02 and the linear criterion tests: R1.7, R1.8, R4.x). The "before" is the phase-11 measurement (`battery-final.md`); a new job has no before. Opt-in as always (ADR 0087), concurrency equal to the cores (2), `uptime` recorded. Meanwhile each task runs only its own jobs, with a summary per FAIL and the detail in a file. No screenshots.

## Consequences

- Rejected: the whole battery (4–5 h), because what the phase does not touch only changes through the reference, and the controls cover that.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-7.
- ADR 0087.
