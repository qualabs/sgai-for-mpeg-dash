---
id: "0102"
title: Miswritten vectors are corrected against the text
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0102: Miswritten vectors are corrected against the text

## Context

Some battery FAIL and NOT_VERIFIABLE come from vectors that were written wrong: UC-08's restored overlay `mid`, UC-11 missing the ClickThrough beacons, and opportunities in UC-07, 08, 11 and 17 that do not name their scheme (29 NOT_VERIFIABLE by ambiguous opportunity).

## Decision

UC-08's restored overlay `mid` is 75 000 (not 85 000); UC-11 lists the ClickThrough beacons; the opportunities of UC-07, 08, 11 and 17 name their scheme. Each correction is made against the line of `context/04` or of the annex that dictates it, never against what the reference does.

## Consequences

- A vector that agrees with the reference but not with the text is still wrong; the reference does not become the source of expected values.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-3.
