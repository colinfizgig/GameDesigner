---
title: Walking skeleton (and the vertical slice)
type: concept
status: draft
domains: [process, structure, playtesting]
feeds: [handbook, instruments]
evidence: practitioner
tags: [walking-skeleton, tracer-bullets, vertical-slice, first-playable, horizontal-slice, end-to-end, stubs, placeholders, build-order, game-increment]
sources: ["[[sources/cockburn-2004-walking-skeleton]]", "[[sources/hunt-thomas-2003-tracer-bullets]]", "[[sources/adzic-2014-skeleton-on-crutches]]", "[[sources/gilbert-2011-vertical-slice]]", "[[sources/keith-2011-stop-saying-vertical-slices]]", "[[sources/double-fine-2017-psychonauts-2-first-playable]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/fullerton-game-design-workshop]]"]
created: 2026-10-26
updated: 2026-10-26
---

# Walking skeleton (and the vertical slice)

## Definition

A **walking skeleton** is the first build of a whole system: a thin version
that runs end to end through every main part, with stand-ins where the real
parts will go, which is then kept and grown rather than thrown away. The term is
Alistair Cockburn's, from software; Hunt and Thomas's **tracer bullets** are the
same idea. For a game, "end to end" means *from the start of play to an
ending*: the entry, the core loop, a stub for every region or act, the gates
between them, and a way to finish, all connected and playable, with almost no
content in any of them.

It is one of three early builds that are easy to confuse:

| Build | Covers | Quality | Fate | Answers |
|---|---|---|---|---|
| **Prototype / toy** | one question (a verb, a system) | rough | thrown away | is this fun or workable? |
| **Walking skeleton** | the whole game, thinly | placeholder | kept and grown | does the whole hang together and run start to finish? |
| **Vertical slice** | one small part, every layer | near final | kept (often) | what will the finished game look and feel like? |

A **horizontal** approach builds one layer at a time (all levels, then all art)
and integrates late. A **first playable** (Double Fine's usage) sits between
skeleton and slice: all core systems running together in one place, content
rough.

## Origin

Cockburn dates the term to 1996 and defines it in *Crystal Clear* (2004)
([[sources/cockburn-2004-walking-skeleton|Cockburn 2004]], via Adzic 2014);
Hunt and Thomas's *Pragmatic Programmer* (1999) gives tracer bullets
([[sources/hunt-thomas-2003-tracer-bullets|Hunt & Thomas 2003]]). "Vertical
slice" is game-industry production language, mostly a publisher milestone;
Gilbert and Keith argued over it in 2011.

## Claims

### The skeleton

- [P] A tiny implementation that performs a small end-to-end function and links
  the main components, after which architecture and function grow in parallel
  ([[sources/cockburn-2004-walking-skeleton|Cockburn 2004]], as quoted by
  Adzic 2014).
- [P] Build one thin line through every layer first, add one use case at a time,
  keep the whole integrated; it shows early how the whole hangs together
  ([[sources/hunt-thomas-2003-tracer-bullets|Hunt & Thomas 2003]]).
- [P] Prototypes are different: they answer one question and are discarded;
  skeletons are kept (same).
- [P] The skeleton approach suits uncertain or moving targets; heavy up-front
  planning wins only when requirements are fixed (same).
- [P] Put the user-facing part on real stand-ins first and replace what is
  behind it piece by piece, so real users can use it early
  ([[sources/adzic-2014-skeleton-on-crutches|Adzic 2014]]).

### In game production

- [P] Games are built from foundations up across the whole and raised in quality
  together; slice-by-slice finishing wastes time and money; prototypes cover
  the risky parts ([[sources/gilbert-2011-vertical-slice|Gilbert 2011]]).
- [P] What matters is building a feature far enough to learn its value and
  re-planning against the working game; fun cannot be read from the plan
  ([[sources/keith-2011-stop-saying-vertical-slices|Keith 2011]]).
- [P] A first milestone of all core systems together in one area, with
  placeholders, tests the pipeline; "vertical slice" was avoided because it
  implies polish not needed yet
  ([[sources/double-fine-2017-psychonauts-2-first-playable|Double Fine 2017]]).
- [P] Half-Life's first version had plenty of content but did not connect or
  play well; the recovery began with one prototype level, and the design was
  built and playtested in parallel from the third month
  ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]]).
- [P] Production should not start until the experience goals and the core
  mechanic are understood ([[sources/fullerton-game-design-workshop|Fullerton]],
  5e excerpt).

## Variants and contradictions

> [!contradiction] Skeleton first or toy first?
> The skeleton tradition says connect the whole thinly before deepening any part
> (Cockburn; Hunt & Thomas). The toy-first and playcentric traditions say prove
> the core mechanic before building anything around it
> ([[concepts/core-toy-first]]; Fullerton, 5e excerpt). Not opposed [S]: the
> toy is a throwaway prototype that answers "is the verb fun?"; the skeleton is
> the kept build that answers "does the whole game run and hang together?".
> Order them: toy first, then a skeleton built around the verb that survived.

> [!contradiction] What "vertical slice" means
> Gilbert (2011) attacks the slice as a publisher's polished sample built before
> funding. Keith (2011) defends slicing in the agile sense of building to learn
> and re-plan, and proposes the name "game increment". Double Fine (2017)
> avoids the term for its first milestone. Use the term only with a stated
> meaning.

> [!contradiction] Skeleton or crutches?
> Cockburn's skeleton proves the architecture; Adzic (2014) says put the part the
> user touches in front of users first, on stand-ins. For a game [S] these
> converge: the player-facing verbs must be real enough to judge, and the
> stand-ins go behind them (stub regions, placeholder content, faked systems).

> [!question] Evidence base
> All sources are practitioner opinion or retrospectives; none of the software
> sources discusses games, and none of the game sources uses "walking skeleton".
> The translation to "start of play to an ending" is ours [S].

## Related

[[concepts/prototyping]] · [[concepts/core-toy-first]] ·
[[concepts/iterative-design]] · [[concepts/playtesting]] ·
[[concepts/critical-path]] · [[concepts/design-process-and-approaches]] ·
[[concepts/game-design-document]] · [[concepts/compile-vs-correctness]] ·
[[lit/gilbert-ron]]

## Use

### Author side

- Before building any region in depth, make the whole game playable thinly:
  entry, core loop, a stub for every region or act, the gates between them, an
  ending. Placeholders everywhere except the core verbs.
- Keep that path playable after every change; grow each part in place.
- Keep the throwaway toy and the kept skeleton apart, and say which one is being
  built. Prove the verb in a toy, then build the skeleton around the verb that
  survived.
- Put stand-ins behind what the player touches, not in front of it.
- Raise quality across the whole together; do not polish one region to prove
  the game.
- After each playable step, re-plan from what play showed.

### Instrument side

- **Skeleton completeness:** share of the game's planned regions or acts that
  exist as reachable stubs, and whether a full start-to-ending playthrough is
  possible on the current build.
- **Always-playable check:** after each change, an automated or hand walk from
  start to ending; record breaks.
- **Placeholder ledger:** which parts are stand-ins, and which have been
  replaced with real content, in what order.
- **Depth before breadth flag:** any region built beyond stub level before the
  skeleton runs end to end.
