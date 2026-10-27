---
title: Core toy first
type: concept
status: draft
domains: [process, mechanics, motivation]
feeds: [handbook, instruments]
evidence: practitioner
tags: [toy, find-the-fun, prototyping, core-mechanic, open-ended-play, one-idea-many-levels, proof-of-concept]
sources: ["[[sources/cote-2023-will-wright-toys]]", "[[sources/harris-2019-what-the-golf-qa]]", "[[sources/walkabout-mini-golf-design-interviews]]", "[[sources/valve-2007-portal-developer-commentary]]", "[[sources/kumar-2008-portal-gdc-postmortem]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/ueda-kaido-2002-ico-interview]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Core toy first

## Definition

A design approach: build the thing that is fun to poke at (a ball that rolls
well, a portal that looks through) and make it satisfying **before** adding
goals, levels and story. A **toy** is open-ended: it invites play with no
built-in goal. A **game** adds rules and a goal. The claim is that a game
built on a good toy is more robust than one where the goals must supply all
the fun.

## Origin

Will Wright's description of himself as a toymaker (SimCity, The Sims);
the industry habit of "finding the fun" with early prototypes; Valve's
playtest-from-the-first-room practice. Related to Caillois's paidia (free
play) and ludus (rule-bound play): see [[concepts/paidia-and-ludus]].

## Claims

- [T] Toys are open-ended and flexible; games carry rules and goals; most
  writers agree on this difference
  ([[sources/cote-2023-will-wright-toys|Cote 2023]], p. 2).
- [T] Wright's notebooks mark toys as what he wants to build; his games offer
  several goals and creative ways to fail (p. 2).
- [T] [S] The starting point (toy or existing game) changes the product and
  its audience (p. 2).
- [P] *Portal*'s mechanic came from a student prototype (*Narbacular Drop*)
  whose players misread the toy; Valve built the game by testing from the
  first room ([[sources/valve-2007-portal-developer-commentary|Valve 2007]],
  TC00; [[sources/kumar-2008-portal-gdc-postmortem|Kumar 2008]]).
- [P] One good toy can carry hundreds of levels: *What the Golf?* built its
  levels on one core idea ([[sources/harris-2019-what-the-golf-qa|Harris 2019]];
  GDC 2020 announcement).
- [P] Prove the mechanic on one hole first: Walkabout's gravity mechanic was
  proven on a single staircase hole before a course was built around it
  ([[sources/walkabout-mini-golf-design-interviews|Koczy 2023]]).
- [P] A design is a hypothesis; test it early and often for fun
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 5-8). See
  [[concepts/playtesting]], [[concepts/iterative-design]].
- [P] When Half-Life's first build had plenty of content but was not fun, the
  recovery began with a month spent on one prototype level built from the best
  existing ideas, cutting what was not fun
  ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]], first section).
- [P] Fullerton's playcentric method builds a physical prototype of the core
  mechanic right after brainstorming, and holds production until the core is
  understood ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt).
  See [[concepts/prototyping]].
- [P] The medium of the toy depends on where its fun lives: a core whose heart is
  real-time movement or feel has to be prototyped digitally, while rule systems
  and subsystems can go on paper
  ([[sources/sigman-2005-paper-prototyping|Sigman 2005]], limits section).
- [P] Ueda starts from core mechanics and strong images, and chooses aesthetics
  after the mechanics ([[sources/ueda-kaido-2002-ico-interview|Ueda & Kaido 2002]]).

## Contradictions

> [!contradiction] Toy first or theme first?
> The toy-first habit says find the fun, then dress it. Walkabout reports the
> mechanic came first for one course (Koczy 2023), but its art director
> describes courses built from themes and places (Carson 2022), and *Portal*'s
> team insisted story and play be developed together
> ([[sources/kumar-2008-portal-gdc-postmortem|Kumar 2008]]). Toy first is a
> sequence for de-risking, not a rule that theme waits.

> [!contradiction] Toy first, then skeleton
> The toy tradition proves one verb before anything else. The skeleton
> tradition connects the whole game thinly, end to end, before deepening any
> part ([[concepts/walking-skeleton]]). Our reading [S]: they order rather than
> compete. Prove the toy, then build a skeleton around the verb that survived.

> [!contradiction] Carved down or grown from a core?
> Team Ico is the standard case of design by subtraction
> ([[concepts/design-by-subtraction]]), yet Ueda describes starting from a core
> of mechanics and images (2002), and enlarged an ending that felt inconclusive
> (2011 section of the same source). Read that way, Ico grew outward from a
> core toy and used cutting as a test on what grew, not as a method that starts
> from excess.

> [!question] Evidence base
> All support here is practitioner testimony or theory. No study in the vault
> compares toy-first with goal-first development.

## Related

[[concepts/physics-puzzles-and-emergence]] · [[concepts/golf-game-design]] ·
[[concepts/paidia-and-ludus]] · [[concepts/play-affordances]] ·
[[concepts/iterative-design]] · [[concepts/playtesting]] ·
[[concepts/design-process-and-approaches]] · [[concepts/prototyping]] ·
[[concepts/walking-skeleton]] · [[concepts/design-by-subtraction]] ·
[[lit/wright-will]]

## Use

### Author side

- Before designing holes, make one empty space where the ball, the putter and
  one portal are satisfying to play with for minutes with no goal.
- Write down what is fun about the toy in one sentence; check each new hole
  against it.
- Prove each new mechanic on a single hole before planning a course around it.
- Put rule systems on paper; build a small digital toy for anything whose fun is
  in movement or feel.
- When a large body of content is not fun, stop adding and build one small piece
  that is, from the best ideas so far.
- Keep failure interesting: a miss should produce something worth watching.
- Let the theme and lore arrive alongside the toy, and let them reinforce it.

### Instrument side

- Give testers the toy room with no goal; record how long they play and what
  they try.
- Count self-set goals testers invent (trick shots, challenges) as a sign of a
  rich toy.
- Compare enjoyment ratings on the toy room alone with ratings on early holes.
