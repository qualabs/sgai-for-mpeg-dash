---
id: "0098"
title: UC-07 belongs to the legacy Player only
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0098: UC-07 belongs to the legacy Player only

## Context

UC-07 in `context/04` says *"Expected behavior (uniform across device classes D1..D5)"*; Annex G.9 of the spec says a Player of this spec resolves the overlay from 840 s, but Annex G does not carry those resolution documents. `UC-07.yaml` has D1–D5 with legacy results and the windows answered 404. The reference requests the windows and the vector expects no request (10 FAIL). This is not a 6th-edition issue: it is our annex.

## Decision

UC-07 is only about the legacy Player. Its subject is the legacy Player, and the case of a Player of this spec with supersede is already written in UC-17.

- `context/04` (T-01): UC-07's D1–D5 coverage columns become "—", and the *"Expected behavior (uniform across device classes D1..D5)"* becomes the legacy Player's; G.9 refers to UC-17.
- The vector (T-02): `UC-07.yaml` with `legacy` only; its D1–D5 and the `[pause-requests-nothing]` D1–D5 variant are removed. `check-scenarios.py` requires the classes the coverage row declares; if it does not read "—" that way, it is fixed there (T-06).
- The v13: Annex G.9 refers to UC-17 / Annex Q.

## Consequences

- The 10 FAIL disappear because those jobs no longer exist, not because they pass; the T-08 report counts them that way.
- Rejected: completing Annex G with the overlay and pause documents (duplicates UC-17 / Annex Q).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-11.
