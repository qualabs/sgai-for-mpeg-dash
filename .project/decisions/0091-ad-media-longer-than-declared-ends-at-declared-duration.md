---
id: "0091"
title: Ad media longer than declared ends at its declared duration
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0091: Ad media longer than declared ends at its declared duration

## Context

R4.5 says *"When the actual rendered length of an accepted candidate exceeds its declared duration, the Player MUST enforce the cap against actual length"*. No conforming document triggers it and it has no test. That asks the opposite of the base: §5.3.5.1 ends a Representation at the end of its Period, Table 57's `APD` is the duration *"defined by the MPD"*, and §5.16.2.2 step 5 presents *"for duration min(APDE, APDA)"*. dash.js 5.3.0 already trims at the end of the Period, and the reference already ends at what is declared. Third-party media has defects (segments declared at 2 s that measure 2.1 or 2.3 s), and whoever designs a Player has to know what is expected.

## Decision

The criterion stays, as a defensive rule, with this text in `context/03`:

> **R4.5** (Player): When the media of an accepted candidate runs longer than its declared duration (R19.3) — a third-party encode whose segments are longer than its MPD states — the Player MUST end the candidate at its declared duration and MUST NOT present the media past it, as the base specification ends a Representation at the end of its Period (§5.3.5.1). The next candidate, or the primary content, starts at that point; the cap (R4.2, R4.6) and the beacon schedule (R13.1) are computed on declared durations and are not moved by the excess. A form with no media timeline (image, HTML) cannot run longer and is outside this criterion.

A new UC-23 in `context/04` ("A third-party ad whose media runs longer than declared") shows it, with its coverage row; its legacy line reads *"executes the break with its base semantics (§5.16) and ends A at its declared duration, as its Period ends."*

## Consequences

- Tests R4.5-1 (linear) and R4.5-2 (non-linear), seen failing only with the reference mutated to end at the video's `ended` and `useAppendWindow: false`; R4.5 leaves `behaviour/index.yaml`.
- The harness needs a per-fixture real-duration override and a "deliberately defective media, conforming document" mark (T-06). A `Period@duration` not a multiple of the segment is not a substitute: it is conforming.
- The v13 rewrites PLY-26, PLY-37 and R-PLY-13 from `context/`.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-4.
