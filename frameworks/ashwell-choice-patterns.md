---
title: Ashwell's standard patterns in choice-based games
type: framework
status: draft
domains: [structure, choice, narrative]
feeds: [handbook, instruments]
evidence: practitioner
tags: [ashwell, structure-patterns, time-cave, gauntlet, branch-and-bottleneck, quest, open-map, sorting-hat, floating-modules, loop-and-grow, house-style]
sources: ["[[sources/ashwell-2015-standard-patterns]]", "[[sources/short-emily-choice-structures]]", "[[sources/level-design-book]]", "[[sources/lu-2026-narrative-and-sdt]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Ashwell's standard patterns in choice-based games

Sam Kabo Ashwell's 2015 taxonomy of eight large-scale shapes that
choice-based games take, drawn from gamebooks, hypertext, Choice of Games
titles and commercial narrative games. It has become the shared vocabulary of
IF structure, and the studio's design brief requires the Author to declare
one of the eight by name ([[studio/studio-mode-architecture]], C2 item 5).
Author: [[lit/ashwell-sam-kabo]].

## The parts

Each pattern is organised either by **time** (the story's sequence) or by
**geography** (a space the player moves through), and each leans on tracked
state to a different degree. Experience claims are Ashwell's reading, not
measured [P].

| Pattern | Shape | What it gives | What it costs | Reliance on state |
|---|---|---|---|---|
| **Time cave** | heavy branching, little re-merging, many endings | open possibility, replay | short runs; most content unseen | low |
| **Gauntlet** | one spine; side branches end in failure or rejoin fast | guaranteed key content; feels hazardous and constrained | little felt freedom | low |
| **Branch and bottleneck** | paths split and rejoin at shared events | affordable; expresses gradual character growth | needs length to pay off | **high**: without state, the rejoin erases choices |
| **Quest** | clusters of tightly linked nodes converging on a few good endings | exploration with direction | | medium |
| **Open map** | free, reversible travel through a static geography | exploration, freedom | | **high** |
| **Sorting hat** | early choices route into a few long, mostly linear branches | depth over breadth | several near-complete stories | medium |
| **Floating modules** | no central plot; encounters made available by state | recombination | thin until there is much content; pushes mechanics into view | **high** |
| **Loop and grow** | a central loop recurs; state unlocks new options each pass | routine, slow revelation | needs a fictional reason for repetition | **high** |

Sources for the table: [[sources/ashwell-2015-standard-patterns|Ashwell 2015]],
each pattern's own section.

## Claims

- [P] The patterns are descriptive, not exhaustive, and mixable: real works
  combine them at different scales, and the diagrams are idealised
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], introduction).
- [P] The exponential tree is rare in practice; most working designs control
  branching by re-merging or by organising content around geography, and use
  state so choices survive the rejoin
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], summary).
- [P] Storylets can rebuild most of the patterns; the time cave is the
  awkward one ([[sources/short-emily-choice-structures|Short 2019]],
  structures section). See [[concepts/storylets-and-qbn]].
- [P] Level design's typology (hub-and-spoke, loopback, string of pearls,
  time cave, and others) is a spatial cousin; the time cave appears in both
  ([[sources/level-design-book|Level Design Book]], Typology).
- [T] Carstensdottir et al.'s six computational structures (linear,
  branching, foldback, broom, hidden, opportunistic) are a second, coarser
  vocabulary; foldback is close to branch and bottleneck, broom to a gauntlet
  with branching endings (secondhand,
  [[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 506; the
  correspondence is ours [S]). See [[frameworks/game-narrative-taxonomies]].

## What it is for

Choosing the whole-work shape deliberately, before writing scenes; budgeting
content; planning the state that must survive each merge; and giving
designers, critics and instruments one set of names.

## Known critiques and limits

- Practitioner synthesis with no player data; "feels hazardous", "feels free"
  are expert readings.
- Scope is explicit-choice, node-based works. Parser IF, simulation-driven
  narrative and storylet engines appear only at the edges.
- A typology overused feels artificial (the Level Design Book's warning
  about its own typology applies here too).

> [!studio] Declaring a pattern, and reading one back
> G1's bare baseline produced hub / Open Map for all eight walkable games,
> including an 18-hole pitch whose natural shape is a string of pearls or a
> gauntlet with optional loops ([[studio/d0-baseline-findings]] §2). That is
> the case for declaring a pattern against the pitch. Two caveats: the graph
> reader in `graph.js` tests "cycle plus hub" first, so most games read as
> Open Map before other patterns are tried, and all three dev pitches are
> wayfinding premises that invite a hub. The open decision proposes a
> per-pattern feature profile (branching factor, re-merge rate, state
> carried through bottlenecks) in place of a first-match label
> ([[studio/open-decisions-and-next-steps]] B3). A representative pitch set
> should include premises whose natural shapes differ (J7).

## Concepts

[[concepts/branching-structure]] · [[concepts/state-tracking]] ·
[[concepts/storylets-and-qbn]] · [[concepts/critical-path]] ·
[[concepts/gating-and-lock-and-key]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/expressive-range]] · [[frameworks/level-design-book]] ·
[[frameworks/game-narrative-taxonomies]]

## Use

### Author side

- Name the dominant pattern in every brief (and any secondary one, such as a
  sorting-hat opening into branch and bottleneck), and argue it from the
  pitch: its promise, its pacing, its place.
- Name the shape you would reach for by default, and choose against it when
  the pitch calls for something else.
- Match pattern to feeling: time cave for possibility and replay; gauntlet
  for peril; branch and bottleneck for a character who changes; quest or open
  map for exploration; loop and grow for routine and slow revelation.
- Estimate passage counts per pattern before committing.
- For every merge point, list the variables that survive it and where they
  are read.
- If the structure repeats, give the fiction a reason for the repetition.

### Instrument side

- Recover the pattern from the compiled graph as a profile (branching
  factor, re-merge rate, endings, cycles, hub degree, state carried through
  merges) and report the distance to each pattern.
- Compare the built profile with the declared pattern.
- At each bottleneck, count variables set before it and read after it.
- Report coverage per run (share of authored passages one playthrough sees).
- Across many pitches, track the spread of declared and built patterns per
  spec version.
