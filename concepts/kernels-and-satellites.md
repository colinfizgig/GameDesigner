---
title: Kernels and satellites
type: concept
status: draft
domains: [narrative, structure, choice]
feeds: [handbook, instruments]
evidence: theoretical
tags: [kernels, satellites, chatman, aarseth, narratology, nonlinear-story, quest-game, story-identity]
sources: ["[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/choice-of-games-design-articles]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Kernels and satellites

## Definition

From Chatman's narratology, applied to games by Aarseth. **Kernels** are the
constitutive events that make a story recognisably itself: remove one and it
is a different story. **Satellites** are supplementary events that can be
swapped or dropped without changing the story's identity, though they change
the telling. "A kernel is what makes us recognize the story"
([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3). The
wolf eating Red Riding Hood is a kernel; her stopping to pick a flower is a
satellite.

For a choice-based designer the pair gives a precise vocabulary for what a
choice changes: *which story* (kernel) or *how this story is told*
(satellite).

## Claims

- [T] Kernel and satellite definitions, with the Red Riding Hood and
  musketeers examples, following Chatman (1978)
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3).
- [T] Events can be fully plotted (pure story), have dynamic satellites
  (playable story), dynamic kernels (multipath or quest games), or no kernels
  at all (pure game) ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]],
  p. 4).
- [T] Crossing kernel influence with satellite influence gives five types:
  linear story (neither), linear game (satellites only, *Half-Life*),
  nonlinear story or hypertext (kernels only, *Myst*), the "creamy middle"
  quest game (both, *KOTOR*, *Oblivion*), and "just a game" (no kernels,
  chess) ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]],
  pp. 2–4).
- [T] A work where the player can choose kernels but not satellites is
  typically a nonlinear story, not a game
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [T] High-agency games briefly constrict events (rails, a closed room) to
  deliver narration by ordinary means
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
  See [[concepts/critical-path]].
- [S] (Our cross-reading.) Dubbelman's *Left 4 Dead 2* and *Left Behind*
  cases vary events toward a fixed destination, which is satellite-level
  narrative mechanics; *Papers, Please*, with different protagonist stories
  and endings, reaches the kernel level
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]],
  pp. 45–48, read against Aarseth p. 4).
- [S] (Our cross-reading.) Choice of Games' flavor and establishing choices
  are satellite choices; its forks are kernel choices
  ([[sources/choice-of-games-design-articles|Hill 2017a]]). Fendt et al.'s
  acknowledged-linear condition is a satellite-only design that matched
  kernel branching on most agency items but not on the counterfactual
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 9–10). The
  "must every choice branch?" debate is, in these terms, a debate about
  whether satellite choice is enough ([[concepts/false-choice]]).

> [!contradiction] Is choice-based IF a game?
> Aarseth classes kernel-choice-with-fixed-satellites as nonlinear story,
> "not a game" (p. 4). A great deal of ink work lives exactly there: branches
> choose between authored passages whose text does not respond to accumulated
> state. On his scheme it moves toward the quest-game corner only when
> satellites respond to state. Whether that matters is a normative question
> he leaves to designers; for this vault it is a craft lever, not a verdict.

> [!contradiction] No kernels, no narrative?
> Aarseth holds that a work with no kernels is not narrative, and calls the
> stretching of "emergent narrative" to cover any interesting play
> *narrativism* (p. 3). Dubbelman's cognitive account counts stories the
> player builds in play, and Lu & Moller go further. See
> [[concepts/embedded-vs-emergent-narrative]] and
> [[concepts/narrativity-of-play]].

## Related

[[concepts/branching-structure]] · [[concepts/meaningful-choice]] ·
[[concepts/false-choice]] · [[concepts/critical-path]] ·
[[concepts/storylets-and-qbn]] · [[concepts/narrativity-of-play]] ·
[[concepts/embedded-vs-emergent-narrative]] ·
[[frameworks/ludo-narrative-variable-model]]

## Use

### Author side

- For every choice, decide whether it changes which story happens or how
  this story is told, and write it for that job.
- Keep the kernels few, deliberate and named in the brief; every route must
  meet them or meet their declared alternatives.
- To move a piece from hypertext toward a game, make the satellites respond
  to accumulated state: conditional lines, alternate beats, callbacks.
- When a kernel must land, narrow the player's options briefly and openly,
  then give them back.

### Instrument side

- Count distinct kernel sequences reachable in the compiled graph.
- Measure the share of rendered text that is state-conditional, as an index
  of satellite flexibility.
- Together the two counts place a build in Aarseth's matrix; compare with
  the position the brief declares.
