---
title: "Gillian Smith"
type: lit
status: stub
domains: [llm-authorship, evaluation, structure]
evidence: empirical
tags: [procedural-content-generation, expressive-range, mixed-initiative]
sources: ["[[sources/smith-whitehead-2010-expressive-range]]"]
citation: "Smith, G., & Whitehead, J. (2010). Analyzing the expressive range of a level generator. In Proceedings of the 2010 Workshop on Procedural Content Generation in Games (PCGames '10). ACM."
url: https://www.pcgworkshop.com/archive/smith2010analyzing.pdf
created: 2026-10-08
updated: 2026-10-08
---

# Gillian Smith

## Who

Procedural content generation researcher; with J. Whitehead, author of the
founding paper of expressive range analysis
([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]]). It is
her only work in the vault.

## Contribution

- **Judge a generator by its range and style**, not volume: thousands of
  near-identical artifacts are worthless (p. 1) [T]. See
  [[concepts/expressive-range]].
- **The method**: metrics for emergent properties of the output, thousands of
  samples, 2D histograms, re-plotted as parameters vary (pp. 1, 3–5) [T, E].
- **Hidden bias revealed**: Launchpad's levels skewed linear because of a small,
  late implementation change nobody would have noticed without the plot (p. 4)
  [E]. See [[concepts/homogenisation-and-house-style]].

> [!studio] For an LLM Game Author the model is the generator. The d0 baseline's
> pitch-independent hub / open-map shape is the kind of skew this method exists
> to show ([[studio/d0-baseline-findings]] §2, repo `c05c6eb`).

## For the Game Author

- Expect to have a default shape. When a pitch implies another, choose that shape
  on purpose and say why.
