---
title: Game design elements
type: concept
status: draft
domains: [mechanics, gamification, process, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [game-design-elements, five-levels, interface-patterns, mechanics, design-principles, game-models, design-methods, family-resemblance, manipulable-factors, meta-analysis]
sources: ["[[sources/deterding-2011-defining-gamification]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/mda-framework]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/abeele-2020-player-experience-inventory]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Game design elements

## Definition

The building blocks characteristic of games. Two sources define the term for
different purposes:

- **Deterding et al. (2011)**, for gamification: elements found in most games,
  readily associated with games, and significant in gameplay, at **five levels
  of abstraction**
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
  p. 12).
- **Caroux & Pujol (2023)**, for experimental research: elements a designer or
  developer can manipulate, in software or hardware, grouped as in-game
  contents, input/output information and multiplayer aspects
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 4, 10).

### Deterding et al.'s five levels (p. 12, Table 1)

| Level | Examples given |
|---|---|
| Interface design patterns | badge, leaderboard, level |
| Game design patterns and mechanics | time constraint, limited resources, turns |
| Design principles and heuristics | enduring play, clear goals, variety of styles |
| Game models | MDA; challenge, fantasy, curiosity; game design atoms; CEGE |
| Game design methods | playtesting, playcentric design, values-conscious design |

### Caroux & Pujol's manipulable factors (pp. 10–11)

| Aspect | Factors (articles in the enjoyment review) |
|---|---|
| In-game contents | difficulty (17), gameplay mechanics (6), avatar (5), narrative (4), feedback (4), rewards (3) |
| Input/output information | control mode (19), display mode (6), visual interface (5), auditory interface (4), combined display and control (1) |
| Multiplayer | co-player nature (5), co-playing mode (4), online play (3) |

## Origin

Deterding et al. (2011) for the five-level model ([[lit/deterding-sebastian]]);
Caroux et al. (2015) for the taxonomy Caroux & Pujol reuse ([[lit/caroux-loic]]).

## Claims

- [T] Mechanics and game design patterns are more abstract than interface
  patterns, because many interface elements can implement one mechanic
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
  p. 12).
- [T] Elements form a family-resemblance set: a strict reading (only elements
  unique to games) is empty, and a liberal one (anything in any game) is
  boundless (p. 12).
- [T] None of Reeves and Read's ten ingredients of great games is
  game-specific or gameful on its own, and which elements matter varies by
  genre (avatars in action games, not in card games) (p. 11).
- [T] Elements are best understood as *affording* gameful interpretations
  rather than *being* gameful (p. 11).
- [P] MDA's examples of mechanics: shuffling, trick-taking, betting; weapons,
  ammunition, spawn points ([[sources/mda-framework|Hunicke et al. 2004]],
  p. 4).
- [T] No game component can be evaluated in isolation from its effect on
  system behaviour and player experience (p. 4).
- [E] The experimental literature on enjoyment is lopsided: control mode (19
  articles) and difficulty (17) dominate, while narrative (4), feedback (4)
  and rewards (3) are thin
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  p. 11).
- [M] Pooled single-factor effects on enjoyment are small or null: one of 13
  analyses (music) was significant, and nine of 13 had I² above 75% (pp.
  16–17). See [[concepts/fun]] for the full table and for what was not pooled.
- [E] Functional consequences of design (ease of control, challenge, progress
  feedback, clarity of goals and rules, audiovisual appeal) affect enjoyment
  partly through psychosocial ones
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]],
  p. 10). Elements act through what they make the player feel.

## Contradictions

> [!contradiction] Where do mechanics sit?
> Deterding et al. put badges and levels at an interface level below
> mechanics (p. 12). MDA defines mechanics both as data and algorithms and as
> actions afforded to the player
> ([[sources/mda-framework|Hunicke et al. 2004]], pp. 2–3). Caroux & Pujol's
> taxonomy puts difficulty, narrative and rewards side by side as "in-game
> contents" (p. 10). The levels are not commensurable across sources; say
> which scheme is in use.

> [!contradiction] A framework filed as an element
> Deterding et al. list MDA itself as a "game model" level element (p. 12).
> MDA's central claim is that no part can be judged apart from the whole
> (Hunicke et al. 2004, p. 4).

> [!contradiction] Element catalogues vs heterogeneity
> Element thinking assumes a game is better for having element X. The
> enjoyment meta-analysis finds effects that differ in size and direction
> between studies (p. 17), and its authors propose player traits and game
> context as moderators (pp. 19–20). The evidence favours reasoning about
> elements in combination and context [S].

## Related

[[concepts/gamification]] · [[concepts/rewards-and-reinforcement]] ·
[[concepts/fun]] · [[concepts/meta-games-and-achievements]] ·
[[concepts/feedback-and-legibility]] · [[frameworks/mda]] ·
[[frameworks/game-design-patterns-bjork]] · [[frameworks/mechanics-as-verbs]]

## Use

### Author side

- When proposing anything, say which level it sits at: an interface pattern
  (a meter, a badge), a mechanic (a clock, a scarce resource), a principle
  (clear goals), a model (a set of target experiences), or a method (a test
  plan).
- Do not count an interface pattern as a decision. A progress bar adds no
  choice; make sure the interest of a design rests on its mechanics and
  principles.
- Justify every element by its role in the whole design and the experience it
  serves; expect the same element to help one design and hurt another.

### Instrument side

- Audit a design's features by level and report the share at each.
- Design single-element ablations expecting small, context-specific effects,
  with player type or persona as a factor.
- Note which elements have pooled evidence (mostly hardware and interface)
  and which have none (narrative, rewards, feedback, mechanics) before
  setting expectations for a test.
