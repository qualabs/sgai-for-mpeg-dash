---
id: "0096"
title: A live alternative SHOULD start with the primary content's latency
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0096: A live alternative SHOULD start with the primary content's latency

## Context

MPEG-DASH 6th edition §5.16.2.2.6: *"When alternative media presentation is a live presentation, it always starts at the live edge"*; PHPLE is *"wall-clock time NOW"*. No Annex N MPD declares `@suggestedPresentationDelay`, and N.4 says *"Its overlay window opens one minute into the slate"*. Nothing ties the primary's delay to the alternative's start: in UC-14 D1 the slate enters at 66 198, not 60 000, the window lasts 13.8 s of 20 and the `complete` does not fire (6 FAIL).

## Decision

Option A, as a SHOULD. New criterion **R1.9**, in R1 with the other 6th-edition readings (R1.7, R1.8). Exact text:

> **R1.9** (Player): When the alternative is a live presentation, the Player SHOULD start it at its live edge minus the same delay at which it was playing the primary content, so the viewer sees the alternative with the same latency as the main presentation. MPEG-DASH 6th edition says a live alternative "always starts at the live edge" (§5.16.2.2.6), with the live edge defined as wall-clock time NOW; no Player plays exactly at NOW, so each one picks a delay, and this criterion says which. Where that is not possible, the Player starts it as close to that point as it can.

The vectors assert the aligned case, and a deviation there is not a FAIL: UC-14's alignment-dependent fields carry a new format mark, `strength: should`, and the comparator reports a deviation in them as `SHOULD_NOT_MET`, counted apart from PASS and FAIL. The rest of UC-14 stays MUST.

## Consequences

- Format change (schema, `check-scenarios`, comparator) in T-06, with its negative: a deviation in a `should` field is not a FAIL, the same deviation in an unmarked field is.
- Test: aligned UC-14 passes; with the reference mutated to start the slate at its edge, the `should` fields give `SHOULD_NOT_MET`. The reference starts the slate at its edge minus the primary's delay (T-03).
- Rejected: turning the 6 into notes with no expectation (loses the measurement of who aligns); a vector that asserts only for an aligned Player (a non-aligning Player goes unjudged on the rest).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-9.
