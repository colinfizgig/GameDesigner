---
title: Pitch-set diversity check, and an order-independent shape classifier
type: instrument-candidate
status: proposed
grounding: ["[[concepts/homogenisation-and-house-style]]", "[[concepts/expressive-range]]", "[[concepts/branching-structure]]", "[[frameworks/ashwell-choice-patterns]]", "[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/anderson-2024-homogenization-creative-ideation]]", "[[sources/li-2025-cardiverse]]", "[[studio/lessons-from-the-witness-loop]]"]
addresses: "G1's headline structural finding (a pitch-independent hub / Open Map house style) rests on a first-match classifier that tests cycle-and-hub first and on three pitches that all invite a hub"
instrument_page: "[[instruments/structure-and-expressive-range]]"
milestone: now (re-score, $0); before G4 (pitch-set design)
created: 2026-10-08
updated: 2026-10-08
---

# Pitch-set diversity check, and an order-independent shape classifier

## The gap

All 8 walkable Sonnet d0 games read as hub / Open Map
([[studio/d0-baseline-findings]] §2). The d0 page reads this as the strongest
argument for making the designer declare a pattern. Two artefacts could
produce it:

1. **`graph.js` classifies by first match and tests `cyclic && hubs` first.**
   One cycle plus one knot with in- and out-degree ≥ 3 yields Open Map before
   any other pattern is tried. A Gauntlet with one busy junction would be
   labelled a hub.
2. **The pitch set is homogeneous.** `dead-letter-office`, `lost-links` and
   `mirror-halls` are all "lost, find the way home" premises; a hub is a
   reasonable answer to each.

A house-style claim needs the *shape to stay put while the pitch's natural
shape moves*. Neither condition has been tested. If the claim is wrong, the
first designer fold (declare a pattern) would be justified by an artefact.

## The proposal

**Part A: re-score the banked games ($0, now).**

1. Write a feature profile computed on the authored knot graph: branching
   factor, re-merge rate and latency, cycle share, hub degree, ending count and
   depth spread, spine share, bottleneck count with variables carried through
   each, condition density, coverage per run
   ([[instruments/structure-and-expressive-range]] §1).
2. Write prototypes for Ashwell's eight patterns as feature ranges, in our
   words. **Freeze and version them before scoring any game.**
3. Score every banked game (the 8 walkable Sonnet games, and the
   compile-rescued local games that pass the gate) against every prototype.
   Report nearest, second nearest and margin; label small margins *mixed*.
4. Also run the old first-match reader on the same games and publish the
   confusion table between the two.

**Part B: a pitch-set diversity check (before any house-style claim is
repeated, and before G4 freezes the held-out set).**

1. Each pitch is tagged, before generation, by someone who has not seen
   outputs, with the shape(s) it naturally invites and one line of why.
2. The set must span at least four natural shapes, including at least one
   non-spatial premise (time-driven or pressure-driven) and one character
   piece; no more than a third of the set may share a natural shape.
3. A sameness check on premise type (wayfinding, investigation, relationship,
   survival, performance), since probe drafters drift to easy targets.
4. Generate d0 on the new pitches (3 samples each) and plot nearest pattern
   against the pitch's tagged natural shape.

## Grounding

- [E] A small, late implementation detail produced a strong skew in a level
  generator's whole output, visible only when outputs were plotted together
  ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 4).
  A classifier's rule order is that kind of detail.
- [T] Metrics should capture emergent properties, not echo inputs (same,
  pp. 1, 3).
- [E] Homogenisation is a between-outputs property
  ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]],
  p. 1), so only a varied pitch set can show it.
- [E] A fixed prompt sampled repeatedly gave the most self-similar game
  variants of any method ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8):
  the house-style prior is plausible, which is why it needs a fair test.
- [P] Ashwell's patterns are described by graph features (re-merging,
  bottlenecks, state carried through them)
  ([[frameworks/ashwell-choice-patterns]]).
- Studio: probe drafters drift toward easy targets; pitch writers should be
  checked for sameness ([[studio/lessons-from-the-witness-loop]] §2).

## Cost

Part A: a feature extractor and prototype table in `graph.js` or beside it;
$0 to run; a few hours to write. Part B: pitch writing (Colin or a frozen
generator, under the exemplar wall) plus a d0 run: on G1's spend, about
$2.50 per three Sonnet samples of a pitch, so roughly $15–20 for six new
pitches.

## Noise risk

- Prototypes are a judgement. Tuning them after seeing results can make the
  finding appear or vanish: freeze first, publish the table.
- Graph-construction rules (stitches, tunnels, gathers) change features;
  version them.
- n stays small (3 samples per pitch). Report per-pitch distributions, not a
  pooled rate.

## What result would be informative

- **Hub survives both tests** (nearest pattern Open Map with a clear margin on
  the old games *and* on non-wayfinding pitches): the house style is real and
  structural, the strongest grounding the declare-a-pattern fold could have.
- **Hub dissolves under Part A** (for example `lost-links` sits nearest a
  Gauntlet or string-of-pearls shape): the G1 claim was a classifier artefact;
  correct the d0 page and every concept page that cites it.
- **Hub survives Part A but tracks the pitch in Part B**: the bare model reads
  pitches better than G1 suggested; the declare-a-pattern fold should then be
  justified on legibility of intent, not on correcting a default.
