---
id: "0089"
title: A window offset only bounds how early a resolution is requested
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0089: A window offset only bounds how early a resolution is requested

## Context

R36.1 says *"measured from the start of the window … never from the pause"* and *"An offset of zero means the window is resolved only when it fires."* Annex H.3 says *"the Player may resolve it from the start of playback; this Player resolves at the pause instead"*. With offset 0 in a pause, the first sentence allows resolving at the window's start and the second only at the pause; the reference takes the second and attributes it to H.3, which says the first. Nothing says what the viewer sees until the pause ad arrives (UC-08 expects it at exactly 30 000 and once failed at 30 449).

## Decision

The offset only sets the floor of the request, for both families; freshness is declared by the APS (R36.4). In `context/03`:

- R36.1: out *"An offset of zero means the window is resolved only when it fires."* In: *"An offset of zero means the window may be resolved from its start, never before it. The offset bounds only how early a resolution may be requested; how fresh it must be when the opportunity fires is declared by the APS (R36.4): a resolution whose usable lifetime is zero is usable only if it arrives when the opportunity fires."*
- New R36.8 (Player): *"When a pause opportunity is resolved after the pause, the Player MUST keep the paused primary frame on screen until an ad begins rendering, and MUST NOT cover it with a blank or loading surface. If no usable resolution arrives within a time the Player chooses, the pause continues with no ad, as for an empty resolution (R30)."* No timeout number, as R6.
- R36.4, R36.5 and R36.7 do not change.

## Consequences

- R36.8 enters the level-2 catalogue and the behaviour population; R36.1-1..-3 are rewritten and a R36.8 test is added; UC-08 accepts the request at session start.
- The reference's `preResolvePause` preloads from the window's start; the `sgai-nonlinear.js` header states the new reading. The v13's Annex H.3 shows the preload.
- Out of scope, as implementation (the lead, 2026-11-27: *"Es un tema de implementación. No importa."*): how long a Player that resolves only at the PRT of a linear break may hold the content (R40.9-3, R40.3-2). Not an open question, no "Deliberately open" row.
- Rejected: "only when it fires" for pause (two offset rules, and a pause video never starts at the instant of the pause); deleting the sentence without saying what replaces it.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-2.
