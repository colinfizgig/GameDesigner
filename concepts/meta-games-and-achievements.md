---
title: Meta-games and achievements
type: concept
status: draft
domains: [gamification, mechanics, motivation]
feeds: [handbook, instruments]
evidence: theoretical
tags: [meta-games, achievements, trackers, completion, unlocks, ending-gallery, opt-in, reward-layer]
sources: ["[[sources/deterding-2011-defining-gamification]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[sources/quantic-foundry-2015-gamer-motivation-model]]", "[[sources/rose-2013-stanley-parable-behind-the-scenes]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Meta-games and achievements

## Definition

Game structures layered on or around a primary game: achievements, trophies,
completion percentages, ending galleries, unlockable extras, cross-run
trackers. Björk and Holopainen define meta-games as games based on the
effects and outcomes of other games (as cited in
[[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
pp. 12–13). For choice-based IF the common forms are an ending tracker, a
list of discovered scenes, and achievements for particular routes.

## Origin

Deterding et al.'s treatment of the hard case for the definition of
gamification (pp. 12–13); Knaving & Björk's guidelines on reward layers.

## Claims

- [T] Meta-games are games in their own right, and designers who add them to
  games already work in a game context, so designing them is game design, not
  gamification
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
  pp. 12–13).
- [T] Whether players experience meta-game elements as part of the primary
  game or apart from it is an open empirical question (p. 12).
- [T] Achievements, badges and levels sit at the interface-pattern level of
  game design elements (p. 12). See [[concepts/game-design-elements]].
- [T] Reward layers should be opt-in or invisible, and should never require
  actions that serve only the layer
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 133).
- [T] A reward layer acts as an extrinsic motivator for the activity under it
  (p. 133). See [[concepts/intrinsic-motivation]].
- [E, title only] One article in the enjoyment review studied adapting
  achievements to player types to foster intrinsic motivation (Volkmar et al.
  2019), within the rewards factor that was **not pooled**
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 13, 38). No effect size exists in the paper.
- [E] Completion and power (Achievement) form a motivation cluster distinct
  from challenge and strategy (Mastery)
  ([[sources/quantic-foundry-2015-gamer-motivation-model|Yee 2015]], blog
  post). Completion layers serve the first appetite, not the second.
- [E] Yee's achievement motive went with worse post-play mood in Ryan et al.'s
  MMO sample
  ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]],
  p. 361).
- [P] A visible map of the branches can turn discovery into a checklist.
  *The Stanley Parable*'s makers cut an in-game flowchart: some testers lost
  the surprise, others used it to clear every box, which the designer judged
  the wrong way to play ([[sources/rose-2013-stanley-parable-behind-the-scenes|Rose 2013]], Wreden, n.p.).

## Contradictions

> [!question] Part of the game, or beside it?
> Deterding et al. leave open whether players feel a meta-layer as part of
> the game (p. 12). Knaving & Björk treat any layer as extrinsic to the
> activity beneath it (p. 133). If players experience an ending tracker as
> part of an IF piece's discovery, it may work as Discovery rather than as an
> external reward [S]. No vault source tests either case.

> [!contradiction] An ending tracker as discovery vs as checklist
> The question above guesses that a tracker felt as part of the piece might
> work as Discovery [S]. The one practitioner report in the vault points the
> other way: *The Stanley Parable*'s branch map spoiled the surprise for some
> testers, became a list to clear for others, and was cut (Rose 2013, n.p.).
> It is one informal case.

## Related

[[concepts/rewards-and-reinforcement]] · [[concepts/gamification]] ·
[[concepts/intrinsic-motivation]] · [[concepts/game-design-elements]] ·
[[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/player-types-and-personas]] · [[frameworks/game-design-patterns-bjork]]

## Use

### Author side

- Design achievements, ending trackers and unlocks against the same target
  experiences as the core piece, not after it.
- Never let a meta-goal pull the player into actions that the story or the
  board would not otherwise motivate.
- Prefer meta-layers that point back into the work (an ending gallery that
  hints at unexplored stances) over ones that merely count.
- Keep them optional.

### Instrument side

- Ask players whether the meta-layer felt part of the game.
- Compare play with and without the layer: routes taken, replay rate, and
  whether routes chosen for the layer diverge from those chosen for the story.
- Flag any achievement whose fastest route runs against the brief's intended
  experience.
