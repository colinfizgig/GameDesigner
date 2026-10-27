---
title: Rule ladders
type: concept
status: draft
domains: [mechanics, structure, motivation, choice]
feeds: [handbook, instruments]
evidence: mixed
tags: [rule-ladder, technique-ladder, difficulty, escalation, composition, generalisation, retiring-rules, logic-puzzles, sudoku, queens, star-battle, teach-test-twist, learning-progress]
sources: ["[[sources/stuart-2007-sudoku-creation-and-grading]]", "[[sources/queens-game-strategy-guide]]", "[[sources/oudeyer-2018-computational-theories-curiosity]]", "[[sources/schmidhuber-2010-formal-theory-creativity-fun]]", "[[sources/ten-2021-humans-monitor-learning-progress]]", "[[sources/lomas-2013-optimizing-challenge-educational-game]]", "[[sources/lomas-2017-is-difficulty-overrated]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/nutt-2011-blow-designing-the-witness]]", "[[sources/level-design-book]]"]
created: 2026-10-27
updated: 2026-10-27
---

# Rule ladders

## Definition

A way of seeing a game's content as an ordered set of **rules or techniques the
player comes to perceive and use**, rather than as a set of levels. Each rung
is a regularity the player has not yet grasped: a deduction in a logic puzzle,
a property of a world, the pattern in a person's behaviour. Levels, boards and
scenes are the delivery: they present a rung, ask for it, and later ask for it
alongside others. Difficulty, on this view, is **which rungs a piece demands
and how they combine**, not how big it is. A rung the player has mastered is
retired, kept only as a step on the way to harder ones.

The name is ours. The practice is old in logic-puzzle setting, where setters
grade puzzles by the techniques a solve requires, and it is the design side of
[[concepts/learning-progress]].

## Origin

Practitioner: sudoku setters' technique hierarchies (e.g.
[[sources/stuart-2007-sudoku-creation-and-grading|Stuart 2007/2023]]) and the
tiered technique guides of genres like Star Battle and *Queens*
([[sources/queens-game-strategy-guide|Queens Game n.d.]]); in games, Blow's
insistence that a puzzle's content is the idea it teaches
([[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]) and the
teach-test-twist pattern ([[sources/level-design-book|Level Design Book]],
Pacing). Theory: the learning-progress and compression-progress accounts
([[sources/oudeyer-2018-computational-theories-curiosity|Oudeyer 2018]];
[[sources/schmidhuber-2010-formal-theory-creativity-fun|Schmidhuber 2010]]) and
Koster's mastered-pattern boredom
([[sources/koster-2003-theory-of-fun|Koster 2003]]).

## Claims

### Difficulty is technique, not size

- [P] A sudoku's grade comes from which strategies its solve requires and how
  few openings exist at each stage; clue count is held near 27 across all
  grades, and even minimal 17-clue puzzles span the whole range
  ([[sources/stuart-2007-sudoku-creation-and-grading|Stuart]], pp. 2, 4).
- [P] Grade bands are defined by the hardest kind of reasoning needed: no
  notes; singles; pairs and triples; then advanced patterns (Stuart, p. 5).
- [P] In Queens and Star Battle, a small set of techniques in three tiers
  covers the genre; the basic tier alone solves about 6% of one site's
  library, and most puzzles need the middle tier
  ([[sources/queens-game-strategy-guide|Queens Game]], site figures).
- [P] A daily series can climb through the week by demanding a given technique
  more often, not by growing the board (Queens Game).

### How rungs escalate

- [P] Strategies have a rough order of complexity, though the order between two
  is partly subjective and two strategies can often do the same work (Stuart,
  p. 6).
- [P] Escalation happens by **generalisation** as well as combination: in
  sudoku's chaining family, earlier strategies become special cases of a more
  general one (Stuart, Strategy Families page).
- [P] A hard puzzle typically needs several advanced strategies in one solve,
  each opening a run of easier steps (Stuart, Appendix, p. 6; Queens Game).
- [P] Strategies are ranked by how hard they are to *spot*, how often they are
  needed and how much they unlock, not only by logical power (Stuart, p. 4).
- [T] A learner seeking progress orders its own activities simple to complex,
  so a ladder can emerge from choice when the rungs are visible
  ([[sources/oudeyer-2018-computational-theories-curiosity|Oudeyer 2018]],
  s. 5).

### Keeping a rung honest

- [P] A puzzle should play to its grade through most of the solve; one that is
  trivial except for a single very hard bottleneck is rejected (Stuart,
  pp. 2, 5).
- [P] No rung may require a guess; the promise of one logical solution is
  itself a solving aid ("if it seems to need a guess, a technique exists")
  (Stuart, pp. 1, 7; Queens Game). Sudoku solvers go further and turn the
  promise into techniques of its own (see
  [[sources/stuart-sudokuwiki-unique-rectangles]], ingested in the parallel
  meta-prediction pass).
- [T] A rung with nothing learnable in it (a random outcome dressed as a
  pattern) gives no progress and is boring
  ([[sources/schmidhuber-2010-formal-theory-creativity-fun|Schmidhuber 2010]],
  s. IV-A).

### Retiring and outgrowing rungs

- [T] A mastered pattern bores and is filed away; the next puzzle must build on
  it ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~6–8).
- [P] Regular solvers outgrow the ladder: sudoku difficulty crept up as new
  strategies were found and regulars expected more (Stuart, p. 10).
- [P] Rungs can sit at the top of a ladder unused: Queens' expert chain is
  never needed in the site's library (Queens Game).

### Who climbs

- [E] Players choosing freely often stay on the easy rung; players who go on to
  master the ladder climb as if told to
  ([[sources/ten-2021-humans-monitor-learning-progress|Ten et al. 2021]],
  Results).
- [E] Assigned difficulty: the easiest levels held players longest; chosen
  difficulty: moderate levels did
  ([[sources/lomas-2017-is-difficulty-overrated|Lomas et al. 2017]], abstract;
  [[sources/lomas-2013-optimizing-challenge-educational-game|Lomas et al.
  2013]], pp. 92–95).
- [E] (informal) Solver times show wide spread within each grade: about a tenth
  of solvers struggle with the easiest and a tenth find the hardest easy
  (Stuart, pp. 7–8).

## Variants and contradictions

- **Teach, test, twist** is a rung's life cycle in miniature: present it
  safely, ask for it, then vary it
  ([[sources/level-design-book|Level Design Book]], Pacing).
- **Knowledge ladders** ([[concepts/knowledge-based-progression]]): in *Outer
  Wilds*-style games the rungs are facts about the world, not techniques, but
  the same ordering logic applies [S].
- **People as ladders** (the synthesis's proposal, s. 2 rule 11): the rungs are
  learnable patterns in a character. Untested [S].

> [!contradiction] Combination or something else?
> The synthesis proposes raising difficulty "by combining rules, not by size"
> ([[synthesis/prediction-puzzles-and-story-2026-10-27]], s. 1 rule 7). The
> setters agree on "not by size" (Stuart, p. 2) but escalate along three
> further axes: harder-to-spot single techniques, generalisations that subsume
> earlier ones, and **fewer openings at each stage** (bottlenecks) (Stuart,
> pp. 4, 6). Combination is one axis of several. And Stuart rejects puzzles
> whose difficulty is one spike in an easy solve (p. 5), which a careless
> "combine two rules once" escalation can produce.

> [!contradiction] Climb by default, or stay?
> A ladder assumes players want the next rung. Ten et al. (2021) and Lomas et
> al. (2013; 2017) find many players stay on, or prefer, the easy rung unless
> they chose the harder one or are told to learn. The ladder is offered; it is
> not climbed automatically. See [[concepts/learning-progress]].

## Related

[[concepts/learning-progress]] · [[concepts/puzzle-design]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/competence-and-mastery]] ·
[[concepts/knowledge-based-progression]] · [[concepts/aha-and-insight]] ·
[[concepts/curiosity]] · [[concepts/flow]] ·
[[concepts/ability-and-knowledge-gates]] · [[concepts/puzzle-dependency-charts]]

## Use

### Author side

- Before designing levels, list the rungs: each rule or technique the player
  will come to perceive, in the order they will meet it.
- Give each stretch one new rung, shown first in a form that can be seen
  plainly, then asked for, then mixed with earlier rungs.
- Escalate by what is asked (a new technique, a more general form of an old
  one, two rungs together, fewer ways in), never by size alone.
- Keep the demand even within a piece: no long easy run that ends in one wall.
- Retire a rung once it is mastered: stop asking for it alone and use it only
  as a step toward a harder one.
- Guarantee that every rung can be reached by reasoning, so a stuck player
  knows there is something to find.
- Make the harder rung a visible offer the player chooses, and leave the easier
  rungs open.
- For a long-running series, plan for regulars outgrowing the ladder: new rungs
  must keep arriving.

### Instrument side

- For each piece, record which rungs a full solve requires (a solver trace or a
  designer's tag), and check that the sequence introduces at most one new rung
  per stretch.
- Grade pieces by the hardest rung required and by the number of openings at
  each step, and correlate both with solve time and quit points.
- Flag pieces whose difficulty is concentrated in a single step (a spike in an
  otherwise trivial trace).
- Track, per player, the first piece at which a rung is used unprompted; the
  gap between first exposure and first unprompted use measures how well the
  rung was taught.
- In tests with a choice of pieces, record whether players pick the next rung
  or repeat a mastered one, and how that splits by player.
