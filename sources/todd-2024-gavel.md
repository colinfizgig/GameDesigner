---
title: "Todd et al. (2024): GAVEL, generating games via evolution and language models"
type: source
status: draft
domains: [mechanics, systems, evaluation, llm-authorship]
evidence: empirical
tags: [ludii, quality-diversity, map-elites, playout-metrics, novelty]
sources: []
citation: "Todd, G., Padula, A., Stephenson, M., Piette, É., Soemers, D. J. N. J., & Togelius, J. (2024). GAVEL: Generating games via evolution and language models (arXiv:2407.09388). arXiv. https://doi.org/10.48550/arXiv.2407.09388"
url: https://arxiv.org/abs/2407.09388
doi: 10.48550/arXiv.2407.09388
raw_artifact: raw/web/todd-2024-gavel.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Todd et al. (2024): GAVEL

## Summary
GAVEL generates new board games as code in the Ludii description language. A code LLM, fine-tuned to fill in missing parenthesised expressions, mutates and recombines existing games; MAP-Elites keeps a diverse archive keyed on Ludii's semantic game concepts; fitness comes from a cascade of executable checks and simulated playouts. It produced games in regions of rule-space no existing Ludii game occupies, some judged interesting by expert playtesters. It is the clearest published example of **LLM as mutation operator inside a generate-and-test loop scored by play**, and the source of the studio's agency metric.

## Key claims
1. [E] Games are scored by a cascade: compile, then playable, then cheap random-play filters (balance, agency), then expensive MCTS playouts (p. 6).
2. [T] Fitness combines balance, decisiveness, completion, agency, coverage and strategic depth by harmonic mean, chosen because it punishes a game that fails badly on one axis even if it does well on the rest (p. 6).
3. [T] Agency is operationalised as the share of turns where the mover has more than one legal move; under half fails the filter (p. 6).
4. [E] In one run: 185 novel variants in 500 generations, 130 playable above the minimum, 62 in archive cells no dataset game covers, 29 of those above the minimum (p. 7).
5. [E] Much of the concept space stayed unexplored even after search (p. 8).
6. [E] A frequent failure: rules or components added that play never uses (p. 9).
7. [P] The authors state that passing the metrics is far from enough to show a game is interesting; expert playtesters filtered the high-fitness outputs (p. 9).

## Methods and limits
Ludii's formal language makes every candidate executable; nothing comparable exists for narrative quality. Held-out seed games, three seeds of 500 steps. Human evaluation is informal expert play, not a study. Board games only.

## What this gives the Game Author
Every rule, item or variable the Author introduces should be used by play. Recombining known mechanics from distant genres is a productive move when it is checked by play rather than trusted on paper.

## Instrument implications
- Cascade gates in cost order (compile → playable → cheap random walk → expensive persona play), as the studio already does.
- Harmonic-mean aggregation for whole-game scores, so one broken axis cannot hide behind good averages.
- "Unused component" check: declared ink VARs, items or knots never read or reached on any walk.
- Novelty by behavioural characteristics (structure, mechanics used), not by text similarity.

> [!studio] Spec E2 already adopts GAVEL's metric set for G7 and its agency definition for E1. G1's "compile ≠ playable" (16 of 18 rescued local games fail the graph gate) mirrors GAVEL's separate −3 / −2 rungs.

## Concepts
[[concepts/generate-and-test]] · [[frameworks/gavel-metrics]] · [[concepts/compile-vs-correctness]] · [[concepts/expressive-range]] · [[concepts/agency]] · [[lit/togelius-julian]]
