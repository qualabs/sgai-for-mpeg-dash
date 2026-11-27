---
id: "0090"
title: Beacons are dispatched as DASH dispatches callback events
status: accepted
scope: phase-12
date: 2026-11-26
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0090: Beacons are dispatched as DASH dispatches callback events

## Context

R13.1 says *"Each beacon MUST fire when the presentation of its ad reaches its time"* and R13.3 *"A beacon whose time falls after the presentation of its ad has ended … MUST NOT be fired."* Both re-describe dispatch, leaving gaps DASH already answers: the beacon exactly at the boundary, and a seek inside an overlay. MPEG-DASH 6th edition §5.10.2.4: *"A previously processed event will be dispatched as if it was encountered for the first time in case it is encountered due to a time-shift (seek) operation"*. The reference does not re-dispatch on an internal seek.

Deciding this, the lead set the criterion for the whole phase: where DASH has a native mechanism, the requirement is to **use it**, not to re-describe how it behaves. Re-describing when a beacon is dispatched is the road to reinventing the callback. Our text adds only what the base does not define.

## Decision

In `context/03`:

- R13.1: out *"Each beacon MUST fire when the presentation of its ad reaches its time"*. In: *"The Player dispatches them as the base specification dispatches callback events (DASH §5.10, §5.10.4.5), seeks included."*
- R13.3: *"A trim, a dismissal or a resume ends the ad's presentation timeline at that instant; its events are dispatched under R13.1 up to and including that instant."*
- R34.6 adds only: *"A seek whose origin and destination both lie inside the window's range is not an entry: the execution continues with the ad being presented, and no new resolution is requested."* Its entry *"a seek back to a point before its end"* narrows to "a seek back from beyond its end".
- New R13.9 (spec document): *"The specification MUST include an informative annex on reading the beacons received: worked examples of what the Player dispatches on a seek back, a seek forward, a trimmed ad and a re-execution, for whoever computes what was viewed. The annex adds no rule."*
- R13.8 loses "and when". R13.7 (slot beacons) is removed and goes to "Retired identifiers"; R13.9's annex shows how to rebuild window start and end from the ads' beacons. R6.5's Player rule (*"are one beacon and fire once"*) goes, since DASH deduplicates by `@id` (§5.10.2.4); not emitting duplicates becomes a server rule. R40.9's *"or fire the slot-start beacon again"* and R16's *"ceases firing further tracking beacons"* become a reference to R13.3.

## Consequences

- R13.6, R42.1, R47.1 and R34.3 stay: DASH has no native equivalent.
- Tests: seek back and seek forward inside the overlay, and the boundary negative. The reference re-dispatches on an internal seek without re-resolving. The v13 writes the R13.9 annex and aligns PLY-80.
- Removing R13.7 touches ADR 0023 and 0025, which are not rewritten (a dated note is added elsewhere).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-3.
- ADR 0023, ADR 0025.
