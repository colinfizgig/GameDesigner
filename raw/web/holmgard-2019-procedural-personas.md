---
title: "Automated Playtesting with Procedural Personas through MCTS with Evolved Heuristics"
author: Christoffer Holmgård, Michael Cerny Green, Antonios Liapis, Julian Togelius
year: 2019 (arXiv preprint 2018)
venue: IEEE Transactions on Games 11(4), 352–362
doi: 10.1109/TG.2018.2808198
url: https://arxiv.org/pdf/1802.06881
accessed: 2026-10-08
license: arXiv preprint; IEEE copyright on the published version; private study only
kind: academic paper (agent-based automated playtesting)
---

# Pointer: Holmgård et al. (2019), procedural personas

Pointer note only. arXiv PDF opened, text extracted and read (10 pages). No source text copied here.

## Our notes

- "Procedural personas": game-playing agents whose decisions follow a designer-written utility function, so each enacts an archetypal play style. Grounded in decision theory and in design-research personas (via Canossa & Drachen's "play personas").
- Game: MiniDungeons 2 (turn-based roguelike). Four personas: runner (exit), monster killer, treasure collector, completionist.
- MCTS with evolved node-selection formulas replacing UCB1; evolved agents were faster and finished levels more reliably than baseline MCTS while keeping distinct styles.
- Different personas were sensitive to different level patterns; which map was best or worst differed per persona; this is the design signal.
- Places agent testing on a spectrum from designer intuition through informal and structured playtests and beta to analytics.
- Stated limits: no human players in these experiments; utility functions are subjective and hand-set; scaling to complex games open; future work on learning utilities from demonstration and matching personas to human traces.
