---
title: Controls and input
type: concept
status: draft
domains: [mechanics, evaluation, aesthetics]
feeds: [handbook, instruments]
evidence: mixed
tags: [controls, input, responsiveness, motion-control, natural-mapping, intuitive-controls, choice-interface, meta-analysis, null-results]
sources: ["[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[sources/johnson-2018-pens-geq-validation]]", "[[sources/jennett-2008-immersion]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/bond-2009-reviews-inform-design]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/interesting-decisions-debate]]", "[[sources/choice-of-games-design-articles]]", "[[sources/swink-2007-game-feel]]", "[[sources/pichlmair-johansen-2022-designing-game-feel]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Controls and input

## Definition

How the player's intentions reach the game, and how promptly and faithfully
the game answers. Two parts: the **scheme** (device and mapping: a classic
pad, a tangible motion controller, whole-body tracking, a mouse, a list of
choices) and the **responsiveness** (latency and fidelity of the response).
In choice-based IF the control is the choice interface: how options are
presented, how quickly they can be read, and whether picking one does what
the player meant [S].

## Claims

### Intuitive controls work through competence

- [E] Intuitive controls improved enjoyment and the wish to play again
  mainly by raising felt competence; their effect shrank once competence was
  in the model ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]],
  pp. 352–353). Presence was also higher with intuitive controls (pp. 352,
  361).
- [E] In independent data, competence and intuitive controls loaded on a
  single factor ([[sources/johnson-2018-pens-geq-validation|Johnson et al. 2018]],
  p. 18); the authors suggest they separate only while a game is still being
  learned (p. 19) [S].
- [E] Control is one of the two game-side factors in the immersion
  questionnaire ([[sources/jennett-2008-immersion|Jennett et al. 2008]],
  pp. 26–27).
- [E] Ease of control is one of five functional design qualities whose effect
  on enjoyment runs partly through deeper experiences
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]],
  pp. 5, 10).
- [E] [S] Good user interaction (fast feedback, controls that disappear,
  functional, customisable) ranked in the top tier of what 2009 reviews
  rewarded, after normalisation
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp.
  420–421).
- [P] Consistent controls and physics are what let Mario 64's players form
  plans and read their failures
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Mario 64
  Game Play").

### Game feel: response over device

- [P] Swink breaks the feel of control into six parts that can be prototyped
  separately: input (the device and how naturally it maps), response (how the
  system turns input into motion), context (the spaces that give motion
  meaning), polish (effects that sell physicality), metaphor (what the
  controlled thing is, which sets expectations) and rules
  ([[sources/swink-2007-game-feel|Swink 2007]], by component).
- [P] Response matters more than the richness of the device: a two-state pad
  gave Super Mario Bros. fluid motion through acceleration and variable jumps,
  while a stick gave Donkey Kong stiff motion (Swink 2007, § Input;
  § Response). This agrees with the pooled data below, where responsiveness
  is the only input factor near significance.
- [P] Support, or streamlining (coyote time, input buffering, aim assist),
  lets the game act on what the player meant rather than what they literally
  pressed
  ([[sources/pichlmair-johansen-2022-designing-game-feel|Pichlmair & Johansen
  2022]], §IV-C). See [[concepts/game-feel-and-juice]],
  [[concepts/player-intention]].

### Input scheme and enjoyment: the meta-analysis

- [E] Control mode is the most-studied input/output factor in the enjoyment
  literature (19 of 70 articles), mostly motion controllers: Wiimote, PS Move,
  steering wheels, Kinect
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 11, 13).
- [M] Motion-based vs classic control: *g* = 0.18 [−0.16, 0.52], k = 5,
  *p* = .29, I² = 80% (p. 16). Near-bounded null.
- [M] Tangible motion controller vs classic controller: *g* = −0.01
  [−0.41, 0.38], k = 4, *p* = .96, I² = 84% (p. 16). Near-bounded null.
- [M] Body-motion vs tangible motion control: *g* = 0.12 [−0.35, 0.59], k = 6,
  *p* = .61, I² = 82% (p. 16); studies split in direction (p. 17).
- [M] **High vs low control responsiveness**: *g* = 0.52 [−0.06, 1.09], k = 2,
  *p* = .08, **I² = 0%** (p. 16). Not significant, but consistent across the
  two studies; the input variable most likely to show an enjoyment effect.
- [E] Controller physical realism, a left-handed configuration and a paper
  sketching interface were reviewed but not pooled (p. 13).

### Choice interfaces

- [P] Too many options cause analysis paralysis and lower satisfaction;
  dominated options add friction without interest
  ([[sources/interesting-decisions-debate|Compton 2019]]).
- [P] Option text should show what the protagonist is trying to do, and
  where a skill is tested, roughly how hard, so outcomes do not betray the
  player's intent ([[sources/choice-of-games-design-articles|Slitt 2016]]).
  See [[concepts/player-intention]].

## Contradictions

> [!contradiction] "Natural controls are more fun" (lore)
> Strong in the motion-control era, and argued by several reviewed primary
> studies by title (e.g. Skalski et al. 2011, not pooled; McGloin et al.
> 2011, pooled; pp. 13, 32, 37, 42; neither read here). The pooled effects of motion, tangible and body control on enjoyment
> are trivial and non-significant, and two of the three intervals nearly rule
> out anything beyond a small effect (Caroux & Pujol 2023, p. 16). What
> survives is responsiveness, and the competence route of Ryan et al.:
> controls matter by getting out of the way, not by being novel.

## Related

[[concepts/competence-and-mastery]] · [[concepts/feedback-and-legibility]] ·
[[concepts/immersion-and-presence]] · [[concepts/annoyance-and-friction]] ·
[[concepts/player-intention]] · [[concepts/fun]] ·
[[concepts/game-feel-and-juice]] · [[frameworks/pens-and-sdt-in-games]]

## Use

### Author side

- Choose an input scheme for its fit with the fiction, for access, and for the
  actions the game asks of the player, not as a source of fun in itself.
- Make the game answer the player's input promptly and faithfully.
- Tune the response, not only the mapping: how a body starts and stops, the
  weight of a door, the travel of a lever; and quietly give the player what
  they clearly reached for.
- In choice-based fiction, keep menus short, options distinct, and option
  text clear about what the protagonist is attempting.
- Keep the choice interface consistent, so players stop noticing it.

### Instrument side

- When input latency or mapping changes, measure enjoyment and presence
  separately; responsiveness is the input variable with the best (still
  marginal) evidence.
- For practised players, read competence and interface ease as one signal.
- In IF, measure option count per choice and words per option; flag menus
  beyond the brief's limit.
- Ask readers to state what each option attempts; mismatches with the
  outcome flag interface faults, not challenge.
