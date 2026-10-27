---
title: "Jiang et al. (2026): OpenGame, open agentic coding for games (and OpenGame-Bench)"
type: source
status: draft
domains: [evaluation, process, llm-authorship]
evidence: empirical
tags: [agentic-pipeline, web-games, vlm-judge, debug-protocol, benchmark]
sources: []
citation: "Jiang, Y., Hu, J., Xiao, Q., Zheng, Y., Ma, R., Feng, K., Han, J., Peng, T., Fan, K., Zhang, M., & Yue, X. (2026). OpenGame: Open agentic coding for games (arXiv:2604.18394). arXiv."
url: https://arxiv.org/abs/2604.18394
doi: 10.48550/arXiv.2604.18394
raw_artifact: raw/web/jiang-2026-opengame.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Jiang et al. (2026): OpenGame and OpenGame-Bench

## Summary
OpenGame is an open agentic framework that turns a game description into a working multi-file web game. Its "Game Skill" pairs a growing library of project templates with a debugging protocol that accumulates verified fixes from build, test and runtime outcomes; a specialised 27B code model powers it. OpenGame-Bench evaluates 150 prompts by running each game in a headless browser and scoring build health, visual usability and intent alignment, the last two partly by a vision-language-model judge. It is strong evidence that agentic pipelines can make games that *run and contain what was asked for*, and equally clear that they do not yet measure whether the design is good.

## Key claims
1. [E] General code models fail at whole games mainly through cross-file inconsistency, broken scene wiring, logical incoherence and misuse of engine abstractions (pp. 1-2).
2. [T] Validating a game is harder than validating a function: compiled code can still be unplayable, inert or mechanically incoherent (p. 2).
3. [E] A debugging protocol that accumulates verified fixes lets the agent resolve recurring integration failures instead of rediscovering them (p. 2).
4. [E] Project skeletons narrow the generation search space and stabilise structure (p. 2).
5. [E] OpenGame-Bench scores Build Health, Visual Usability (pixel heuristics + VLM judge) and Intent Alignment (VLM per-requirement verdicts against requirements compiled from the prompt) (p. 7).
6. [E] The authors report state-of-the-art results across 150 prompts against direct-generation and agentic baselines (pp. 2, 7-8).

## Methods and limits
Web action/arcade games, not narrative. VLM judges score what is visible and requested; no measure of balance, difficulty, meaningful choice or player experience. No human play study reported in the abstract or method sections we read. Self-reported SOTA.

## What this gives the Game Author
Templates are a double-edged tool: they stabilise structure and also fix a shape. An Author working from skeletons should pick the skeleton from the pitch, not reuse the last one.

## Instrument implications
- "Intent alignment" (per-requirement verdicts against a list compiled from the pitch) is a cheap, useful promise-keeping check and fits the studio's promise ledger; it is not a quality score.
- A **repair ledger**: record each compile or gate failure class and its verified fix, and carry it into the repair note. This is the studio's r0.1 loop made cumulative.
- Build/visual/intent scores together still leave design unmeasured: the studio's walkers and house are the missing layer.

> [!contradiction] OpenGame reports a "new state of the art" on its own benchmark, but the benchmark measures building and feature presence. Spec Part A's reading holds: GDD/agentic pipelines check structure or build, never whether the design is good. MAGE and G1 both show build success can coexist with an empty design.

> [!studio] The template idea cuts both ways for the studio: G1's d0 already behaves as though it has one template (hub / Open Map). A template library would make that explicit and choosable.

## Concepts
[[concepts/compile-vs-correctness]] · [[concepts/agentic-design-pipelines]] · [[concepts/judge-reliability]] · [[concepts/homogenisation-and-house-style]]
