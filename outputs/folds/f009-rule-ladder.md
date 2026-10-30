---
title: "f009: A rule ladder in S1 and S2"
type: fold
status: measured
target: designer
grounding: ["[[concepts/rule-ladders]]", "[[concepts/learning-progress]]", "[[concepts/curiosity]]", "[[concepts/flow]]", "[[sources/stuart-2007-sudoku-creation-and-grading]]", "[[sources/queens-game-strategy-guide]]", "[[sources/ten-2021-humans-monitor-learning-progress]]", "[[sources/lomas-2013-optimizing-challenge-educational-game]]", "[[sources/lomas-2017-is-difficulty-overrated]]", "[[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/nutt-2011-blow-designing-the-witness]]", "game:out-of-bounds/playtests/2026-10-26-nugget-test/part-b-toy-panel"]
predicts: "On a toy or paper gate played to a fourth pass, the share of players whose day logs name something new on each later pass holds from pass 2 to pass 4 instead of falling; players asked after pass 3 still choose to go on; reports of the repeat as a chore fall against the nugget toy's baseline"
domains: [structure, mechanics, motivation, process]
tags: [fold, rule-ladder, learning-progress, repeat, S1, S2, puzzle-smith, lead-designer]
created: 2026-10-27
updated: 2026-10-29
---

# f009: A rule ladder in S1 and S2

**One fold** (the first after the f008 batch). From [[synthesis/prediction-puzzles-and-story-2026-10-27]] §1 and
the nugget toy's main gap: the order was read off on the first pass, and later passes had nothing new to learn.

## The change

*Only this section is carried into the skins and stage templates.*

**Where:** `authoring/stages/S1-rough-design.md` (a new required section, "The rule ladder") and
`authoring/stages/S2-worked-design.md` (each unit names its rung); `authoring/skins/puzzle-smith.md` and
`authoring/skins/lead-designer.md` (method).

- Plan the game as a ladder of rules the player comes to perceive: laws of the world, techniques, and the patterns of
  its people. For each rung, name what the player can do or foresee once they have it, where they first meet it, and
  where it is used again.
- Give each stretch of play, each pass of a loop and each level a rung of its own. When a stretch offers only a new
  arrangement of rules already held, add a rung or cut the stretch.
- Climb by what is asked of the player (a rule harder to spot, a rule that generalises an earlier one, two rules at
  once, fewer ways in), evenly, never by making the same thing bigger.
- Let most moves succeed. Keep real doubt for the few moves the player stakes, and make the next rung something the
  player chooses to reach for.
- Retire a mastered rule, or fold it into a harder one, once it no longer teaches.
- In a loop, let what the player has learned shorten the work of repeating it, so that later passes are spent on
  new rungs.

## Grounding

- **Content as a ladder of techniques, escalation by what is asked and not by size** [P]: setters hold the clue count
  steady across grades and climb by technique ([[sources/stuart-2007-sudoku-creation-and-grading]]); solving
  communities rank techniques in tiers ([[sources/queens-game-strategy-guide]]). [[concepts/rule-ladders]].
- **Interest tracks improvement** [T]: learning progress and compression progress
  ([[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation]], [[sources/schmidhuber-2010-formal-theory-creativity-fun]]);
  fun as learning, boredom when grokked ([[sources/koster-2003-theory-of-fun]], [P]).
- **People track two signals: being right, and improving** ([[sources/ten-2021-humans-monitor-learning-progress]], [E],
  one online study). Hence "most moves succeed" and "the next rung is chosen".
- **Easy keeps players; hard, chosen, moves them** ([[sources/lomas-2013-optimizing-challenge-educational-game]], [E];
  [[sources/lomas-2017-is-difficulty-overrated]], [E], abstract only).
- **Rules perceived from instances** ([[sources/nutt-2011-blow-designing-the-witness]], [P]).
- **Project evidence:** in the nugget toy all six players read the order on pass 1, and pass 3 was execution with hours
  of waiting (game:out-of-bounds/playtests/2026-10-26-nugget-test/part-b-toy-panel). This is a description
  of what happened, not an example to copy.

## Prediction (pre-registered)

- **Instrument:** a toy or paper gate played through at least a fourth pass, with fresh agent panels as in ic010
  Part B (the "learns each pass" and "continue" measures), and the chore reports in the day logs.
- **Moves:** learns-each-pass holds from pass 2 to pass 4 rather than falling; continuing after pass 3 is actually
  asked and chosen; chore reports fall against the nugget toy.
- **Failure:** learns-each-pass still falls by pass 3, or the ladder exists on paper but the panel's logs name the same
  thing on later passes.
- **Noise:** six agents, same provider; agents lean toward going on. A comparison against the toy is across
  different games, so it is weak; the stronger test is the same run's gate before and after the ladder.

## Risks

- **Over-structuring:** a ladder can turn a place into a curriculum; exploration may read as schooling.
- **Rung inflation:** naming a rung for every pass may produce thin rules.
- **The chore moved, not removed:** shortening repeated work can empty the loop's sense of a lived day; the stoic
  stance values the doing itself.
- **Regresses:** pacing rests (f005) if every stretch must teach.

## Outcome

**Applied 2026-10-27** (Colin: "yes"), before the rethink's S1 runs. It adds:
- "The rule ladder", a required S1 section;
- a rung on every S2 unit;
- puzzle-smith v3 (method 9);
- lead-designer v3.

Not yet measured. It will be measured in both runs' paper gates, which Colin ruled must play through at least a
fourth pass, against the nugget toy's panel as the baseline. The comparison across games is weak (see the
prediction's noise).

**Measured 2026-10-29: partly confirmed** ([[outputs/instrument-candidates/f009-measurement-out-of-bounds]], one
playtest-analyst seat, no new play; reading rule fixed before the data was opened; six clarifications made after,
each flagged, none changing the label). Data: the rethink's gate and retest, both runs (game:out-of-bounds/playtests/
2026-10-28-rethink-s1-gate and 2026-10-28-rethink-s1-retest, at da189bf), against the nugget toy.

- **Something new each pass: confirmed.** In every cell most players' day notes named a rung not named before on days 2
  to 4 (5 or 6 of 6 at the gate; down to 3 or 4 of 6 at the retest, unclear for run B's retest). Against the toy, where
  by day 3 no player named a new rung. The ladder was felt in play, not only on paper.
- **Asked and chosen to go on: confirmed.** All 24 said yes after day 3; 20 of 24 chose a fifth day for a named lead.
- **Repeat as a chore: unclear, and not fallen.** The toy's strict count was 0 of 6, so a fall cannot be shown; strict
  counts were 0 to 3 of 6 per cell, highest in run A's retest. Outside the rule, nearly every reason to stop named
  re-running the known morning: the chore moved from empty waiting to redone known work, which this fold's risks
  named. The ladder runs out at day 5 in every cell, beyond the builds' day-4 scope.
- **Limits:** six agent players per cell, one model family; coded by one seat that knew the run; no same-run
  before/after test (the fold went in before both runs), so the only pre-ladder figure is a different game.

**Reading for the next fold.** The ladder's learning half held; its last bullet (let learning shorten the repeat) did
not show in play. That gap is the waiting field report's subject
([[field-reports/out-of-bounds-2026-10-29-repeat-days-fill-with-waiting]]), a later fold candidate. f013 may now be
applied, on Colin's acceptance; f009 stays applied.
