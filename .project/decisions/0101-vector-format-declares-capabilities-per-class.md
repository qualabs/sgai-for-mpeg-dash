---
id: "0101"
title: The vector format declares capabilities per device class
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0101: The vector format declares capabilities per device class

## Context

Annex M.3 asks for capabilities per class (UC-13 D3/D4), and UC-19 D1 needs a session capability (1 decoder with protected content). Today the vector format cannot say either: 3 FAIL.

## Decision

`sends_capabilities` may be given per class, and the session capability comes from the class's profile, not from the vector.

## Consequences

- It addresses 3 FAIL of the phase-11 battery (UC-13 D3/D4, UC-19 D1).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-2.
