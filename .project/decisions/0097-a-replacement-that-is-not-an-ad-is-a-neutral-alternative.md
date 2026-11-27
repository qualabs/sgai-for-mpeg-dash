---
id: "0097"
title: A replacement that is not an ad is recorded as a neutral alternative
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0097: A replacement that is not an ad is recorded as a neutral alternative

## Context

`context/03` says *"Whether an alternative presentation is an ad is therefore not observable by a Player (ADR 0012), and no rule here depends on it."*; `context/04` says *"This specification does not specify blackouts."*; `UC-14.yaml` says *"The format has no element for the slate"*. The spec already has a position; the vector format does not. The slate and the R40.6 alternative are written `shows: []`, the reference marks them `ad`, and the comparator reads them as a linear ad (UC-14 7 FAIL, R40.6 4 FAIL).

## Decision

Option A: only the format and the observation; the spec does not change. In the lead's terms, the spec is agnostic of what the content is: an alternative is content (video, image or HTML), and whether it is an ad, a blackout slate or a stats graphic during a match does not matter to the Player.

- Format (T-06): everything an inherited linear event executes is recorded as `element: alternative`, with its document; `selection` records it without calling it an ad. Vectors that do not use it do not change.
- Reference (T-03): those surfaces are marked neutral (`data-sgai-element="alternative"`), not `ad`.
- Vectors (T-02): UC-14 and R40.6 rewritten, without `shows: []` or the note that the format lacks the element.

## Consequences

- Out of scope: renaming "ad" in the spec or in `context/`.

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, N-10.
- ADR 0012.
