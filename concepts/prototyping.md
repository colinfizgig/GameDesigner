---
title: Prototyping (paper and digital)
type: concept
status: draft
domains: [process, playtesting, mechanics, systems]
feeds: [handbook, instruments]
evidence: practitioner
tags: [prototype, paper-prototype, physical-prototype, digital-prototype, game-feel, throwaway, fidelity, one-question, prototype-stages, playcentric]
sources: ["[[sources/fullerton-game-design-workshop]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/hunt-thomas-2003-tracer-bullets]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/gilbert-2011-vertical-slice]]", "[[sources/cormio-2024-design-approaches-conversations]]"]
created: 2026-10-26
updated: 2026-10-29
---

# Prototyping (paper and digital)

## Definition

A **prototype** is a cheap, playable model of a game idea, built to answer a
question before the expensive version is made. It is rough by design and
usually thrown away. A **paper (physical) prototype** carries the rules on
cards, tokens, boards and a human running whatever the computer would hide or
calculate; a **digital prototype** is a small program, used where the question
is about feel, timing, controls or real-time behaviour. Prototypes differ from
the [[concepts/walking-skeleton|walking skeleton]] (a kept, thin build of the
whole game) and from the vertical slice (a polished sample of one part).

## Origin

Board-game practice carried into video-game teaching by Fullerton's *Game
Design Workshop* (2004 onwards), which makes the physical prototype the first
step after brainstorming; practitioner write-ups such as Sigman (2005); and
software's distinction between throwaway prototypes and kept code
([[sources/hunt-thomas-2003-tracer-bullets|Hunt & Thomas 2003]]).

## Claims

### Why prototype on paper first

- [P] Build a physical prototype of the core mechanics right after
  brainstorming, play it with friends and refine it before any code or art
  ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt,
  "Prototyping and Playtesting").
- [P] Paper surfaces design problems before programmers and artists are
  committed; it can test a whole game or one subsystem, balance, flow, rule
  holes and dominant strategies, and roughly whether the core is fun
  ([[sources/sigman-2005-paper-prototyping|Sigman 2005]], benefits section).
- [P] Software resists change once production starts, so the more design and
  prototyping before production, the fewer costly mistakes (Fullerton, 5e
  excerpt).
- [E][P] Practising designers use early prototypes to check whether an idea
  becomes a fun experience at all
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
  p. 14).

### Limits and choice of medium

- [P] Paper fails where the core is real-time action or movement feel; those
  games prototype the feel digitally, while their subsystems can still go on
  paper (Sigman 2005, limits section). Fullerton's book gives digital
  prototyping and "prototyping for game feel" their own chapter
  (Fullerton, 2e ToC, Ch. 8).
- [P] Analog and digital flow differ, so paper results transfer for rules
  logic, balance and core fun, and must be read with care for pacing
  (Sigman 2005, closing section).

### How to prototype

- [P] Keep prototypes rough: polish slows iteration because people resist
  changing a handsome thing (Sigman 2005, building section).
- [P] Every session gets one stated question, broad or narrow (same,
  playtesting section).
- [P] Prototypes answer one question and are built to be thrown away
  ([[sources/hunt-thomas-2003-tracer-bullets|Hunt & Thomas 2003]]).
- [P] Prototype where gameplay or technology is risky; that, not a polished
  sample, is what pre-production should show
  ([[sources/gilbert-2011-vertical-slice|Gilbert 2011]]).
- [P] A prototype passes through stages (foundations, structure, formal
  details, refinement), and the tester widens with each: the designer alone,
  then confidants, then the target audience (Fullerton, via TUM s. 9).
- [P] When a large build is not fun, a small prototype assembled from the best
  ideas can be the way back (Half-Life's single prototype level,
  [[sources/birdwell-1999-valve-cabal|Birdwell 1999]]).

## Variants and contradictions

> [!contradiction] Is paper enough to judge fun?
> Fullerton treats the paper core as the first test of the experience goals
> (5e excerpt) and Sigman lists "testing fun" among paper's benefits. Sigman
> also warns that analog flow differs from digital and that real-time feel
> cannot be tested on paper. Resolution [S]: paper can show that a rule system
> holds interesting decisions; it cannot show that a verb feels good. Split
> the idea into its rule side and its feel side and prototype each in the
> medium that can answer it.

> [!question] Evidence base
> All sources are practitioner. Prototyping research with game designers exists
> (Manker's interview studies, 2011-2012, 27 designers) but finds prototypes
> used chiefly for feel and for negotiating a shared idea within the team; it
> was skimmed, not ingested. No study compares paper-first with digital-first
> outcomes.

> [!studio] **The opening as a prototype's question** ([[field-reports/out-of-bounds-2026-10-29-openings-are-found-not-repaired]]).
> [E], small, agent players. Two blind Out of Bounds designs could not be
> entered by cold players at their first play; two rounds of rule repair,
> each with the opening named first, left it hard to enter at the second play.
> The first minutes are a question a document cannot answer. A case for trying
> them as a one-question prototype before the document is refined, not after.

## Related

[[concepts/core-toy-first]] · [[concepts/walking-skeleton]] ·
[[concepts/playtesting]] · [[concepts/iterative-design]] ·
[[concepts/fresh-testers]] · [[concepts/design-process-and-approaches]] ·
[[concepts/controls-and-input]] · [[concepts/game-feel-and-juice]] ·
[[concepts/interesting-decisions]] · [[lit/fullerton-tracy]]

## Use

### Author side

- Within days of an idea, make it playable on paper or cards, core mechanic
  only, and play it.
- Decide whether the idea's heart is a rule system or a feel. Put the rules on
  paper; build the feel as a tiny digital toy; do not ask either medium the
  other's question.
- Give each prototype one written question, and stop building when it can
  answer it.
- Keep it rough so it is cheap to change, and throw it away once it has
  answered.
- Do not enter production until the core plays well in a prototype.

### Instrument side

- **Question log:** each prototype's stated question, its answer, and whether
  the answer was used.
- **Medium fit:** whether the question asked could be answered in the medium
  used (feel questions on paper count as a mismatch).
- **Time to first play:** elapsed time or design cycles between an idea's first
  appearance and its first played prototype.
- **Tester stage:** who played each prototype stage (self, confidants, target
  audience).
