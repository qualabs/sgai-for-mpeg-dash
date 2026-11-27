---
id: "0100"
title: The legacy class is the pinned dash.js plus the 6th-edition linear family
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0100: The legacy class is the pinned dash.js plus the 6th-edition linear family

## Context

The glossary defines the legacy Player as *"a Player conforming to MPEG-DASH 6th edition that does not implement this specification"*: it does the 6th-edition linear model and ignores `svta`. Today's instrument is dash.js 5.3.0 alone, which has no `alternativeMPD`, so the 18 `legacy` FAIL of UC-07, 11, 14, 17 and 22 measure the instrument. The reference already separates the families (`sgai-reference.js`, `FAMILY_FILES`).

## Decision

The `legacy` class of the battery runs the reference in `legacy` mode: the skeleton plus `sgai-linear.js`, with the extension ignored. It is still the same dash.js as the reference's base (ADR 0075). Level 3a (`--players`, dash.js and Shaka alone) does not change: it measures something else.

## Consequences

- Rejected: Shaka 5.3.6 as legacy (not verified to carry the 6th-edition linear model; adds a second Player to the battery); `NOT_APPLICABLE` for legacy linear cases (hides coverage instead of measuring it); rewriting the legacy vectors with no break (contradicts the glossary: a 6th-edition legacy Player does execute the break).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-1.
- ADR 0075.
