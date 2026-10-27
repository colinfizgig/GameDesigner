---
title: Formal Abstract Design Tools (Church)
type: framework
status: draft
domains: [choice, mechanics, narrative, process]
feeds: [handbook, instruments]
evidence: practitioner
tags: [fadt, church, intention, perceivable-consequence, story, design-vocabulary, looking-glass]
sources: ["[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/mawhorter-choice-poetics]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Formal Abstract Design Tools (Church)

Doug Church's 1999 *Game Developer* essay, written from Looking Glass Studios
experience, argues that game design lacks a shared vocabulary, so lessons stay
trapped in single genres. He proposes **formal abstract design tools**: named,
genre-independent concepts a designer can reach for deliberately. Author:
[[lit/church-doug]].

## The parts

Church works out three tools and invites the field to add more:

1. **Intention.** The player forms an implementable plan of their own in
   response to the situation ([[concepts/player-intention]]).
2. **Perceivable consequence.** The world reacts clearly enough for the
   player to see what happened and why
   ([[concepts/feedback-and-legibility]]).
3. **Story.** The narrative thread that binds play, whether designer-led or
   arising from play (sports games) ([[concepts/embedded-vs-emergent-narrative]]).

The tools can cooperate, conflict or confuse each other.

## Claims

- [P] Without shared, precise terms, designers cannot analyse past "fun or
  not fun" or carry lessons across genres
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], How Do We
  Talk About Games?).
- [P] Consistent controls and physics plus several visible goals let players
  plan, and make failures understandable
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], Mario 64
  Game Play).
- [P] Story and intention pull against each other: the more the designer
  dictates events, the less room for the player's plans and visible
  consequences ([[sources/church-1999-formal-abstract-design-tools|Church 1999]],
  Using Multiple Tools).
- [P] Some games keep both by giving each its own mode: JRPGs run story in
  exploration and cutscenes, intention and consequence in combat
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], Concrete
  Cases of Multiple Tool Use).
- [P] The tools serve a vision; they are not ingredients to mix for their own
  sake ([[sources/church-1999-formal-abstract-design-tools|Church 1999]],
  Ahhh, So What?).
- [E] In choice-based text, perceivable consequence can be supplied by
  answering each choice in the text, which preserved most felt agency
  relative to real branching
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], p. 10).
- [T] Informed control (framing that lets the player predict) is Mawhorter
  et al.'s later, narrative restatement of intention
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], p. 6).

## What it is for

A vocabulary for analysis and deliberate design, and the earliest of the
named-concept frameworks: MDA and Björk and Holopainen's patterns took up
Church's call (see [[frameworks/mda]], [[frameworks/game-design-patterns-bjork]]).

## Known critiques and limits

- Only three tools are worked out.
- Written for real-time 3D action games. In choice-based text, consequence
  is shown in prose, often after a delay, so "perceivable" needs translation:
  answered in the text, near-term, traceable to the choice.
- Practitioner argument by example; no data.

> [!contradiction] Must story and intention be separated?
> Church finds them in tension and resolves it by mode separation. Ingold's
> inkle practice (reported in [[sources/inkle-ingold-choice-and-ink|Gross 2021]])
> keeps both inside the same bounded scene: the plot's entry and exit are
> fixed (story), while the player's choices shape the emotional interplay
> within it (intention and consequence at the satellite level). The two
> agree that a fixed plot point should not pretend to be open.

> [!studio] Wall note
> Church's intention is named among the concepts of studio E4's per-choice
> rubric ([[studio/studio-mode-architecture]], Part E). Its instrument
> wording belongs in `instruments/`; the Author side below is written apart.

## Concepts

[[concepts/player-intention]] · [[concepts/feedback-and-legibility]] ·
[[concepts/meaningful-choice]] · [[concepts/agency]] ·
[[concepts/ludonarrative-fit]] · [[concepts/embedded-vs-emergent-narrative]] ·
[[frameworks/mda]]

## Use

### Author side

- Before a significant choice, make sure the player knows enough (stakes,
  likely reactions, their own standing) to form a plan rather than guess.
- After a choice, let the text register its effect soon and in terms the
  player can trace back to what they chose.
- Mark which scenes the plot leads and which the player's plans lead; do not
  present a fixed scene as open.
- Keep the world's rules consistent so the player can reason forward.

### Instrument side

- From the text before a choice, ask readers what each option will likely
  do; compare with the outcome.
- Count passages between a choice and the first text that reflects it.
- Audit each variable's tests for consistent direction across the work.
- Label each scene plot-led or plan-led and compare the proportion with the
  brief.
