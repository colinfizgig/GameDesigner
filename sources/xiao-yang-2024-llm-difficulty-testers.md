---
title: "Xiao & Yang (2024): LLMs as game difficulty testers"
type: source
status: draft
domains: [playtesting, evaluation, llm-authorship]
evidence: empirical
tags: [llm-playtesters, difficulty, wordle, slay-the-spire, relative-measurement]
sources: []
citation: "Xiao, C., & Yang, B. Z. (2024). LLMs may not be human-level players, but they can be testers: Measuring game difficulty with LLM agents (arXiv:2410.02829). arXiv."
url: https://arxiv.org/abs/2410.02829
doi: 10.48550/arXiv.2410.02829
raw_artifact: raw/web/xiao-yang-2024-llm-difficulty-testers.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Xiao & Yang (2024): LLM difficulty testers

## Summary
LLM agents played Wordle and Slay the Spire through text renderings of game state. They played worse than average humans, but the *ordering* of difficulty they experienced across puzzles and bosses correlated strongly with human data. A purpose-built optimiser (Wordle solver) played better but tracked human difficulty worse, and a rule-based Slay the Spire AI with similar skill to GPT-4 tracked it less well. The point: **human-likeness of reasoning, not playing strength, is what makes a simulated tester useful**, and its readings are relative.

## Key claims
1. [E] LLM agents underperform average humans but their per-challenge performance correlates significantly and strongly with human-indicated difficulty (p. 1; pp. 5, 10).
2. [E] An optimising Wordle solver played best yet its difficulty readings did not correlate significantly with humans' (p. 5).
3. [E] In Slay the Spire Act 1, GPT-4 with CoT reached r = 0.87 with human win rates, against 0.74 for a rule-based expert AI of similar playing strength and 0.23 for random play (Table 2, p. 10).
4. [E] Larger models and chain-of-thought prompting raised correlation with human difficulty (p. 10; G4 p. 11).
5. [P] Use LLM testers for relative difficulty and the shape of a difficulty curve, not absolute win rates; calibrate against a little human data (G3, G5, p. 11).
6. [P] Feeding the agent exploit strategies biases difficulty estimates; give typical strategies only (G4, p. 11).
7. [P] How game state is rendered as text strongly affects results (G1, p. 10).

## Methods and limits
Two mechanical games with large public human datasets; difficulty only (not fun, meaning or narrative); GPT-3.5/4 era models; correlation over many challenges, so it says nothing about any single challenge. Preprint.

## What this gives the Game Author
Little directly; this is an instrument paper. Indirectly: a game's difficulty curve is a designed object that can be checked, so the Author should state the intended curve (which beats are hard, which rest) so it can be compared with play.

## Instrument implications
- Supports the house as a **relative** instrument: rank versions, beats or choices; never report a persona's experience as a prediction of real players' absolute behaviour.
- Use reasoning prompts for persona players and give them a player's knowledge, not the designer's or an optimiser's.
- Calibrate once against Colin's human sessions (E5): if house rankings track his, the house is earning its keep.
- Render the ink state to personas as a player sees it (text and choices only), since representation drives results.

> [!studio] Spec E3 cites this paper for "LLM playtesters play worse than humans but rank difficulty in strong agreement". Verified, with a caveat: the finding is about **difficulty in strategy games**. Whether persona players' quit points or felt-intensity readings track humans in IF is untested; the house remains an assumption there.

## Concepts
[[concepts/llm-playtesters]] · [[concepts/persona-simulation]] · [[concepts/challenge-and-difficulty]] · [[concepts/playtesting]]
