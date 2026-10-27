---
title: Feedback and legibility
type: concept
status: draft
domains: [mechanics, choice, evaluation, narrative]
feeds: [handbook, instruments]
evidence: mixed
tags: [feedback, legibility, perceivable-consequence, acknowledgement, effectance, juiciness, progress-feedback, responsiveness, standing, hidden-state]
sources: ["[[sources/mda-framework]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/bond-2009-reviews-inform-design]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/interesting-decisions-debate]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/choice-of-games-design-articles]]", "[[sources/sterchi-2005-sanity-system-patent]]", "[[sources/jefferies-2018-shadows-of-doubt-devblog-10]]", "[[sources/kao-2024-juicy-feedback-motivation]]", "[[sources/pichlmair-johansen-2022-designing-game-feel]]", "[[sources/veldkamp-2020-escape-education]]", "[[sources/elumir-2018-2019-escape-room-puzzle-design]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Feedback and legibility

## Definition

Whether players can see the effects of their actions, where they stand, and
what it takes to succeed. Church's name for the core of it is **perceivable
consequence**: the world reacts clearly enough that the player sees what
happened and why
([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Mario 64
Game Play"). In choice-based IF, feedback is mostly prose: the text answers
the choice, now and later.

This page is about feedback to the player. System feedback loops (positive
and negative feedback in the game's dynamics) are on
[[concepts/feedback-loops]].

## Origin

Church's formal abstract design tools (1999); MDA's aesthetic models (2004);
IF practice (inkle, Choice of Games); flow and GameFlow's "immediate
feedback".

## Claims

### Why it matters

- [P] Competitive play needs clear feedback on who is winning; a player who
  sees no win condition, or believes they cannot win, loses interest
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] A balancing rule that needs complex calculation can stop players
  tracking their standing, and with it their investment (p. 4).
- [P] Consistent rules and visible goals let players form plans and make
  sense of failure, so they learn rather than feel cheated
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Mario 64
  Game Play"). See [[concepts/player-intention]].
- [P] Meaningful choice needs comprehension as well as consequence; opaque
  systems take the fun from the player
  ([[sources/interesting-decisions-debate|Johnson 2009]], lesson 4).
- [T] Flow needs immediate feedback and clear goals
  ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 3).
- [E] Progress feedback and clarity of goals and rules are among the
  functional qualities whose effect on enjoyment runs through mastery,
  curiosity and autonomy
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]],
  pp. 5, 10).
- [E] [S] Good user interaction, including fast feedback, ranked in the top
  tier of what 2009 reviews rewarded, after normalisation; bad interaction in
  the second tier of what they punished
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp.
  420–421).
- [P] Make the first action obvious and reward it; let the world remember
  what the player did
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1511).

### Feedback in choice-based fiction

- [E] Acknowledging each choice in the text preserved felt agency close to
  real branching on most items; branching still won on whether the story
  would have differed. Acknowledgement alone beat silence on only one item
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 9–10).
- [P] Acknowledge in the fiction, not with notifications that a variable
  changed, which expose the designer and break immersion (Ingold, reported in
  [[sources/inkle-ingold-choice-and-ink|Gross 2021]]).
- [P] Option text should show the stakes, the skill tested and roughly how
  hard, so outcomes do not betray what the player meant
  ([[sources/choice-of-games-design-articles|Slitt 2016]]).

### Feedback and the enjoyment meta-analysis

- [E] Four reviewed articles manipulated in-game feedback: presence or
  absence, visual appearance (including "juiciness"; Kao 2020), effectance
  (the felt influence of one's actions on the world; Klimmt et al. 2007),
  leaderboards (Bowey et al. 2015) and progress feedback (Siemens et al. 2015)
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  p. 13). **Feedback was not pooled** (pp. 21–22); there is no effect size,
  and the authors say exclusion does not mean no effect (p. 22).
- [M] The closest pooled factor, control responsiveness (how promptly the
  game answers input), trended positive: *g* = 0.52 [−0.06, 1.09], k = 2,
  *p* = .08, I² = 0% (p. 16).
- [M] Sound effects, partly a feedback channel, showed no pooled effect:
  *g* = 0.26 [−0.24, 0.76], k = 3 (p. 16).

### Juice: proportion and success

"Juice" is amplified feedback, in excess of what the mechanics need. See
[[concepts/game-feel-and-juice]].

- [E] The largest pre-registered test so far (N = 1,699, one action RPG):
  amplified feedback on every action *lowered* felt competence (b = −.43) and
  effectance against a plain version; feedback amplified only on success
  raised competence (b = .45), effectance and curiosity; random variety in the
  effects did nothing for curiosity
  ([[sources/kao-2024-juicy-feedback-motivation|Kao et al. 2024]], p. 9).
- [S] The authors' explanation: effects on every swing buried the hit
  feedback, so players could not tell which action caused what (Kao et al.
  2024, pp. 9–10). Juice is not a free gain; it works when it tells the player
  what their action achieved.
- [P] Juice ranks events by importance; too much makes it hard to tell which
  feedback matters, unless the excess is itself the point, as in a toy
  ([[sources/pichlmair-johansen-2022-designing-game-feel|Pichlmair & Johansen
  2022]], §II-B).
- [E] (reported practice) A lock gives immediate, unambiguous feedback on
  whether the player was right, which educators named as a strength of the
  escape-room form
  ([[sources/veldkamp-2020-escape-education|Veldkamp et al. 2020]], thesis
  p. 48).
- [P] Signal right and wrong actions clearly; good feedback reduces the need
  for hints
  ([[sources/elumir-2018-2019-escape-room-puzzle-design|Elumir 2018]],
  r. 10). See [[concepts/hint-systems]].

### Legibility has a cost

- [T] Points and badges give immediate feedback and a way to rate an
  activity that is simpler than understanding it
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 132);
  that simplicity is also what players learn to game (p. 132). See
  [[concepts/proxy-scoring-and-gaming-the-system]].
- [P] In a sanity system, false signals that stop when examined teach the
  player to distrust their senses
  ([[sources/sterchi-2005-sanity-system-patent|Sterchi et al. 2005]],
  description). Deliberate illegibility is a tool in weird work.
- [P] Deduction itself can be made visible. *Shadows of Doubt*'s case board
  passes an incrimination quantity along the links between pieces of
  evidence, capped by each link's reliability, with each string's colour,
  width and motion showing amount, reliability and direction
  ([[sources/jefferies-2018-shadows-of-doubt-devblog-10|Jefferies 2018]], n.p., case board). Whether it helps players reason or lets them
  follow the meter instead is untested [S]; see the legibility-versus-fidelity
  callout below.

## Contradictions

> [!contradiction] Show the consequence, or hide the machinery?
> Church and Fendt et al. want consequence visible; Ingold wants the
> machinery hidden. The conflict is smaller than it looks: both want the
> consequence shown *in the fiction*, and differ on whether the state itself
> should surface. Choice of Games shows stats openly; Ingold dislikes
> surfacing state changes at all. Visible vs hidden state is a live choice
> per project. See [[concepts/state-tracking]].

> [!contradiction] Legibility vs fidelity
> A simple score is legible because it simplifies, and players optimise the
> simplification (Knaving & Björk 2013, p. 132). MDA's warning runs the other
> way: a faithful but complex rule stops players tracking where they stand
> (Hunicke et al. 2004, p. 4). Legibility and fidelity trade off.

> [!contradiction] Legibility vs dread
> Weird and horror design withholds: unclear limits of perception, false
> signals, a held-open question. Legibility of consequence and illegibility
> of the threat can coexist only if the piece decides which is which [S]. See
> [[concepts/held-open-ambiguity]], [[concepts/dread-and-withholding]].

> [!question] "Juice" and enjoyment (answered in part)
> The lore that feedback polish ("juice") raises enjoyment still has **no
> meta-analytic test** in the vault, for or against. Kao (2020) was reviewed
> and not pooled (Caroux & Pujol 2023, p. 13). Kao et al. (2024) now give a
> partial, single-study answer: proportion and success-dependence decide
> whether juice helps or harms competence, and enjoyment ratings barely moved
> while curiosity and continued play did (pp. 9, 12). Untested for slow,
> turn-based or puzzle play (p. 14).

> [!studio] Perceivable consequence in the studio
> The designer's notes on drafts ask whether the consequence is perceivable
> ([[studio/studio-mode-architecture]], C2), and "perceivable consequence"
> also appears among the per-choice rubric concepts on the instrument side
> (E4). The two must stay in different words (CLAUDE.md §2). The state
> ledger's "written-never-read" check is a structural precondition: a
> variable that is never read cannot produce a perceivable consequence.

## Related

[[concepts/player-intention]] · [[concepts/agency]] ·
[[concepts/false-choice]] · [[concepts/meaningful-choice]] ·
[[concepts/state-tracking]] · [[concepts/designer-and-player-perspectives]] ·
[[concepts/controls-and-input]] · [[concepts/rewards-and-reinforcement]] ·
[[concepts/competence-and-mastery]] · [[concepts/annoyance-and-friction]] ·
[[concepts/feedback-loops]] · [[concepts/game-feel-and-juice]] · [[lit/kao-dominic]] ·
[[frameworks/formal-abstract-design-tools]] · [[frameworks/mda]]

## Use

### Author side

- Answer every choice in the text, specifically and at once, in the world's
  own voice.
- When a choice has a delayed effect, show at least a trace of it soon after,
  and call it back when it pays off.
- Before a significant choice, give the player enough to read the situation:
  stakes, likely reactions, where they stand.
- Make standing and consequence readable without arithmetic; prefer
  corrections the player can see and reason about.
- Decide per project whether state is shown or felt, and keep to it.
- In weird work, keep consequences readable and the threat unreadable, and
  know which is which.
- Answer routine actions quietly and success emphatically, scaled to what was
  achieved; never let one signal hide another.

### Instrument side

- Measure the acknowledgement rate: the share of choices whose next passage
  differs by option.
- Measure latency, in passages, from a choice to the first text that
  reflects it.
- At checkpoints, ask whether the player can say where they stand and what a
  choice will likely do; compare with the state model.
- Count variables written and never read, which can never surface.
- When testing feedback changes, measure enjoyment and a legibility check
  separately; the enjoyment effect of feedback is untested at pooled level, and
  in the one large study curiosity and voluntary play moved where enjoyment
  did not (Kao et al. 2024).
- Occlusion check: from a clip, can a viewer tell which action caused which
  effect?
