---
title: "Anders Drachen (with A. Canossa)"
type: lit
status: draft
domains: [evaluation, playtesting]
evidence: empirical
tags: [game-analytics, telemetry, play-personas, drop-off]
sources: ["[[sources/bauckhage-2012-player-interest-lifetimes]]", "[[sources/holmgard-2019-procedural-personas]]", "[[sources/deterding-2011-defining-gamification]]"]
citation: "Bauckhage, C., Kersting, K., Sifa, R., Thurau, C., Drachen, A., & Canossa, A. (2012). How players lose interest in playing a game: An empirical study based on distributions of total playing times. In 2012 IEEE Conference on Computational Intelligence and Games (CIG) (pp. 139–146). IEEE. https://doi.org/10.1109/CIG.2012.6374148"
doi: 10.1109/CIG.2012.6374148
raw_artifact: raw/web/bauckhage-2012-player-interest-lifetimes.md
created: 2026-10-08
updated: 2026-10-08
---

# Anders Drachen

This page also covers his frequent co-author A. Canossa.

## Who

Game analytics researcher. In the vault: co-author of the 2012 study of when
players stop playing ([[sources/bauckhage-2012-player-interest-lifetimes|Bauckhage et al. 2012]]),
originator with Canossa of play personas
([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 2), and
co-author with Nacke and Goebel of a paper on methods for evaluating gameplay
experience, cited by Deterding et al.
([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
references, ref. 53).

## Contribution

- **Interest decays predictably**: total playing times across five games and more
  than 250,000 players fit a Weibull distribution, so early play predicts when a
  player will stop (Bauckhage et al., abstract) [E]. See
  [[concepts/quit-points-and-drop-off]].
- **Play personas** describe what players actually did, from telemetry; procedural
  personas later turned them into agents that enact what players might do
  ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 2) [T].
  See [[concepts/player-types-and-personas]], [[concepts/persona-simulation]].

> [!contradiction] Telemetry tells when, not why; persona reports tell why but are
> unvalidated. No vault source links the two.

## For the Game Author

- Most players who leave do so early: the opening must earn the next stretch of
  play, and a strong late section cannot rescue a weak start.
