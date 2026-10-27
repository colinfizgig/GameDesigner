---
title: Ludo-Narrative Variable Model (Aarseth)
type: framework
status: draft
domains: [narrative, structure, choice, mechanics]
feeds: [handbook, instruments]
evidence: theoretical
tags: [lnvm, aarseth, world, objects, agents, events, kernels-and-satellites, player-agency, author-agency]
sources: ["[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/lu-2026-narrative-and-sdt]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Ludo-Narrative Variable Model (Aarseth)

**What it is.** A descriptive model that places any game or story along four
*ontic* dimensions shared by games, stories and lived reality. Each dimension
runs from a narrative pole to a ludic pole, and a work's four positions form its
profile in a "ludo-narrative" design space
([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], pp. 2–4).

## Parts

| Dimension | Narrative pole → ludic pole | Describes |
|---|---|---|
| **World** | inaccessible → single room → linear corridor → multicursal labyrinth → hub → open landscape | player agency |
| **Objects** | non-interactable → static usable → modifiable → destructible → creatable → inventible | player agency |
| **Agents** | deep, rich, round characters → flat characters → bots | author agency |
| **Events** | fully plotted → dynamic satellites ("playable story") → dynamic kernels (quest games) → no kernels (pure game) | author agency |

A second tool crosses **kernel influence** with **satellite influence**:

| | No satellite influence | Satellite influence |
|---|---|---|
| **No kernel influence** | linear story | linear game (*Half-Life 2*) |
| **Choose between kernels** | nonlinear story / hypertext | "creamy middle" quest game (*Oblivion*, *KOTOR*) |
| **No kernels** | — | "just a game" (chess, *Minecraft*) |

(Aarseth 2012, p. 4; see [[concepts/kernels-and-satellites]].)

## Claims

- [T] World topologies can be combined: a linear opening, an open middle and a
  linear close (*Oblivion*, *Fallout 3*)
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3).
- [T] The more freedom players have to create or modify objects, the less
  narrative control the author can keep
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [T] World and Objects describe player agency; Agents and Events describe
  author agency, and only these two are narrative dimensions as such
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], pp. 4–5).
- [T] The example profiles suggest that agents/characters matter most for
  storytelling ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [T] Events can be constricted temporarily (rails, a closed room) so that
  narration lands in an otherwise high-agency game
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [T] The model is descriptive, leaves out content (emotion, theme, style), and
  its dimensions may be replaceable by better ones
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 5).
- [S] Lu & Moller map the model onto SDT: more malleable objects raise choice and
  challenge, complex agents likely support relatedness, and the balance between
  author agency and player agency parallels SDT's optimal challenge
  ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], pp. 506–507).

## What it is for

Profiling a design (intended) or a build (actual) on four axes, and separating
the freedoms that cost authorial control (world, objects) from the levers that
are authorship (characters, events).

## Critiques

- **No empirical validation.** Aarseth's "test" is his own informal fit-check of
  two further games (p. 5).
- **Narrow corpus.** Mostly AAA 3D games of 1993–2010; choice-based IF appears
  only as "hypertext", which the matrix files as not a game.
- **"Characters matter most"** is read off the author's own chart.
- **Reading drift.** Lu & Moller describe the model as having "no hierarchical
  scale" (p. 506) and attach motivational and narrative effects to World and
  Objects, which Aarseth explicitly says are not narrative dimensions.

> [!contradiction] What the dimensions mean
> **Aarseth:** World and Objects measure player agency, not narrativity (pp. 4–5).
> **Lu & Moller:** object malleability increases "the complexity of a game's
> narrative" as well as choice and challenge [S] (pp. 506–507). The second reading
> adds claims the model's author rejects.

> [!studio] The hub house style, read on the World axis
> At d0 every walkable game read as hub / Open Map whatever the pitch
> ([[studio/d0-baseline-findings]] §2). On this model that is one fixed position
> on the World axis. Profiling each brief on all four axes before drafting would
> make the World choice explicit and separate it from the Agents and Events
> choices, where authorship lives.

## Concepts

[[concepts/kernels-and-satellites]] · [[concepts/agency]] ·
[[concepts/branching-structure]] · [[concepts/character-and-companions]] ·
[[concepts/narrativity-of-play]] · [[concepts/environmental-storytelling]]

## Related

[[frameworks/game-narrative-taxonomies]] · [[frameworks/ashwell-choice-patterns]] ·
[[frameworks/mda]] · [[lit/aarseth-espen]]

## Use

### Author side

- Profile each project brief on the four dimensions at the start: say where the
  world, the objects, the characters and the events sit, and why.
- Spend authorial control on characters and events; treat each new
  player-writable variable as a freedom bought with control.
- When a kernel must land in a free stretch, constrict briefly and say so.

### Instrument side

- Compute a build profile from the ink graph: topology class, count of
  player-writable variables, NPC state change across a run, and kernel count.
  Compare it with the brief's declared profile.
- Place a build in the kernel/satellite matrix: distinct kernel sequences
  reachable, and the share of rendered text that varies with state.
