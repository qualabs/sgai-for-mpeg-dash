---
id: "0104"
title: How a normative decision lands in this phase
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0104: How a normative decision lands in this phase

## Context

Phase 12 decides norm (ADR 0088 to 0099) before the v13 and has to leave `context/` and its checks consistent without producing a candidate.

## Decision

One commit per decision in `context/`, with the reason in the message. In the same pass: the quotations of the level-2 rules (`bin/conformance/spec/`) that transcribe the changed sentence, the hashes of that criterion's tests and vectors, and the test that covers it, seen failing (ADR 0085). The `context/` gates (Steps 0–0.7) green. `spec-source/` (the prose) and `dist/` are not touched: the v13 absorbs them. The phase opens nothing with the WG (the lead, 2026-11-27).

## Consequences

- Decided text meant for the spec prose waits for the v13 (for example ADR 0099's §3.1 text, kept in `roadmap/major-build-v13`).
- No GitHub issue is published from this phase.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-5.
- ADR 0085.
