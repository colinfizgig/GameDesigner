---
title: Games as artifacts (content is behaviour)
type: concept
status: draft
domains: [systems, mechanics, evaluation, process]
feeds: [handbook, instruments]
evidence: theoretical
tags: [mda, artifact, behaviour, system, in-vacuo, play-over-text, social-construction]
sources: ["[[sources/mda-framework]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/nielsen-2015-rapp]]", "[[sources/todd-2024-gavel]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Games as artifacts (content is behaviour)

**Definition.** The view that a game is a designed system whose real content is
the behaviour it produces when played, not the text, art or media it puts in
front of the player. It follows that no part of a game (a card, a rule, a scene,
an AI companion) can be judged on its own: only by what it does to the running
whole and to the player's experience.

**Origin.** MDA's founding stance: "the content of a game is its behavior"
(Hunicke et al., 2004, p. 2). Salen and Zimmerman's iterative-design argument
(via [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]]) and the
automated game-design literature reach the same place from different directions.

## Claims

- [T] Games are better understood as artifacts than as media; thinking of them
  as designed artifacts frames them as systems that build behaviour through
  interaction ([[sources/mda-framework|Hunicke et al. 2004]], p. 2).
- [T] Game components cannot be evaluated in isolation, apart from their effects
  on system behaviour and player experience; AI components in particular are not
  portable black boxes ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [T] Because gameplay dynamics are unpredictable, a game cannot be judged from
  its design documents or rules; the designer must play it
  (Salen and Zimmerman, via [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 6, 22–23).
- [E] Automated game design confirms this in practice: rules alone do not reveal
  quality, so evaluation needs play
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6;
  [[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 1).
- [E] Rules and components that play never uses are a common failure of
  generated games ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9): content
  with no behaviour.
- [M] Across pooled controlled experiments, manipulating a single design element
  barely moved enjoyment (12 of 13 factors non-significant) and effects varied
  widely between studies ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], pp. 16–17).
  [S] Our inference: element effects depend on the whole they sit in, which is
  this concept's prediction.
- [T] Counterpoint: whether something counts as a game is also a social,
  situated matter. One informal rule or shared goal can turn a gamified
  application into a game, so elements should be seen as *affording* gameful
  readings rather than *being* gameful
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]], p. 11).

## Variants and contradictions

> [!contradiction] Artifact or social construction?
> MDA locates a game's content in the behaviour of the designed system (pp. 2,
> 4). Deterding et al. locate "gameness" partly in what a group of players
> decides to do with it (p. 11). Not opposed so much as layered: the artifact
> affords, the players decide. For design, both matter: build the behaviour, and
> leave room for players' own goals. See [[concepts/defining-games]].

## The studio

> [!studio] The studio's thesis is this concept
> Studio mode moves from fidelity to quality on the ground that a game, unlike a
> play, *can be executed*: compiled, walked exhaustively and played by simulated
> players ([[studio/studio-mode-architecture]] Part A). Prose-only design
> documents are explicitly not a target because they can only be judged, never
> played (Part B). The d0 data shows the gap between text and behaviour: games
> that read as complete compiled, yet one stranded 95% of random runs and reached
> only 11 of its 36 knots ([[studio/d0-baseline-findings]] §2).

## Related

[[concepts/emergent-dynamics]] · [[concepts/designer-and-player-perspectives]] ·
[[concepts/defining-games]] · [[concepts/iterative-design]] ·
[[concepts/compile-vs-correctness]] · [[concepts/ai-as-gameplay-component]] ·
[[concepts/game-design-document]] · [[frameworks/mda]]

## Use

### Author side

- Judge a scene, card or rule by what it makes happen when it is played.
- Read every draft by playing it: walk its routes, deal its hands, take the
  player's chair.
- Treat text that changes nothing in the player's situation as setting, and
  spend it deliberately.
- Specify companions and opponents by the experience their actions should
  produce, then derive their behaviour; rederive it when the tone or audience
  changes.
- Build the behaviour, and leave room for the goals players bring themselves.

### Instrument side

- Evaluate from play traces (walks, playouts, house logs), never from the script
  or rule text alone.
- **Unused-content check:** declared variables, items, rules or knots that no
  walk or playout uses.
- **Element ablation:** expect small, context-dependent effects from removing or
  adding one element; report them per player type.
