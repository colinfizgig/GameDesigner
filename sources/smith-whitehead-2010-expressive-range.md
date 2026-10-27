---
title: "Smith & Whitehead (2010): Analyzing the expressive range of a level generator"
type: source
status: draft
domains: [evaluation, process, llm-authorship, structure]
evidence: empirical
tags: [pcg, expressive-range, generator-evaluation, bias-detection]
sources: []
citation: "Smith, G., & Whitehead, J. (2010). Analyzing the expressive range of a level generator. In Proceedings of the 2010 Workshop on Procedural Content Generation in Games (PCGames '10). ACM."
url: https://www.pcgworkshop.com/archive/smith2010analyzing.pdf
raw_artifact: raw/web/smith-whitehead-2010-expressive-range.md
license: "ACM copyright; concepts only"
created: 2026-10-08
updated: 2026-10-08
---

# Smith & Whitehead (2010): expressive range

## Summary
The founding paper of **expressive range analysis**. It argues that a content generator should be judged by the spread and style of what it can produce, not by volume or speed, and gives a recipe: pick metrics for emergent global properties, generate thousands of samples, plot them as 2D histograms over metric pairs, then re-plot while varying parameters. Applied to Launchpad (a 2D platformer level generator), the plots revealed a strong bias the authors had not intended, traced to a minor implementation choice. For an LLM Game Author, the LLM *is* the generator: the method is how one sees its house style.

## Key claims
1. [T] A generator that makes thousands of artifacts is worthless if many are effectively the same; worth lies in style and range (p. 1).
2. [T] Metrics should measure emergent properties of the output, not echo the generator's own input parameters, so that parameter effects become visible (pp. 1, 3).
3. [E] Over 10,000 Launchpad levels, the range was clearly skewed towards linear and slightly towards less lenient levels (p. 4).
4. [E] The linearity skew came from a small late change (raising the chance a component recurs), whose broad effect the authors would not have noticed without the plot (p. 4).
5. [E] Different parameters (rhythm type, density, length, component weights) shift the range in specific, sometimes unexpected directions (pp. 4-5).
6. [E] Filtering by the generator's own critics kept about 1% of output; one critic collapsed the range, the other preserved it (p. 6).
7. [T] Aesthetic metrics alone are insufficient; player-behaviour models covering different play styles are proposed as richer metrics (p. 7).

## Methods and limits
Single generator, single genre (2D platformer), two hand-chosen metrics, no human evaluation. Workshop paper. The method is descriptive: it shows *where* output falls, not whether it is good.

## What this gives the Game Author
A designer who knows its own habits can steer away from them. The Author should expect to have a default shape and should, when a pitch implies another shape, choose that shape on purpose and say why.

## Instrument implications
- Run every Author version over many pitches and plot games on 2D metric pairs (for ink: structure class or branching factor vs ending count; choice-mattering rate vs length). A tight cluster regardless of pitch is a measured house style.
- Compare ranges between spec versions (d0 vs d1) and between models, not just mean scores.
- Check that gates and judges (the studio's "critics") don't silently collapse the range, as one Launchpad critic did.

> [!studio] G1 found all eight walkable d0 games read as hub / Open Map whatever the pitch, including an 18-hole pitch whose natural shape is a string of pearls. That is an expressive-range result with n = 8; this paper supplies the method to make it a standing instrument.

## Concepts
[[concepts/expressive-range]] · [[concepts/homogenisation-and-house-style]] · [[concepts/generate-and-test]] · [[concepts/branching-structure]]
