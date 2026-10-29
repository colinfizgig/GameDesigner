---
title: Game design document (GDD)
type: concept
status: stub
domains: [process]
feeds: [handbook]
evidence: empirical
tags: [gdd, documentation, planning, vision, design-brief]
sources: ["[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/level-design-book]]", "[[sources/birdwell-1999-valve-cabal]]"]
created: 2026-10-08
updated: 2026-10-29
---

# Game design document (GDD)

**Definition.** The planning document that records a game's vision and its
elements and guides prototyping and development. In practice it ranges from a
long specification to a short living page.

## Claims

- [E] Seven of 11 practitioners name a development-planning step whose main
  output is a GDD ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13–14).
- [T] The GDD captures the designer's vision and acts as a guiding force
  through development, detailing game elements and supporting prototyping
  (Almeida and da Silva, 2013; Neil, 2012; via
  [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 19).
- [P] Planning documents help align a team early, but the built and playtested
  game must win over the planned one ([[sources/level-design-book|Level Design Book]],
  *Pacing*, "Against pacing").
- [P] Valve's Half-Life design document (over 200 pages) grew *alongside*
  building and playtesting, not before them: a small cross-discipline group met
  most days for months, one member taking notes and another sketching in every
  meeting, while level building began in the second month and outside
  playtesting in the third ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]],
  Cabal sections).

## Contradictions

> [!contradiction] Unproblematic in practice, criticised in the literature
> Cormio et al.'s interviewees mentioned no particular problems with the GDD,
> although Dormans (2012) and Keith (2010) criticise it as a poor fit for
> iterative development (Cormio et al., 2024, p. 19). Neither critique is
> ingested; this vault knows it secondhand.

> [!contradiction] Before building, or alongside it?
> The planning-step account puts the GDD before prototyping and development, as
> the guide for them (Cormio et al., 2024, pp. 13–14, 19). Valve's Cabal wrote
> its long document in parallel with building and testing, so the document
> recorded what play had settled as much as it planned (Birdwell 1999). Both are
> practitioner reports; the difference may be one of studio culture rather than
> of method.

> [!studio] **What play has settled** ([[field-reports/out-of-bounds-2026-10-29-openings-are-found-not-repaired]]).
> [E], small, agent players. At Out of Bounds the design document's rules were
> tightened twice to fix an opening players could not find, and the opening
> did not move far. It sides with Cabal's practice for the first minutes at
> least: the document should record an opening play has found, not plan one.

> [!studio] A brief, not a document
> Studio mode condenses a consensus GDD outline into a design brief that keeps
> only what an IF game uses (pitch vetting, high concept, at most three pillars,
> target aesthetics, a named structure pattern, the state model, the core loop in
> two sentences, endings and what earns them, a pacing plan, gating), plus one
> unit brief per knot ([[studio/studio-mode-architecture]] C2). Prose-only design
> documents are *not* a target medium, because they can only be judged, never
> played (Part B). That is the [[concepts/games-as-artifacts]] position applied
> to documentation.

## Related

[[concepts/design-vision-and-framing]] · [[concepts/design-process-and-approaches]] ·
[[concepts/planning-before-prose]] · [[concepts/iterative-design]]

## Use

### Author side

- Keep a short living frame page instead of a long specification, and a brief
  for each unit.
- Update the frame page when Colin changes the frame, noting what changed and
  why.
- Treat the document as the plan for play, and let tested play overrule it.
- Write down every design discussion as it happens, and fold what play settles
  back into the document.

### Instrument side

- None yet. (Brief completeness at conception is covered under
  [[concepts/design-vision-and-framing]].)
