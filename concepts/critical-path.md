---
title: Critical path
type: concept
status: draft
domains: [structure, process]
feeds: [handbook, instruments]
evidence: practitioner
tags: [critical-path, spine, scoping, turning-points, minimal-route, endings]
sources: ["[[sources/level-design-book]]", "[[sources/huang-2025-what-if]]", "[[sources/ashwell-2015-standard-patterns]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/choice-of-games-design-articles]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Critical path

## Definition

The intended main route through a level or story: the beats every player must
pass to progress, from which optional content hangs. In IF it translates as
the **shortest route that still carries the meaning**: the kernels and turning
points every run must reach, whatever else it sees (the translation is ours,
following the Level Design Book's own note on transfer).

## Claims

- [P] The critical path is a scoping spine: it decides what is essential and
  what is optional, and helps find a minimum viable layout
  ([[sources/level-design-book|Level Design Book]], Critical path).
- [P] Path-first design can feel artificial; some designers build the space
  first and derive the route (GoldenEye 007)
  ([[sources/level-design-book|Level Design Book]], Critical path,
  alternatives).
- [P] Anchoring every branch on shared turning points (inciting incident,
  crisis, climax) kept generated routes from drifting or stalling
  ([[sources/huang-2025-what-if|Huang et al. 2025]], p. 4).
- [P] A gauntlet guarantees its key content by keeping one spine and pruning
  side branches; it reads as hazardous and constrained
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], Gauntlet).
- [P] Choice of Games merges chapters back to a linear spine while state
  carries the differences ([[sources/choice-of-games-design-articles|Fabulich 2011a]]).
- [T] High-agency games briefly constrict events to deliver a kernel
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
  See [[concepts/kernels-and-satellites]].

> [!contradiction] Spine first, or space first?
> The Level Design Book uses the critical path to scope and also warns that
> path-first design can feel artificial. Huang et al. (2025) find that a
> spine of turning points is what keeps branching coherent. In IF the two
> can be reconciled by fixing the *turning points* while leaving the *route*
> between them open [S], which is what branch and bottleneck does.

> [!studio] The promised ending is a critical-path question
> In G1 the pitch's promised goal (getting home) was reached in only 2–9% of
> random runs, and one ending knot was never reached at all
> ([[studio/d0-baseline-findings]] §2). Whether that is an earned ending or a
> hidden one depends on whether the brief declared what earns it
> ([[studio/studio-mode-architecture]], C2 item 8).

## Related

[[concepts/branching-structure]] · [[concepts/kernels-and-satellites]] ·
[[concepts/gating-and-lock-and-key]] · [[concepts/pacing-and-intensity]] ·
[[concepts/planning-before-prose]] · [[frameworks/level-design-book]] ·
[[frameworks/ashwell-choice-patterns]]

## Use

### Author side

- Name the shortest route through the piece that still carries its meaning,
  and the beats on it.
- Make every route meet those beats, or a declared alternative to each.
- Fix the turning points before the routes between them; let routes reach
  them differently.
- Hang optional depth off the spine, and know which content is which when
  cutting.
- State what earns each ending, and make the promised ending reachable by a
  player who plays for it.

### Instrument side

- Measure the share of runs that pass every critical beat, and the minimal
  run length.
- Per route, check that each declared turning point (or its equivalent) is
  reached; a route that never peaks is a stall.
- Report the ending distribution under random and goal-directed play side by
  side.
