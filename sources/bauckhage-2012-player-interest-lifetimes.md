---
title: "Bauckhage et al. (2012): How players lose interest in playing a game"
type: source
status: stub
domains: [evaluation, playtesting]
evidence: empirical
tags: [telemetry, retention, drop-off, survival-analysis, weibull, quit-points, abstract-only]
sources: []
citation: "Bauckhage, C., Kersting, K., Sifa, R., Thurau, C., Drachen, A., & Canossa, A. (2012). How players lose interest in playing a game: An empirical study based on distributions of total playing times. In 2012 IEEE Conference on Computational Intelligence and Games (CIG) (pp. 139–146). IEEE. https://doi.org/10.1109/CIG.2012.6374148"
doi: 10.1109/CIG.2012.6374148
url: https://vbn.aau.dk/da/publications/a0edf741-0ec8-4389-9bed-1de4fea20e73
raw_artifact: raw/web/bauckhage-2012-player-interest-lifetimes.md
license: IEEE copyright
created: 2026-10-08
updated: 2026-10-08
---

# Bauckhage et al. (2012): how players lose interest

**Citation.** Bauckhage, Kersting, Sifa, Thurau, Drachen & Canossa (2012), IEEE CIG 2012, pp. 139–146.

> [!warning] Abstract only
> The open copy is behind an anti-bot check, which we did not bypass. Claims are limited to the abstract; no page numbers.

## Summary

The authors apply lifetime (survival) analysis to telemetry from more than 250,000 players of five action-adventure and shooter games. They measure how long each player played in total and find that in all five games a Weibull distribution fits these totals well. They read this as interest decaying in a regular way, which means a player's early play can predict when they will stop.

## Key claims

1. **Engagement over time is measurable** from behavioural telemetry with standard lifetime statistics (abstract). [E]
2. **Weibull fits.** Total playing times in all five games follow a Weibull distribution (abstract; > 250,000 players). [E]
3. **Predictable drop-off.** Average interest decays as a non-homogeneous Poisson process, so early play predicts quitting time (abstract). [E/T]

## Methods and limits

- Commercial AAA action games; aggregate telemetry; no reasons for quitting.
- Abstract-level only.

## What this gives the Game Author

- Most players who leave do so early. The opening has to earn the next stretch of play, and a strong late section cannot rescue a weak start.

## Instrument implications

(Kept separate from the guidance above.)
- Treat house quit data as survival data: plot the share of personas still playing at each scene or choice, and look at the *hazard* (chance of quitting here, given they got here), not raw counts.
- A spike in hazard at a specific scene is a quit point; a smooth decay is ordinary attrition.
- With a small house, survival curves are noisy; fix the number of persona runs and the noise floor in advance.
- The paper's lesson that early behaviour predicts later quitting suggests logging early-session signals (hesitation, short replies, skipped text) as leading indicators.

## Feeds

- [[concepts/quit-points-and-drop-off]] (primary)
- [[concepts/playtesting]], [[concepts/pacing-and-intensity]]
- [[lit/drachen-anders]]
