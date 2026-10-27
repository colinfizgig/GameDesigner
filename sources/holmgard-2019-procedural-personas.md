---
title: "Holmgård et al. (2019): Automated playtesting with procedural personas"
type: source
status: draft
domains: [playtesting, evaluation, llm-authorship]
evidence: empirical
tags: [procedural-personas, play-personas, automated-playtesting, mcts, utility-functions, minidungeons, simulation]
sources: []
citation: "Holmgård, C., Green, M. C., Liapis, A., & Togelius, J. (2019). Automated playtesting with procedural personas through MCTS with evolved heuristics. IEEE Transactions on Games, 11(4), 352–362. https://doi.org/10.1109/TG.2018.2808198"
doi: 10.1109/TG.2018.2808198
url: https://arxiv.org/pdf/1802.06881
raw_artifact: raw/web/holmgard-2019-procedural-personas.md
license: arXiv preprint; IEEE copyright on published version; private study
created: 2026-10-08
updated: 2026-10-08
---

# Holmgård et al. (2019): procedural personas

**Citation.** Holmgård, Green, Liapis & Togelius (2019), *IEEE Transactions on Games* 11(4), 352–362. Page numbers are arXiv PDF pages (1–10).

## Summary

The paper turns design personas into agents that actually play. A "procedural persona" is a game-playing agent whose decisions follow a utility function written by the designer, so it enacts one archetypal play style. The game is MiniDungeons 2, a turn-based roguelike, with four personas: runner (reach the exit), monster killer, treasure collector and completionist. They are built on Monte Carlo Tree Search with an evolved selection rule. The evolved personas finished levels more reliably than baseline MCTS while keeping distinct styles. Different personas were sensitive to different level features, and which map was best or worst depended on the persona; that difference is the design signal. The authors place agent testing on a spectrum running from designer intuition through informal and structured playtests and beta tests to live analytics.

## Key claims

1. **A spectrum of testing.** Designer imagination, informal and structured playtests, beta, analytics, and now agent-based testing (p. 1, Fig. 1). [T]
2. **From play personas to procedural personas.** Play personas (Canossa & Drachen) describe what players did; procedural personas *enact* what players might do (p. 2). [T]
3. **Utility defines persona.** Each persona is a weighting of game outcomes (exit, kills, treasure, potions) (pp. 4–5). [T]
4. **Distinct, competent styles.** Evolved personas completed levels more reliably and still out-performed others on their own priority (p. 9). [E]
5. **Personas read levels differently.** Each persona was sensitive to different level patterns; best and worst maps differed by persona (p. 9). [E]
6. **Subjective by design.** Utility functions are the designer's hypothesis about players; the method helps only as far as designers can specify them (p. 9). [T]
7. **Not yet validated against humans.** No human players in these experiments; matching personas to human traces is future work (p. 10). [E, stated limit]

## Methods and limits

- One small deterministic game; four hand-set personas; computational results only.
- Persona behaviour matched designer intent (e.g. monsters killed), which is a check on implementation, not on whether real players behave this way.

## What this gives the Game Author

- Before testing, imagine concretely how players with different aims will move through the work: the one rushing to the end, the one who must see everything, the one hunting a particular reward. Check that each has a satisfying path.
- A level or scene can be good for one kind of player and poor for another; decide which players each part is for.

## Instrument implications

(Kept separate from the guidance above.)
- This is the closest academic precedent for the **house**: personas defined by explicit priorities, run on content, compared per persona. Our LLM personas replace utility functions with written dispositions, which is richer but less inspectable.
- Lesson 1: write each persona's priorities down explicitly and fix them in advance (pre-registered), so a persona's behaviour can be checked against its definition.
- Lesson 2: the useful output is the *persona × content* table (which persona does well or quits where), not a single averaged score.
- Lesson 3: validate personas against human traces when any exist; until then, they test whether the content serves the hypothesised players, not real ones.
- Keep a "runner" persona (goes straight for the end) as a floor: it exposes content that only completionists will ever see.

## Feeds

- [[concepts/llm-playtesters]] (primary precedent)
- [[concepts/player-types-and-personas]], [[concepts/playtesting]], [[concepts/generate-and-test]]
- [[lit/togelius-julian]]
