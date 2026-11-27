---
id: "0095"
title: Seamless transitions are an implementation note, not a rule
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0095: Seamless transitions are an implementation note, not a rule

## Context

MPEG-DASH 6th edition §5.16.2.2.6 says *"the playhead moves to the resumption time"*; "seamlessly" appears only for a failed execution. Nothing in `context/03` covers it. The format's clock freezes up to 1000 ms per transition. The reference measures 376–1025 ms with nothing on screen; under 1000 ms it stays a note, never a FAIL.

## Decision

Only an "Implementation note": no number, no MUST, no "Deliberately open" row, not naming the harness nor the 1000 ms. Exact text:

> Implementation note: every transition, into an ad and back to the primary content, is expected to be imperceptible: no black frames, no frozen frame, no visible gap. A Player achieves it by preparing the next presentation ahead of time (for example, preloading its first segments before the transition). MPEG-DASH 6th edition does not quantify this, and neither does this specification.

It goes under R1.7 (ADR 0092), after its note: R1.7 is the only criterion whose subject is the return from a linear ad to the primary content. A search for "return", "resum", "back to the primary" and "transition" in all of `context/03` found no general transitions criterion; the other candidates (R4.6, R16.1, R35.5) are narrower.

## Consequences

- The instrument keeps its 1000 ms rule as it is (instrument only).
- No new test and no change to the reference.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-8.
