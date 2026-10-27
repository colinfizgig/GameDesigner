---
title: "f006: Build dilemmas from state pressure, with costs that differ in kind"
type: fold
status: proposed
target: designer
grounding: ["[[concepts/systemic-dilemmas]]", "[[concepts/meaningful-choice]]", "[[concepts/state-tracking]]", "[[concepts/autonomy-support]]", "[[concepts/parable-narratives]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/iten-meaningful-choices]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/choice-of-games-design-articles]]", "[[sources/lu-2026-narrative-and-sdt]]"]
predicts: "Per-choice rubric up on dilemma beats (G3). Random and informed walkers: end states spread across more protagonist outcomes, none dominant. State ledger: every option at a dilemma beat writes a tracked cost. Stop-rule instruments: per-choice rubric up, house quit depth not down."
domains: [choice, systems, narrative]
tags: [fold, G3, G6, dilemma, state-pressure, cost-in-kind, parable]
created: 2026-10-08
updated: 2026-10-08
---

# f006: Build dilemmas from state pressure, with costs that differ in kind

## The change

*Only this section is carried into the designer spec.*

**Let hard choices grow out of what the player is carrying.**

- Where the pitch holds a hard choice, build the pressure that brings it
  before the choice itself: a recurring task, something a dependant needs, a
  rule or circumstance that tightens, a store that runs down. Put each of
  these in the state model.
- Let the dilemma arrive from that pressure, so the player reaches it through
  their own earlier play and its weight depends on what they now hold.
- Make each option cost something the player has reason to value, and make
  the costs differ in kind: money against a person, safety against
  conscience, the goal against a promise. Record each cost as state a later
  unit reads.
- Put a person the player has come to care about inside every choice that
  carries this kind of weight.
- Where the pressure recurs, let the dilemma return in a new form, shaped by
  what the state now says.
- Decide whether the piece teaches (one value is reliably rewarded) or costs
  (no option comes free). Say which in the brief, and keep to it.
- Where the pitch holds no hard choice, say so in the brief and leave this
  out.

## Grounding

- [[concepts/systemic-dilemmas]]
  - [T] In *Papers, Please*, income, time, family needs and tightening
    regulations make honest play steadily harder, and dilemmas arise from
    rules first and scripts second; how the player engages the rules decides
    which protagonist story unfolds
    ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]],
    pp. 47–48).
  - [T] When the moral options pay out about the same, the choice becomes
    economic rather than ethical
    ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]]).
    [S, ours] Hence costs that differ in kind, not merely balance.
  - [T] Doubt about the facts tilts a balanced dilemma toward complicity, and
    withheld outcomes keep the unease alive
    ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]], pp. 10–13).
- [[concepts/meaningful-choice]]: [E] choices players remember as meaningful
  usually set a moral option against a strategic or emotional one, came with
  understood consequences, and almost always involved another character
  ([[sources/iten-meaningful-choices|Iten et al. 2017]], abstract only;
  sample and effect sizes unknown to us).
- [P] No option should be obviously right; opposed stats keep options viable
  ([[sources/choice-of-games-design-articles|Fabulich 2011b, 2011c]]).
- [[concepts/state-tracking]]: [P] stats should embody the core conflicts and
  be both moved and tested.
- [[concepts/parable-narratives]] and [[concepts/autonomy-support]]: [S] Lu &
  Moller propose parable structures that reward intrinsic goals
  ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 508); a
  structure that reliably rewards one value turns a dilemma into a test. The
  change makes the piece choose and declare.

## Prediction

**When.** Its proper instruments are G3 (per-choice judge, house). Apply at
G6, after f001–f003. It applies only to pitches with a hard choice; record
which dev pitches declared one. If none do, the fold cannot be measured on
the current dev set: add a dev pitch built around a hard choice first
(open decision J7).

- **Per-choice rubric (primary, stop-rule):** up on beats the brief marks as
  dilemmas.
- **End-state spread (bot walkers, $0):** across random-walker runs, the
  values of the declared tension variables at the ending spread over more
  distinct protagonist outcomes; no single outcome takes most runs.
- **State ledger:** every option at a dilemma beat writes a cost that a later
  unit reads.
- **House quit depth:** no regression.

**Failure:** per-choice rubric on dilemma beats inside the noise floor; or
end-state spread unchanged; or house quit depth regressing beyond the floor
(pressure loops felt as grind).

## Risks

- **Structure pull.** Recurring pressure favours loop shapes (Loop-and-Grow,
  Floating Modules). That could narrow f001's between-pitch spread. Re-check
  the graph gate's pattern distance after applying.
- **Grind.** Pressure that recurs without variation tires a player. Watch
  quit points at repeated beats.
- **State growth.** More tracked costs, larger walk spaces; report
  truncation.
- **A hidden parable.** The designer may declare "costs" and still reward
  one value. Compare outcome quality by option across walker runs.
- **Wall check.** No rubric criterion (tradeoff, dominance) is named in the
  change; *Papers, Please* stays in Grounding and does not enter the spec.

## Outcome

