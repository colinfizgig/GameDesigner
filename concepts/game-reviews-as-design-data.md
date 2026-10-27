---
title: Game reviews as design data
type: concept
status: draft
domains: [evaluation, playtesting, llm-authorship]
feeds: [instruments]
evidence: empirical
tags: [reviews, grounded-theory, heuristics, gamespot, community-reviews, personas, positivity-bias]
sources: ["[[sources/bond-2009-reviews-inform-design]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/cormio-2024-design-approaches-conversations]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Game reviews as design data

**Definition.** Using professional or player reviews as a corpus from which to
infer what qualities players and critics notice, reward and punish, and
sometimes to build simulated players from them.

## Claims

- [E] Review score is a moderate proxy for sales: r ≈ 0.33 between Metacritic
  score and PS2 sales ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], p. 419).
- [E] Grounded-theory coding of 25 GameSpot UK reviews of particularly good and
  bad games gave 13 positive and 12 negative categories, mostly mirror pairs;
  annoyance appears only on the negative side
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp. 419–420; see
  [[concepts/annoyance-and-friction]]).
- [E] By raw mention counts gameplay and environment dominate; the headline
  ranking (variety, cohesion, social and user interaction on top; bad pricing
  the thing to avoid) appears only after an ad hoc normalisation the authors
  themselves doubt ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp. 420–421).
  Any importance ranking from mention counts depends on how categories are cut.
- [T] Bottom-up review coding reached leaf criteria similar to GameFlow's
  top-down ones, under different top-level categories; both found social
  interaction, which classic flow theory lacks
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], p. 418; see
  [[frameworks/gameflow]]).
- [S] The authors suggest that, with better weighting, coded categories could
  predict a review score, and they call their results "in no way facts"
  (Bond & Beale, 2009, p. 421).
- [E] Personas derived bottom-up from clustered community reviews, refined by
  experts into five types, predicted community reception of board games better
  than frontier models ([[sources/li-2026-meeplelm|Li et al. 2026a]], pp. 5, 7); AutoBG
  uses community reviews as ground truth for its critic and personas
  ([[sources/li-2026-autobg|Li et al. 2026b]]).
- [E] General-model judges show a positivity bias on polarised games, clustering
  on safe high scores and missing the negative tail
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 7).
- [E] Cormio et al.'s practitioners never mention reviews; for them the market is
  a force of change (seven of 11), not a source of design criteria
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 15–16).

## Variants and contradictions

> [!contradiction] What is mentioned is not what matters
> Bond and Beale's own raw counts put gameplay first; their conclusion puts
> variety and cohesion first (pp. 420–421). Reviews measure what reviewers talk
> about, not what drives the score.

> [!contradiction] Data-derived or hand-written personas
> MeepleLM and AutoBG derive personas from scraped reviews, which carry a
> self-selected review population's biases. The studio writes house personas by
> hand from public-domain description and never from real individuals
> ([[studio/workshop-direction-process]] §2 step 5), which gives them no
> empirical grounding of their own. Neither approach is validated on IF.

> [!studio] Goodhart risk
> A formula that turns coded categories into a predicted score is exactly what
> must never reach the Author (CLAUDE.md §2). Category weights, if any, stay on
> the instrument side.

## Related

[[concepts/variety-and-cohesion]] · [[concepts/annoyance-and-friction]] ·
[[concepts/persona-simulation]] · [[concepts/judge-reliability]] ·
[[concepts/player-types-and-personas]] · [[frameworks/gameflow]] ·
[[frameworks/play-and-hep-heuristics]]

## Use

### Author side

- Read criticism of games close to the one you are making for what players
  notice and name (coherence, variety, how interaction feels, small irritants),
  and design with those in view.

### Instrument side

- Code house players' free-text reports against a fixed category set with a
  positive and a negative pole each (variety, cohesion, interaction, story,
  presentation, technical, annoyance); track mention counts per version.
- Count annoyance as a running tally of discrete irritants, not as a scale.
- Control for category breadth before treating mention counts as importance, and
  check any weighting against the house's overall verdict before use.
- Prefer behavioural signals and pairwise comparison to scalar judge scores,
  given the positivity bias.
