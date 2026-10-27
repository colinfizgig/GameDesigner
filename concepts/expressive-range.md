---
title: Expressive range
type: concept
status: draft
domains: [evaluation, llm-authorship, structure, process]
feeds: [handbook, instruments]
evidence: empirical
tags: [pcg, generator-evaluation, bias-detection, quality-diversity, distribution, house-style]
sources: ["[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/todd-2024-gavel]]", "[[sources/li-2025-cardiverse]]", "[[sources/wenger-kenett-2025-creative-homogeneity]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Expressive range

## Definition

The spread of what a generator makes, measured over chosen properties of its
outputs and usually shown as 2D histograms over pairs of those properties.
Plotting many outputs together reveals biases, clusters and holes that no
single output shows. For an LLM Game Author, **the model plus its spec is the
generator**, and expressive range is how its habits become visible.

The method is descriptive: it shows *where* output falls, not whether any of
it is good.

## Origin

Gillian Smith and Jim Whitehead, analysing the Launchpad platformer level
generator ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]];
[[lit/smith-gillian]]). Quality-diversity search (MAP-Elites, as in GAVEL)
turns the same idea into a search objective.

## Claims

- [T] A generator should be judged by the variety and style of what it makes,
  not by volume or speed; thousands of near-identical outputs are worth little
  ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 1).
- [T] The metrics should capture emergent properties of the output, not echo
  the generator's input parameters, so that parameter effects become visible
  (same, pp. 1, 3).
- [E] Over 10,000 levels, the range skewed toward linear levels; the skew came
  from a small, late implementation change whose broad effect the authors would
  not have noticed without the plot (same, p. 4).
- [E] The generator's own critics, used as filters, kept about 1% of output: one
  collapsed the range, the other preserved it (same, p. 6). Filters shape range.
- [T] Aesthetic metrics alone are not enough; models of different play styles
  are proposed as richer axes (same, p. 7).
- [E] Quality-diversity search found board games in regions of rule-space no
  existing game occupies, yet left most of the concept space unexplored
  ([[sources/todd-2024-gavel|Todd et al. 2024]], pp. 7–8).
- [E] Repeated sampling from one fixed prompt gave the most self-similar
  card-game variants of any method tested
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8).
- [E] Different LLMs' creative answers overlap far more than different humans'
  do ([[sources/wenger-kenett-2025-creative-homogeneity|Wenger & Kenett 2025]], p. 1),
  so plotting several models together is not plotting independent generators.

## Contradictions and cautions

> [!contradiction] Which axes?
> Smith and Whitehead warn that metrics which echo inputs hide what matters
> (pp. 1, 3). Cardiverse measures novelty by text-embedding similarity, which
> captures wording as much as play (its own limit). For games, behavioural axes
> (structure, mechanics used, ending distribution) are closer to emergent
> properties than prose similarity is.

> [!studio] G1 is an expressive-range result at n = 8 ([[studio/d0-baseline-findings]], §2)
> All eight walkable Sonnet d0 games read as hub / Open Map, whatever the pitch.
> Two cautions before reading it as a range collapse, both from the d0 page:
> the three dev pitches are all wayfinding premises that invite a hub, and
> `graph.js` tests `cyclic && hubs` first, so a game with one busy junction and
> a cycle reads as Open Map before other patterns are tried. A wider pitch set
> and a distance-to-each-pattern reader would turn the anecdote into a
> standing instrument. See [[concepts/homogenisation-and-house-style]].

> [!question] Will the studio's gates narrow the range?
> The D4 graph gate and the ledgers are critics in Smith and Whitehead's sense.
> One Launchpad critic collapsed the range. Whether a gate that rejects dead
> ends also pushes every game toward the shapes that pass most easily is
> measurable by plotting before and after the gate.

## Related

[[concepts/homogenisation-and-house-style]] · [[concepts/generate-and-test]] ·
[[concepts/branching-structure]] · [[concepts/variety-and-cohesion]] ·
[[frameworks/gavel-metrics]] · [[frameworks/ashwell-choice-patterns]] ·
[[lit/smith-gillian]]

## Use

### Author side

- Know your own defaults: the structure, length, ending count and kind of
  choice you reach for when nothing in the pitch pushes elsewhere.
- When a pitch implies a different shape, choose that shape deliberately and
  say what in the pitch called for it.
- Across a body of work for one director, keep a record of the shapes already
  used, and let the next pitch's particulars, not habit, decide whether to
  repeat one.

### Instrument side

- Per spec version, generate games across many pitches (and several samples per
  pitch); plot pairs such as structure class × branching factor, ending count ×
  length, choice-mattering rate × knot count.
- Compare versions and models as **distributions**, not means; overlay models.
- Choose axes that are emergent properties of the built game, not echoes of
  brief fields.
- Plot before and after each gate to see whether gates or judges collapse the
  range.
