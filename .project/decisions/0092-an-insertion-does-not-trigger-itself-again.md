---
id: "0092"
title: An insertion does not trigger itself again
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0092: An insertion does not trigger itself again

## Context

MPEG-DASH 6th edition §5.16.2.2.5 step 1a: *"QE is reset, as described in clause 5.16.2.2.3 above"*; with RT = PRTA (Table 57) the event is still active and returns to the queue. The informative A.14.5 does not reset. Read literally, an insertion with `@executeOnce="false"` re-executes forever. No FAIL (the reference follows A.14.5); the literal mutant is caught by edge vector E2. Nothing in `context/03` covers it.

## Decision

A reading in `context/03`, with no issue to the WG. The phase opens nothing with the WG (ADR 0104). Exact text:

> **R1.7** (Player): An insertion does not trigger itself again: resuming inside the same event's active interval is not entering it (MPEG-DASH 6th edition §5.16.2.2.1).
>
> Note: this looks obvious, and it is the intent of MPEG-DASH 6th edition. It is stated because the letter of that edition says otherwise: when an insertion ends, §5.16.2.2.5 step 1a resets the event queue, and the reset re-adds every event still active at the return point, so read literally an insertion with @executeOnce="false" would run again in a loop. Its informative Annex A.14.5 does not do this.

"Deliberately open" adds a row for the contradiction between §5.16.2.2.5 step 1a and A.14.5, *Decided by MPEG*, recorded in this ADR, with no link to an issue; the paragraph below the table goes from three rows to four.

## Consequences

- E2 becomes a behaviour test: active interval 100–130 s, one 15 s ad, `@executeOnce="false"`; executed once, and again after a seek to 90 s on reaching 100. Seen failing with the literal mutant.
- The reference already takes A.14.5's reading (`sgai-linear.js:27`): no change.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-5.
