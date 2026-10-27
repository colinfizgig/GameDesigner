---
title: "Li et al. (2026): AutoBG, a board game design assistant with verifier-gated iteration"
type: source
status: draft
domains: [process, evaluation, playtesting, llm-authorship]
evidence: empirical
tags: [board-games, critic-loop, persona-simulation, human-ai-co-design, user-study]
sources: []
citation: "Li, Z., Li, C., Wang, Y., Sun, J., Feng, Y., Zhang, F., Sun, M., Huang, Y., & Zhang, K. (2026). AutoBG: A board game design assistant with interactive ideation, iterative rulebook generation, and individualized feedback (arXiv:2606.01976). arXiv."
url: https://arxiv.org/abs/2606.01976
doi: 10.48550/arXiv.2606.01976
raw_artifact: raw/web/li-2026-autobg.md
license: "arXiv non-exclusive distribution"
created: 2026-10-08
updated: 2026-10-08
---

# Li et al. (2026): AutoBG

## Summary
AutoBG is a full board-game design assistant from the MeepleLM group: a dialogue module structures a designer's vague idea, a writer produces the rulebook, an MDA-grounded critic diagnoses flaws, the writer revises until the critic is satisfied (with a stopping rule), and a persona module predicts how specific real players would react. On 207 held-out games it beat a frontier general model on diagnosis and revision, and 30 designers found it useful. Its user study also records the familiar failure: **repetitive surface phrasing across iterations**, and persona feedback that turns generic when mechanics are unusual.

## Key claims
1. [E] An MDA-structured critic diagnosed rulebook flaws better than GPT-5.4 (6.07 vs 3.92 of 10) (p. 2).
2. [E] Critic-gated revision converged fast: a third of games were flaw-free first time, the rest needed about 1.3 rounds on average (p. 7).
3. [E] The writer trained on diagnostic reports targeted specific flaws instead of making generic rewrites (p. 7).
4. [E] Designers said guided ideation eased blank-page anxiety (19/30) and the critic surfaced flaws they'd have missed (24/30) (p. 8).
5. [E] Main complaints: repetitive phrasing across iterations (8/30); generic persona feedback for unusual mechanics (6/30) (p. 8).
6. [T] Flaw taxonomy spans MDA layers, including stated design intent contradicting actual play (p. 17).
7. [P] Stated limits: no actual play; text only; personas miss group dynamics and changing tastes (p. 9).

## Methods and limits
Rules text only, never played; the critic grades the realiser (same group, similar data), so "flaw-free" is self-assessed; ground truth from community reviews; 30-person study with unspecified independence from the authors. Preprint.

## What this gives the Game Author
The designer-facing pattern that works: ask structuring questions before drafting, make the design's intended experience explicit, then revise against specific named flaws rather than rewriting wholesale. Persona feedback is weakest exactly where the design is most original, so originality needs human eyes.

## Instrument implications
- Verifier-gated iteration with a stopping rule is a ready template for a studio revision loop. Keep the verifier separate from the Author's seat and its wording out of the handbook (Goodhart wall).
- Record **phrasing repetition across revisions and across games** (n-gram or embedding overlap) as a house-style metric.
- Flag persona reactions to *novel* mechanics as low-confidence.

> [!contradiction] AutoBG claims rulebooks "approach the quality of published games" by its own critic and persona metrics, yet admits nothing was played. G1 shows text that looks complete can strand 95% of random playthroughs; a rules-text critic would not see that. Executable play remains the stronger check.

## Concepts
[[concepts/generate-and-test]] · [[concepts/persona-simulation]] · [[concepts/human-ai-co-design]] · [[concepts/homogenisation-and-house-style]] · [[concepts/judge-reliability]] · [[frameworks/mda]] · [[lit/li-zizhen-and-zhang-kaipeng-board-game-ai]]
