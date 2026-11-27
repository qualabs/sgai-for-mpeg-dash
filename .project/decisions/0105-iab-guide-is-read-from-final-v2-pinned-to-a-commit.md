---
id: "0105"
title: The IAB guide is read from the final v2.0, pinned to a commit
status: accepted
scope: phase-12
date: 2026-11-27
supersedes: null
superseded_by: null
generalizes: null
generalized_by: null
---

# ADR 0105: The IAB guide is read from the final v2.0, pinned to a commit

## Context

The project reads the IAB *Ad Format Guidelines for Digital Video and CTV* in three ways, all from the December 2025 draft: Step 5 of `build-all` regenerates `context-analysis/iab-ad-templates.md` from a live Google Doc and therefore "NEVER skips"; `context/03` cites it as *"public comment, Dec 2025"* with pages (R27 *"pp.12-13"*, *"p.12"*) and links the Doc, as does `99-glossary.md`; and ADR 0001, 0002 and 0004 cite it from the Doc. The guide is final since 2026-07-22 as `v2.0.md` in the IAB repository.

## Decision

The guide is read from `v2.0.md` of the IAB repository **pinned to a commit**, not to the branch. A fixed source lets Step 5 skip by the hash of its input (`bin/step-inputs.py`, ADR 0072) instead of always running, and keeps a citation by line true. `context/` citations move to v2.0 with date, commit and line; the mirror is regenerated; ADR 0001, 0002 and 0004 get a dated note, because they are immutable and what changed is the source, not the decision (if a decision stopped holding because of what v2.0 says, a new ADR supersedes it). The IAB signaling guide and the AdCOM 1.0 `pos` codes enter only if our text touches them; the task confirms by searching the full scope and writes it down.

## Consequences

- Rejected: following the live branch (a citation by line stops holding with the next IAB commit, and Step 5 cannot skip); copying `v2.0.md` into the repo (a third-party document; the commit and the URL are enough).

## Links

- Design: `.project/phases/12-reference-player-fixes/DESIGN.md`, D-6.
- ADR 0001, ADR 0002, ADR 0004, ADR 0072.
