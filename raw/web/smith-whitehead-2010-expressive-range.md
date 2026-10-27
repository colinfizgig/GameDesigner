---
title: "Analyzing the Expressive Range of a Level Generator"
type: web-pointer
authors: [Gillian Smith, Jim Whitehead]
year: 2010
venue: "PCGames 2010 (Workshop on Procedural Content Generation in Games), Monterey, CA. ACM."
url: https://www.pcgworkshop.com/archive/smith2010analyzing.pdf
accessed: 2026-10-08
license: "ACM copyright (personal/classroom use). Not openly licensed. Concepts only."
pages: 7
---

# Pointer: Smith & Whitehead (2010), expressive range

Pointer note only. No text copied. Page numbers refer to the 7-page PCG workshop PDF.

## Our notes
- Proposes judging a generator by the *variety and style* of what it makes, not by how many artifacts it makes or how fast (p. 1).
- Four-step recipe: choose metrics of emergent global properties (not the input parameters themselves); generate a large sample; plot 2D histograms over metric pairs; vary parameters and re-plot (pp. 1-2).
- Case: Launchpad, a rhythm-based 2D platformer level generator. Metrics: linearity and leniency. 10,000 levels per plot (p. 4).
- Headline lesson: the plot exposed a bias (towards linear levels) caused by a small late implementation detail the authors had not suspected (p. 4).
- Filtering by the generator's own critics left about 100 of 10,000 levels; one critic narrowed the range sharply, another kept it broad (p. 6).
- Authors flag that aesthetic metrics alone are not enough and suggest player-behaviour models with distinct play styles as future metrics (p. 7).
- Relevance: the studio's "every d0 game is a hub" observation is an expressive-range finding in miniature. The method transfers directly to ink games (metrics: graph shape class, branching factor, ending count, choice-mattering rate).
