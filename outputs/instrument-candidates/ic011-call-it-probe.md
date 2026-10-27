---
title: "ic011: The call-it probe"
type: instrument-candidate
status: proposed
domains: [playtesting, evaluation, narrative]
operationalises: ["[[concepts/meta-prediction]]", "[[concepts/learning-progress]]", "[[concepts/the-makers-contract]]", "[[concepts/the-reveal-and-explained-mode]]"]
created: 2026-10-27
updated: 2026-10-27
---

# ic011: The call-it probe

**Instrument side. Never loaded into an author seat.** Measures how early players foresee a work's turns, and from
which level they foresee them. Pairs with fold f010 ([[outputs/folds/f010-priors-step]]).

## What it observes
When a player first correctly foresees:
- the ending;
- the main turn, if there is one;
- the next thing they will learn (the next rung of the rule ladder).

It also observes, for each correct call, what the player says they based it on.

## How
- **The key.** Before the panel runs, the analyst seals a short key from the design: the ending, the main turn and the
  rung order. The author seats do not see the probe's results until the run is scored.
- **When players are asked.** At fixed points only: after reading the pitch or intro, at the end of the first pass, at
  the midpoint, and before the last stretch. The prompt is neutral: *what do you think happens in the end, and is
  there anything you think is not what it seems? What do you expect to learn next?*
- **What counts as a correct call.** The analyst matches each answer to the key, blind to which player or model gave
  it. A call counts as correct when it names the substance; vague hedges ("something bad happens") do not count.
- **Coding the basis.** The analyst codes the stated basis of each correct call to a level:
  - the work's own logic;
  - genre and convention;
  - the maker's craft;
  - the production;
  - the form.
- **Fairness.** After the end, each player answers one question: *looking back, could you have seen it coming from
  what the game showed?* This separates a fair turn from a cheat.

## Reading
- **Main measure:** the earliest probe point at which half the panel has called the ending correctly.
- **Secondary measures:** the level mix of the bases; the fairness answers; per-rung foresight. A ladder whose next
  rung is always foreseen has stopped teaching.
- **What a reading supports.** An early call from genre with high fairness suggests a default ending delivered
  fairly. An early call from the work's own clues suggests the clues are over-signalled. A late call with low fairness
  suggests a cheat.

## Known noise
- **Asking primes prediction.** Asking players changes how they play and read. Keep the points few and fixed, and
  compare only across runs that use the same points.
- **Agent panels are hyper-literate.** Models have read most of what exists and will call conventions very early.
  Compare agent panels with agent panels and humans with humans, never across the two.
- **Players hedge.** Many will name several endings. Score only the first committed answer at each point.
- **The key is itself an interpretation.** A held question should have no "correct" call; mark it held in the key and
  score only whether players settle it.

## Pre-registration
Thresholds for a fold's success are set in the fold's prediction (e.g. f010) before a run, not here.
