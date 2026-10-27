---
title: Storylets and quality-based narrative
type: concept
status: draft
domains: [structure, narrative, systems, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [storylets, qbn, qualities, salience, waypoint, fallen-london, order-independence, schema-first]
sources: ["[[sources/short-emily-choice-structures]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/sun-2025-drama-llama]]", "[[sources/ashwell-2015-standard-patterns]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Storylets and quality-based narrative

> [!note] Alias
> Studio pages link this idea as `concepts/storylets-and-qualities`. This is
> the page they mean.

## Definition

A **storylet** is a unit of content with **prerequisites** (when it may
appear) and **effects** (what it changes). Instead of a fixed graph of
passages, the work is a pool of units, and the current state decides which
are available. Three selection regimes:

- **Quality-based narrative (QBN)**: state variables ("qualities") gate which
  storylets are offered; the player chooses among what is open.
- **Salience-based**: the system picks the unit that best fits the current
  situation.
- **Waypoint**: an NPC steers a conversation toward trigger topics while the
  player can pull it off course.

## Origin

Failbetter's *Echo Bazaar* / *Fallen London* posts (2010) set out storylets
and qualities as the answer to branching cost in a browser game. Emily Short
(2016, 2019) generalised the storylet as the common building block. Alexis
Kennedy, who coined "QBN", later dropped the term (2017); see
[[concepts/resource-narrative]].

## Claims

- [P] A storylet is content plus prerequisites plus effects: atomic, robust,
  recombinable, so content can be added late and threads can interlock
  ([[sources/short-emily-choice-structures|Short 2019]], definition).
- [P] Most of Ashwell's patterns (gauntlet, branch and bottleneck, sorting
  hat, loop and grow, geography-based layouts) can be rebuilt from storylets;
  the time cave is the awkward case, since every node needs its own flag
  ([[sources/short-emily-choice-structures|Short 2019]], structures section).
- [P] QBN is modular and handles non-linear discovery well, but needs a high
  content threshold before it feels alive, and story progress must be tracked
  by hand ([[sources/short-emily-choice-structures|Short 2016a]],
  Quality-Based Narrative).
- [P] Salience is easy to grow and responsive, but weak on dramatic arc and
  hard to test rigorously
  ([[sources/short-emily-choice-structures|Short 2016a]], Salience-Based
  Narrative).
- [P] Floating modules (Ashwell's storylet-like pattern) need a large mass of
  content before they stop feeling thin, and push the system's mechanics into
  view ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], Floating
  Modules).
- [P] Storylets play in any order; linked sequences ("ventures") with a
  beginning, middle and end supply continuity inside the order-free pool
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010b]]).
- [P] Granting a quality at the end of a storyline that hides its storylets
  keeps finished threads finished
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010b]]).
- [P] Players went looking for failure states (imprisonment, madness) as
  content ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010a]]).
- [P] Resource, skill and progress gates can feed storylet prerequisites, so
  narrative pays off how the player performed
  ([[sources/short-emily-choice-structures|Short 2019]], video game section).
  See [[concepts/gating-and-lock-and-key]].
- [P] Open structures need defensive, order-independent writing: each unit
  must make sense whatever came before (Ingold's GDC 2017 session abstract
  only; [[sources/inkle-ingold-choice-and-ink|inkle]], claim 10).
- [T] LLM-run storylets sit between runtime-only narration (homogeneous,
  hard to steer) and hand-coded libraries (dull until large)
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 2).
- [E] In a six-author study, natural-language storylet triggers were quick to
  learn, but firing felt stochastic and keeping triggers consistent absorbed
  the authors' attention ([[sources/sun-2025-drama-llama|Sun et al. 2025]],
  pp. 4, 6). See [[concepts/drama-management]].

> [!contradiction] The name and the model
> Kennedy (2017) rejects "quality-based narrative" as misleading and the
> flat quality model as hiding real differences between kinds of state.
> Short (2019) keeps "storylet", and uses "QBN", productively. Both agree on
> the building block; they disagree on the name and on whether one variable
> type should do every job.

> [!contradiction] Thin until large
> Short, Ashwell and Sun et al. agree that storylet pools feel thin below a
> content threshold. That cuts against small per-unit builds: a storylet game
> may need more units than a branching one before it feels like anything.
> None of the sources says where the threshold lies.

> [!studio] Storylets as the pen's target form
> G1 found that local models cannot write ink bare, compile repair fixes
> syntax but not play, and whole-game replies cost up to 128K tokens. The
> d0 findings favour a schema-first pen: a storylet table that code renders
> to ink ([[studio/d0-baseline-findings]] §3). The open-decision fold
> candidate is that the pen writes units as content, prerequisites and
> effects ([[studio/open-decisions-and-next-steps]] B1). Storylet-style state
> also keeps games walkable (§2 item 5). Compiled ink storylets avoid Drama
> Llama's firing unreliability: conditions are code, not judgements
> ([[sources/sun-2025-drama-llama]], studio note).

## Related

[[concepts/resource-narrative]] · [[concepts/state-tracking]] ·
[[concepts/gating-and-lock-and-key]] · [[concepts/drama-management]] ·
[[concepts/branching-structure]] · [[concepts/embedded-vs-emergent-narrative]] ·
[[frameworks/ashwell-choice-patterns]] · [[frameworks/game-narrative-taxonomies]]

## Use

### Author side

- Decide before outlining whether the project is branch-first, storylet-first
  or a hybrid, and say why the pitch wants it.
- Write each unit as three things: what it says, when it may appear, what it
  changes. If a unit changes nothing, decide what it is for.
- Run a few sequenced arcs (begin, develop, resolve) through the free units,
  so the pool has a spine.
- Retire each finished thread with state, so its units never resurface out
  of place.
- Write each unit to read correctly whatever came before it.
- Write setbacks (capture, illness, ruin) as places with their own scenes and
  ways out.
- Write every prerequisite precisely; vagueness in a condition becomes
  unpredictability in play.
- Reach enough units to see recombination before judging whether the design
  works.

### Instrument side

- Compute which units are reachable from which reachable states; flag units
  no state can unlock.
- Count units with no effects.
- Flag units shown after their storyline was resolved.
- Permute unit order in simulation and look for continuity errors.
- For any condition evaluated by a model rather than code, measure firing
  reliability under repeated checks of the same state.
