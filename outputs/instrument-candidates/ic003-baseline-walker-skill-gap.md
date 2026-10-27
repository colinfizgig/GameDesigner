---
title: Baseline-walker skill gap for IF (first-option, random, informed, oracle)
type: instrument-candidate
status: proposed
grounding: ["[[sources/nielsen-2015-rapp]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[concepts/agency]]", "[[concepts/player-intention]]", "[[sources/mawhorter-choice-poetics]]"]
addresses: "G1 found the promised ending rare (2–9%) under random play but cannot say whether it is earned (reachable by attentive play) or hidden (rare under any play); E1 has no policy other than random"
instrument_page: "[[instruments/walker-metrics]]"
milestone: G1 remainder (oracle, first-option: $0); G2/G3 (informed walker)
created: 2026-10-08
updated: 2026-10-08
---

# Baseline-walker skill gap for IF

## The gap

The walker has two policies: exhaustive and random. Under random play the G1
pitches' promised ending (getting home) is reached in 2–9% of runs and a
careless ending dominates ([[studio/d0-baseline-findings]] §2). The spec calls
this a property to watch, since an earned ending *should* be rarer than a
careless one. But no current measure can tell **earned** (attentive play
reaches it far more often) from **hidden** (rare whatever the player does),
or tell choices that matter from choices that matter only by chance.

## The proposal

Add three policies to the random walker, RAPP-style
([[instruments/walker-metrics]] §12):

| Walker | Chooses by | Cost |
|---|---|---|
| **first-option** (+ last-option twin) | position only | $0 |
| **random** | uniform | built |
| **informed** | an LLM reader seeing only rendered text and choices, told the goal a player would know from the pitch's blurb; no graph access | local model, $0, minutes per run |
| **oracle** | full graph and state; searches for the declared target ending | $0 (a search over the walk) |

On every declared goal (the promised ending; any goal the brief names), report:

- **Consequence gap = oracle − random.** Can choices steer at all?
- **Legibility gap = informed − random.** Can a reader who attends to the text
  steer?
- **Position check**: first-option against last-option against random. If all
  three match informed play on every goal, choices are cosmetic.
- **Foreclosure points** (oracle by-product): choice points where some option
  makes a declared ending unreachable, with depth and whether any earlier text
  signals the stakes.

**Pre-register the expected gap per project** in the instrument record before
measuring (a mood piece may intend a small one); never infer it afterwards.

## Grounding

- [E] Agents of graded strength separate designed arcade games from random ones:
  the strong–weak gap is clear on designed games, small on random ones;
  do-nothing play almost never wins a designed game
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11).
- [T] In a good game, better play should get better outcomes; idle play doing
  as well marks suspect design (same, pp. 2, 11). The IF transfer (attentive
  reading should steer better than random picking) is ours [S].
- [E] LLM agents' relative difficulty tracked human data in strategy games
  (r = 0.87, Slay the Spire Act 1), but strength is not human-likeness: an
  optimiser played best and tracked humans worst
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 5, 10).
  Hence two separate upper walkers: the oracle for controllability, the
  informed reader for legibility.
- [T] Agency needs framing that lets the player predict; influence without
  foresight is a blind choice
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], pp. 4–6). The
  consequence-without-legibility case is exactly this.
- [E] Cheap play-based filters do most of the work in automated evaluation
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7).

## Cost

Oracle and first-option: an afternoon of code, $0, seconds per game (bounded
by the same state cap as the exhaustive walk). Informed walker: a local model
playing perhaps 20 runs per game at a few hundred turns of context each:
minutes per game, $0. Frontier informed walker only if local proves useless
(estimate before running).

## Noise risk

- **The informed walker is stochastic and unvalidated for IF.** Repeat runs,
  report spread; fix model and prompt before the first fold, and never compare
  across them.
- **Bounded oracle.** On games that hit the 150,000-state cap, an oracle failure
  is "not found within bound", not "unreachable".
- **Goal choice.** The gap is only as meaningful as the declared goal; a brief
  with no declared ending conditions cannot be scored.
- **Overlap with the house's play-to-win persona.** Keep the informed walker
  persona-free and goal-directed; the house persona is a separate instrument.

## What result would be informative

- **On d0 games:** a large consequence gap with a small legibility gap means
  the promised ending is *hidden* (choices matter, blindly). A large gap on
  both means it is *earned*. A small consequence gap means choices barely
  steer, whatever the text says. Any of the three is a real finding about the
  bare model, at $0 for most of it.
- **Across folds:** a fold aimed at informed choice (framing stakes, showing the
  lock before the key) should raise the legibility gap without lowering the
  consequence gap; a fold that only adds branches should raise consequence
  and leave legibility flat.
