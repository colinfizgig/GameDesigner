---
title: Design process and approaches
type: concept
status: draft
domains: [process, playtesting, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [process, experience-first, vision-first, feasibility, prototyping, permanence-and-change, stop-rule, workshop]
sources: ["[[sources/mda-framework]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/level-design-book]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/cockburn-2004-walking-skeleton]]", "[[sources/hunt-thomas-2003-tracer-bullets]]", "[[sources/gilbert-2011-vertical-slice]]", "[[sources/double-fine-2017-psychonauts-2-first-playable]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Design process and approaches

**Definition.** How a designer gets from nothing to a finished game: where the
work *starts* (an experience, a mechanic, a theme, a constraint, a hook), which
*steps* follow, how the idea is *held steady* while its parts keep changing, and
how the work is judged finished. The literature splits into **prescriptive**
models (how design should go: MDA's aesthetics-first order, Fullerton's
playcentric loop, Salen and Zimmerman's iterative cycle, generic
[[frameworks/design-thinking-models]]) and a thin **descriptive** record of how
designers actually work (chiefly Cormio et al.'s interviews).

This page covers the *order of work*. Its neighbours carry the rest:
[[concepts/design-vision-and-framing]] (the fixed frame),
[[concepts/iterative-design]] (the loop), [[concepts/direction-and-stakeholders]]
(working under someone else's direction), [[concepts/design-constraints]] (limits
as material), and [[frameworks/balancing-permanence-and-change]] (the descriptive
model that ties them together).

**Origin.** MDA's distinction between experience-driven and feature-driven design
([[sources/mda-framework|Hunicke et al. 2004]]); Church's argument that design
needs a shared vocabulary ([[sources/church-1999-formal-abstract-design-tools|Church 1999]]);
Fullerton (2004–2024), now partly read ([[lit/fullerton-tracy]]), and Salen and
Zimmerman (2004), known here only secondhand ([[lit/salen-and-zimmerman]]); the
software tradition of building a thin working whole first (Cockburn's walking
skeleton, Hunt and Thomas's tracer bullets; [[concepts/walking-skeleton]]); and the grounded-theory
interview study of [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]].

## Claims

### Where the work starts

- [T] Holding the player's perspective (aesthetics first, mechanics last)
  encourages experience-driven rather than feature-driven design, and shows how a
  small change in one layer cascades into the others
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 2).
- [P] MDA's own recommended order is to reason explicitly about aesthetic goals,
  draw out the dynamics that support them, and only then scope the mechanics
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 5).
- [E] Eight of 11 interviewed practitioners start from an overall view of the
  game and progressively define smaller parts; seven of 11 called detail-first
  work counterproductive. One names the starting point as the game's *hook*, the
  experience that sells it, from which the fundamental systems are built
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13–14, 16).
- [E] All 11 named a feasibility analysis as an early step, including research
  into whether something similar already exists inside or outside games; nine of
  11 described concept generation, often by team brainstorm, as the pre-design
  start ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 14).
- [P] Student designers tend to adopt familiar genre mechanics first and attach
  narrative afterwards through other devices, which limits which story events can
  happen at all ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 39).
  The remedy he implies is MDA's order: choose mechanics from the wanted
  experience ([[concepts/narrative-game-mechanics]]).
- [T] Common gamification practice starts from a points-and-badges layer set
  apart from the activity, which is too narrow a starting point
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 134). This is
  element-first design in its plainest form ([[concepts/gamification]]).
- [P] Design tools serve a vision; they are for deliberate use and analysis, not
  ingredients to mix for their own sake
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Ahhh, So What?").
- [P] A bottom-up route also exists: build and test many isolated encounters
  ("a pile of beats"), then arrange the strongest into the level
  ([[sources/level-design-book|Level Design Book]], *Pacing*).
- [P] The playcentric order: write player experience goals, build a paper
  prototype of the core mechanic straight after brainstorming, and hold
  production until the core is understood
  ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt). See
  [[concepts/prototyping]], [[concepts/core-toy-first]].

### The steps

- [E] Practitioners describe four kinds of step: pre-design (concept and
  feasibility), development planning (seven of 11; usually yielding a
  [[concepts/game-design-document]]), design and prototyping (nine of 11), and
  testing (nine of 11). The order varies a little between people; the kinds of
  step do not ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13–14, 19).
- [T] The reported practice is closest to the Double Diamond's diverge–converge
  shape and nearly matches Fullerton's generate–formalise–test–evaluate loop,
  except that designers fold evaluation into testing
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 18–19).
- [T] Process methods (playtesting, playcentric design, values-conscious design)
  are themselves listed as the most abstract level of game design elements
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]], p. 12).
- [P] A design is a hypothesis and a playtest is the experiment that tests it;
  results drive the next iteration
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 5).

### Build order: skeleton or slice

- [P] Build a thin line through every part of the system first, so it works end
  to end, then add function one piece at a time while keeping the whole
  integrated ([[sources/cockburn-2004-walking-skeleton|Cockburn 2004]], via Adzic;
  [[sources/hunt-thomas-2003-tracer-bullets|Hunt & Thomas 2003]]). This skeleton
  is kept and grown in place; a prototype that answers one question is thrown
  away (Hunt & Thomas). See [[concepts/walking-skeleton]].
- [P] Gilbert argues against the publisher's vertical slice: a polished small
  part made early wastes time and money; games are built foundations-first
  across the whole and raised together, with prototypes reserved for risky parts
  ([[sources/gilbert-2011-vertical-slice|Gilbert 2011]]).
- [P] Double Fine's "first playable" for *Psychonauts 2* put all core systems
  together in one playable space with rough content, to exercise the pipeline
  across departments; the studio avoided the name "vertical slice" because it
  implies polish
  ([[sources/double-fine-2017-psychonauts-2-first-playable|Double Fine 2017]]).
- [T] Most game-design research prescribes how games *should* be designed rather
  than describing how they *are* designed
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 6, citing Martin 2018).

### Holding steady while things change

- [E] The core category in practitioners' accounts is balancing *permanence*
  (fixed steps, a fixed vision) against *change* (market, budget, time,
  stakeholders, team), mostly done without conscious reflection
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13, 18, 21).
  See [[frameworks/balancing-permanence-and-change]].
- [P] Planning documents align a team early, but plans go stale: the built and
  playtested game must win over the planned one
  ([[sources/level-design-book|Level Design Book]], *Pacing*, "Against pacing").
- [M] Pooled controlled experiments find that single design elements barely move
  enjoyment (12 of 13 factors non-significant, heterogeneity high), which fits the
  whole-system view better than an element checklist
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], pp. 16–17). [S] for the
  inference.

### What no source answers

- [T] How designers decide a game is *done* is not addressed: Cormio et al.
  did not ask ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 24–28).
  In co-creation with an AI, the human designer stays responsible for curation
  and for deciding when the work is finished
  ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 9).
  Any stopping rule for the Author is therefore ours [S], set per project by
  Colin.

## Variants and contradictions

> [!contradiction] Top-down vision versus bottom-up discovery
> Cormio et al.'s practitioners start from the whole and call detail-first work
> counterproductive (pp. 13–16). The Level Design Book's "pile of beats" builds
> isolated encounters first and arranges the best, and it warns that the built
> game should overrule the plan (*Pacing*). Common lore ("find the fun" by
> prototyping a mechanic and letting the vision emerge) sides with the second
> [S, no source in the vault]. Cormio et al. never asked whether a designer's
> start is mechanic-, theme-, experience- or constraint-first, and their sample is
> small and mostly non-lead roles, so they cannot settle it. A partial
> reconciliation [S]: the pile of beats is built *inside* a fixed premise; the
> vision is fixed and the means are found bottom-up.

> [!contradiction] Prove a part first, or connect the whole first?
> The toy and paper-prototype tradition proves one core mechanic before anything
> else (Fullerton; [[concepts/core-toy-first]]). The skeleton tradition connects
> the whole game thinly before deepening any part (Cockburn; Hunt & Thomas;
> Gilbert 2011). Our reading [S]: an order, not a rivalry. Prove the core, then
> build a thin whole around it, then deepen.

> [!contradiction] Experience-first versus element-first
> MDA (p. 2) and Dubbelman (p. 39) argue for deriving mechanics from the wanted
> experience. Gamification, as Deterding et al. define it (the use of game design
> elements, pp. 9–10) and as Knaving and Björk describe its common practice
> (p. 134), begins from elements (points, badges, leaderboards).
> Deterding et al. then file MDA itself as a liftable "game model" element
> (p. 12), which turns a whole-system stance into a part. Caroux and Pujol's
> nulls (p. 16) weigh against the element-first side.

> [!contradiction] Flexibility as a process, or as a lack of one
> Berg Marklund et al. (2019, via Cormio et al., 2024, p. 6) found that
> game-development "flexibility" often masks a lack of planning. Cormio et al.'s
> interviewees placed flexibility *inside* fixed steps and a fixed vision, not in
> place of them (p. 21). Both are small or secondhand; see
> [[lit/berg-marklund-et-al-2019]].

## The workshop as a worked process

> [!studio] The workshop is this process with every step made explicit
> [[studio/workshop-direction-process]] runs: **vet the pitch** (feasibility: is
> this someone else's play, and what is the source?) → **fix the scenario and its
> promises at conception** (the frame) → **score the plan against bands before a
> line is drafted** (cheapest point to change structure) → **per unit**: brief,
> draft, gates, notes, at most three redrafts, bank → **assemble and show to the
> house** (test) → **reading passes** in the run's own conversation (iterate) →
> **a stop rule stated in advance** (§2, §5). Cormio et al.'s practitioners have
> the first four kinds of step but no stated stopping rule; the workshop's stop
> rule (a pass must improve one measured axis without regressing the headline,
> K.3) is the piece their accounts lack.

> [!studio] What happens without the frame step
> The d0 baseline gives a frontier model the pitch and asks for a whole game in
> one reply. Every walkable game came out hub / Open Map whatever the pitch, the
> pitch's promised ending was a rare result of naive play (2–9%), and one game
> that read as complete stranded 95% of random runs
> ([[studio/d0-baseline-findings]] §2). Read as process evidence [S]: no stated
> frame, no structure chosen against the pitch, and no test until the whole game
> existed. The G2 per-unit loop is the budget fix and the testing fix at once.

> [!studio] Where design actually happens: the brief
> Shared lines, register mixing and cast size did not move through the pen's
> standing orders; they moved through the brief ("brief-governed, not
> pen-governed", [[studio/lessons-from-the-witness-loop]] §1.5). And a director
> asked to draft his own scene broke his own design law within about 900
> characters: directing and drafting are separable capabilities
> ([[studio/workshop-direction-process]] §4). In process terms, the frame and the
> unit brief are the design; the pen executes them. Studio mode keeps the
> designer and pen seats split for this reason
> ([[studio/studio-mode-architecture]] Part C).

## Related

[[concepts/design-vision-and-framing]] · [[concepts/iterative-design]] ·
[[concepts/direction-and-stakeholders]] · [[concepts/design-constraints]] ·
[[concepts/game-design-document]] · [[concepts/tunnel-vision]] ·
[[concepts/playtesting]] · [[concepts/generate-and-test]] ·
[[concepts/planning-before-prose]] · [[concepts/human-ai-co-design]] ·
[[concepts/walking-skeleton]] · [[concepts/prototyping]] · [[concepts/core-toy-first]] ·
[[frameworks/balancing-permanence-and-change]] · [[frameworks/design-thinking-models]] ·
[[frameworks/mda]] · [[frameworks/formal-abstract-design-tools]]

## Use

### Author side

- Open every project with the frame before any part: the experience a player is
  being offered, the ranked target aesthetics, the few systems that carry them,
  the story line, and a short feasibility note naming precedents and the medium's
  limits (length, number of units, state, walkability).
- Derive the mechanics from the experience. Name the story events and play
  situations the piece needs, then choose the verbs and rules that make them
  likely. Take a genre mechanic only when it serves that list.
- Work in units. Brief a unit, draft it, put it in front of play, revise it, bank
  it, then move on.
- Once the core plays, connect the whole game thinly from start to end before
  deepening any one region.
- Keep two lists in view: what is fixed (the frame and its promises) and what is
  open (everything else). Replace means freely; change the frame only on the
  director's word.
- When a strong isolated idea turns up (a vivid beat, a toy system), set it
  against the frame before building on it. Keep it if it serves the frame; park
  it in the notes if it does not.
- Before each pass, write down what will count as finished for that pass, and
  stop when it is met. Hand the decision that the whole game is done back to
  Colin.

### Instrument side

- **Process trace per run:** is a frame and feasibility note present before the
  first unit; in what order do the steps occur; how many units are drafted
  before the first test.
- **Frame drift:** vision-level changes between drafts that no direction asked
  for (also an observable trace of [[concepts/tunnel-vision]]).
- **Stop-rule adherence:** did each pass declare its stop condition before
  running, and did the run respect it.
- **Frame ablation:** the d0 → d1 comparison is in effect a test of an explicit
  frame step; read its results on structure-fit-to-pitch and ending distribution
  as evidence about this concept, not only about the spec.
