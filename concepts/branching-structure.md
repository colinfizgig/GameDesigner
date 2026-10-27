---
title: Branching structure
type: concept
status: draft
domains: [structure, choice, narrative]
feeds: [handbook, instruments]
evidence: mixed
tags: [branching, delayed-branching, bottleneck, foldback, broom, weave, gather, topology, combinatorial-explosion, house-style]
sources: ["[[sources/ashwell-2015-standard-patterns]]", "[[sources/choice-of-games-design-articles]]", "[[sources/short-emily-choice-structures]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/huang-2025-what-if]]", "[[sources/level-design-book]]", "[[sources/rose-2013-stanley-parable-behind-the-scenes]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Branching structure

## Definition

The shape of a choice-based work's passage graph: where it splits, where it
rejoins, and how state carries consequence across the rejoins. Two ideas
anchor the craft:

- **Combinatorial explosion.** A tree that branches at every choice doubles
  its content per binary decision. No long work can do that.
- **Delayed branching.** Choices write state now; the story diverges later,
  when that state is read. Structure re-converges; state remembers.

The whole-work shapes have names (Ashwell's eight patterns; Carstensdottir et
al.'s six structures; level design's typologies), covered in
[[frameworks/ashwell-choice-patterns]] and
[[frameworks/game-narrative-taxonomies]]. This page covers the mechanics of
branching and what is known about its effects.

## Claims

### Cost and the answer to it

- [P] Immediate binary branching doubles content per choice and cannot
  sustain a long work ([[sources/choice-of-games-design-articles|Fabulich 2011a]];
  [[sources/short-emily-choice-structures|Short 2016a]], introduction).
- [E] Authoring burden is the stated motive for testing whether
  acknowledgement can stand in for divergence: branching writes content most
  players never see ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]],
  p. 1).
- [P] Delay the branch: early choices set stats, later choices test them, and
  chapters merge back to a linear spine
  ([[sources/choice-of-games-design-articles|Fabulich 2011a]]).
- [P] Across patterns, state tracking is the general answer to the explosion:
  variables carry consequence forward while structure re-converges
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], across sections).
  See [[concepts/state-tracking]].
- [P] A bottleneck is affordable *because* paths rejoin, and only keeps
  earlier choices alive if tracked state survives the rejoin
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], Branch and
  Bottleneck).

### Local branching in ink

- [P] ink's weave guarantees that local branches fall through to a gather,
  so nested choices never leave loose ends and stay checkable by eye
  ([[sources/inkle-ingold-choice-and-ink|inkle, Writing with ink]], Part 2).
- [P] inkle scenes commonly have one entry and one exit, with variation
  inside them (Ingold, reported in
  [[sources/inkle-ingold-choice-and-ink|Gross 2021]]).
- [P] Once-only choices vanish after use, sticky choices persist, and
  fallback choices fire when nothing else is left, which keeps loops from
  dead-ending ([[sources/inkle-ingold-choice-and-ink|inkle, Writing with ink]],
  Parts 1–2).

### Timing and anchoring

- [T] A choice whose effect surfaces late can seem more important in
  hindsight and becomes a focus for regret; critics often warn that delayed
  effects frustrate ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]],
  p. 5).
- [P] Without a structural anchor, model-generated alternate storylines
  either wander from the premise or stall in small steps; anchoring every
  route on shared turning points (inciting incident, crisis, climax) kept them
  on track ([[sources/huang-2025-what-if|Huang et al. 2025]], pp. 4, 6).
- [P] Branch on what the protagonist *wants* at a decision: a changed want
  gives the new route its own direction
  ([[sources/huang-2025-what-if|Huang et al. 2025]], p. 1).

### Topology and narrative

- [T] Five world topologies (single room, linear corridor, multicursal
  labyrinth, hub, open landscape) shape how easily a story can be conveyed,
  and can be combined (a linear opening, an open middle, a linear close)
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3).
- [T] A linear world is not "more narrative" than an open one; it only poses
  fewer challenges to a ludo-narrative project
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 5).
- [T] Carstensdottir et al. (2019) name six computational structures:
  linear, branching, foldback (branches reconverge on a central line), broom
  (linear with branching endings), hidden or dispersed, and opportunistic
  (generated from in-game processes) (secondhand,
  [[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 506).
- [P] Level designers' named layouts (hub-and-spoke, loopback, string of
  pearls, time cave among them) are a spatial cousin of Ashwell's patterns;
  overused, any typology feels artificial
  ([[sources/level-design-book|Level Design Book]], Typology; Against
  typology).

### Effects on players

- [S] Linear structures support competence through predictability;
  branching supports autonomy; foldback and broom support both
  ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 506). Proposed
  mapping, untested.
- [M] The controlled-experiment base is thin: linear vs branching structure
  was studied for enjoyment (Moser & Fang 2014, 2015) but not meta-analysed,
  and only 4 of 70 enjoyment experiments manipulated narrative at all
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 11–12). The belief that branching raises enjoyment is neither supported
  nor refuted.
- [E] Real branching beat acknowledged linearity only on the counterfactual
  belief ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]],
  pp. 9–10). See [[concepts/false-choice]].
- [P] A branch point the player does not see is not a choice. *The Stanley
  Parable*'s testers walked past some, so certain ones (the two doors among
  them) were given more visual weight ([[sources/rose-2013-stanley-parable-behind-the-scenes|Rose 2013]], Pugh, n.p.; informal
  playtests). See [[concepts/affordances-and-signposting]].

## Contradictions

> [!contradiction] How much to branch
> Ashwell's time cave and Choice of Games' true forks value real divergence;
> Ingold's bounded scenes and Choice of Games' fake and flavor choices keep
> most choices non-branching. Stang (2019) reads convergence as a broken
> promise. The full debate is on [[concepts/false-choice]] and
> [[concepts/meaningful-choice]].

> [!contradiction] Is more branching more autonomy?
> Lu & Moller (2026, pp. 505–506) map branching onto SDT autonomy. Aarseth
> (2012) treats branching between kernels alone as nonlinear story and makes
> no claim about the player's experience. SDT's own account of autonomy
> (endorsement, not option count) suggests a linear work with a compelling
> rationale can support it. No source here tests the question.

> [!studio] One shape, whatever the pitch
> In G1, all eight walkable games from the bare Sonnet baseline read as
> hub / Open Map, including an 18-hole pitch whose natural shape is a string
> of pearls ([[studio/d0-baseline-findings]] §2). The finding has two known
> inflations: the graph reader tests "cycle and hub" first, and all three dev
> pitches are wayfinding premises. Even discounted, it is the strongest
> argument for the brief declaring a pattern by name and justifying it
> against the pitch ([[studio/studio-mode-architecture]], C2 item 5). See
> [[concepts/homogenisation-and-house-style]] and
> [[concepts/expressive-range]].

> [!studio] Branching errors are runtime errors
> The ink compiler passes empty files, orphaned knots and loose ends (the
> last only as warnings). Hand-written ink stranded the player when
> once-only choices at a hub ran out; sticky choices at re-enterable hubs fix
> it ([[studio/d0-baseline-findings]] §1). 16 of 18 compile-rescued local
> games still failed the graph gate, nearly all on dead ends (§4). The D4
> gate makes a declared branch and bottleneck that carries no state through
> its bottlenecks a hard failure ([[studio/studio-mode-architecture]], Part D).

## Related

[[frameworks/ashwell-choice-patterns]] · [[frameworks/game-narrative-taxonomies]] ·
[[frameworks/ludo-narrative-variable-model]] · [[frameworks/level-design-book]] ·
[[concepts/state-tracking]] · [[concepts/storylets-and-qbn]] ·
[[concepts/kernels-and-satellites]] · [[concepts/false-choice]] ·
[[concepts/meaningful-choice]] · [[concepts/critical-path]] ·
[[concepts/gating-and-lock-and-key]] · [[concepts/planning-before-prose]] ·
[[concepts/consistency-and-state-errors]]

## Use

### Author side

- Choose the whole-work shape before writing scenes, name it, and say why
  this pitch wants it rather than the shape you reach for by habit.
- Branch locally in weave and gather back; give each scene a clear way in
  and a clear way out.
- Let most choices write state; let a few later choices read it and diverge.
  Keep true forks for choices whose other path the player will wonder about.
- At every merge, list the variables that must survive it and the scenes
  that will read them.
- Name the turning points every route must reach, and let routes reach them
  differently; branch on what the protagonist wants.
- At hubs the player re-enters, use sticky choices or a fallback, so the
  hub never runs dry.
- End every knot in a divert, a choice or an ending.
- Keep the graph small enough to be walked; at whole-game scale, work unit
  by unit.

### Instrument side

- Recover the shape from the compiled graph (branching factor, re-merge
  rate, endings, cycles, hub degree) and report a distance to each named
  pattern rather than a first-match label.
- Count, per bottleneck, the variables set before it and read after it.
- Track the ratio of state-writing to state-reading choices, and the
  latency in passages from a choice to its first visible effect.
- Dead ends and unreachable knots are hard failures, whatever the compiler
  says.
- Across many pitches, plot structure class and branching factor per spec
  version to see whether the designer's range is narrowing.
