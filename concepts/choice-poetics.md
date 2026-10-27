---
title: Choice poetics
type: concept
status: draft
domains: [choice, narrative, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: theoretical
tags: [choice-poetics, framing, options, outcomes, modes-of-engagement, choice-idioms, prospective-retrospective, undertale, papers-please]
sources: ["[[sources/mawhorter-choice-poetics]]", "[[sources/choice-of-games-design-articles]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Choice poetics

## Definition

A formalist theory, developed by Peter Mawhorter with Mateas, Wardrip-Fruin,
Jhala and others at UC Santa Cruz, of how a narrative choice affects the
person making it. A **choice structure** is its **framing** (what precedes the
options), its **options**, and its **outcomes**; its effect depends on the
player's goals and **mode of engagement**. The theory names recurring
**choice idioms**, lists the **dimensions of experience** a choice can shape,
and offers a four-step analysis. It was built partly so a computer could
generate choices with intended effects, which makes it unusually close to this
vault's purpose.

## Claims

- [T] A choice is framing plus options plus outcomes; framing and option text
  together create the expectations that outcomes then meet or break
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], p. 1).
- [T] The same choice lands differently under different modes of
  engagement (avatar, role, power, exploratory, analytical, critical play),
  and for in-world vs out-of-world motives
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], pp. 3–4).
- [T] Idioms work as micro-theories, each with a typical effect: dilemma,
  false choice, blind choice, flavor choice, delayed effect, dead end, puzzle
  choice, unchoice ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]],
  pp. 4–5).
- [T] Dimensions of experience a choice can shape: agency, influence,
  autonomy, identification, transportation, absorption, responsibility,
  regret ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], summary
  of the research lines).
- [T] Agency needs informed control; influence does not
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], p. 6).
- [T] For role-play, make choices internal (attitudes and actions of the
  character rather than stats), use dilemmas that are hard from the
  character's point of view, and let outcomes depend on the persona the
  player has built ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]],
  p. 7).
- [T] The four-step analysis: model the player's goals; list the outcomes
  each option suggests and their likelihood; label prospective impressions
  (advances or hinders a goal for likely outcomes, enables or threatens for
  uncertain ones); then label retrospective impressions after the actual
  outcomes, and compare ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]],
  pp. 1–2).
- [T] *Undertale*'s fight-or-spare choice pushes a power-seeking player model
  toward fighting and a story-seeking model toward sparing; adding a
  sacrifice to an option can deepen attachment to it
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]], pp. 5–9).
- [T] In *Papers, Please*, uncertainty turns a moral dilemma into a lopsided
  choice that breeds complicity
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]], pp. 10–13).
  See [[concepts/systemic-dilemmas]].
- [T] Stating player goals explicitly makes an analysis testable:
  disagreements can be traced, and alternative models run
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]], pp. 11, 13).

## Limits

- No player data in either paper; the 2018 readings agree with earlier
  critics, which the authors treat as a sanity check, not validation.
- Scope is explicit, discrete, protagonist-action choices; continuous and
  implicit choice is set aside (2014, pp. 1–2, 4).
- The player models are idealised; real players mix modes.

> [!contradiction] Two taxonomies, overlapping names
> Mawhorter et al.'s idioms and Choice of Games' choice functions
> ([[sources/choice-of-games-design-articles|Hill 2017a]]) overlap under
> different names: "flavor" appears in both with slightly different
> meanings, and Hill's "fake" is close to Mawhorter's "false". Choice poetics
> sorts choices by the *experience* they tend to produce; Hill sorts them by
> the *job* they do in a stat-driven structure. The mapping is on
> [[concepts/choice-idioms-small-scale]]. Neither is prescriptive about the
> other's categories.

> [!studio] A method built for simulated players
> The four-step analysis runs on explicit player models, which is what the
> studio's house personas are ([[studio/studio-mode-architecture]], Part E,
> E3). Prospective-vs-retrospective tables under two or more goal-sets are a
> candidate instrument for G3. The same analysis, run by the designer on its
> own key choices before drafting, is a craft habit, and should be written
> for the handbook in craft terms, not as a check.

## Related

[[concepts/choice-idioms-small-scale]] · [[concepts/meaningful-choice]] ·
[[concepts/false-choice]] · [[concepts/agency]] ·
[[concepts/player-intention]] · [[concepts/systemic-dilemmas]] ·
[[concepts/player-types-and-personas]] · [[concepts/llm-playtesters]] ·
[[concepts/persona-simulation]]

## Use

### Author side

- Draft a choice's framing as deliberately as its options; the framing is
  what lets the player expect anything.
- Decide which idiom each choice is (dilemma, flavor, delayed effect, blind,
  false, unchoice) and what feeling it is for, before writing it.
- For each key choice, imagine at least two kinds of player (one chasing
  power, one playing a character, one exploring) and make sure each option
  serves some goal for one of them.
- Treat uncertainty as a dial: clarity gives the player control; withheld
  facts give unease, complicity or regret. Set it per choice.
- To seed regret, let the player later glimpse what the other option held.
- For role-play, make choices about the character's stance and reasons, and
  let outcomes answer the character the player has built.

### Instrument side

- Under two or more explicit player models, label each option advances,
  hinders, enables or threatens; an option with no positive label in any
  model is dominated.
- Predict outcomes from framing alone, then compare with actual outcomes;
  large gaps mark blind or surprising choices, intended or not.
- Tag every choice by idiom and compare the distribution with the brief.
- Run simulated players with different goal-sets and check whether the key
  choices separate them as designed.
