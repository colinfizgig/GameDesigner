---
title: "f001: Choose the structure from the pitch, and draw the map before any unit"
type: fold
status: proposed
target: designer
grounding: ["[[concepts/planning-before-prose]]", "[[concepts/homogenisation-and-house-style]]", "[[frameworks/ashwell-choice-patterns]]", "[[concepts/branching-structure]]", "[[concepts/design-vision-and-framing]]", "[[concepts/compile-vs-correctness]]", "[[sources/liu-tatar-2026-mage]]", "[[sources/huang-2025-what-if]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/li-2025-cardiverse]]", "[[sources/ashwell-2015-standard-patterns]]"]
predicts: "Graph gate: first-pass hard failures per game fall, and the built shape sits closer to the declared pattern; across dev pitches the built structure class varies with the pitch. Exhaustive explorer: every declared ending reachable. Stop-rule instrument expected to follow: pairwise vs baseline (up). Pre-registered cost: first-pass compile rate may dip."
domains: [structure, process, llm-authorship]
tags: [fold, d1, G2, structure-pattern, house-style, map-before-prose]
created: 2026-10-08
updated: 2026-10-08
---

# f001: Choose the structure from the pitch, and draw the map before any unit

## The change

*Only this section is carried into the designer spec.*

**The shape comes from the pitch, and the map comes before the scenes.**

- Before briefing any unit, read the pitch for what will shape the whole
  game: what it offers the player, how its story moves through time, where
  it takes place, what kind of pressure drives it, and what its ending has to
  feel like.
- Write down the shape that first comes to mind for this premise. Then weigh
  at least two of the named patterns (Time Cave, Gauntlet,
  Branch-and-Bottleneck, Quest, Open Map, Sorting Hat, Floating Modules,
  Loop-and-Grow) against those particulars. Choose one as the main
  pattern, and any secondary pattern at a named scale (an opening, a middle
  act, a finale). Say in two or three sentences why this pitch wants it. If
  the first shape holds up under the comparison, say what in the pitch
  confirms it.
- Draw the map at the level of behaviour, before any prose: each unit by
  name; how the player enters it and how they leave it; the turning points
  that every route reaches, each in its own way; the endings, and what the
  player must have done to earn each one. Leave wording and description to
  the unit briefs.
- Size the map to the length target in the high concept. Prefer fewer units
  with more variation inside them.
- Brief and bank units against the map. When a unit shows the map is wrong,
  change the map first, note what changed and why, and then re-brief the
  units that depend on it.

## Grounding

- [[concepts/planning-before-prose]]
  - [E] Conditioning generation on a behaviour-level structural plan raised
    mechanism F1 from about 0.12 to 0.82–1.00, while runtime pass fell from
    43% to 14% ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], p. 2).
  - [E] A behaviour-only plan matched a full-scene plan on every axis, so
    detail beyond what changes and what is reached added nothing (same,
    pp. 1–2). This is why the change keeps wording out of the map.
  - [P] Anchoring every alternate route on shared turning points kept
    model-generated branches from drifting or stalling
    ([[sources/huang-2025-what-if|Huang et al. 2025]], pp. 4, 6).
  - [E] 8 of 11 interviewed designers work from the whole game down; 7 of 11
    called detail-first work counterproductive
    ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
    pp. 13–14, 16).
- [[concepts/homogenisation-and-house-style]]
  - [E] Telling a model to be more creative did not move card-game variants
    away from known games; deliberately changing one named element did
    ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8). This is why the
    change asks for a named comparison, not a resolve to be original.
  - [E] Studio G1: all 8 walkable d0 games read as hub / Open Map whatever the
    pitch ([[studio/d0-baseline-findings]] §2). n = 8, one model, one prompt,
    and two known inflations (see Risks).
- [[frameworks/ashwell-choice-patterns]]: [P] the eight patterns as a shared
  vocabulary, each with its own feel, cost and reliance on state
  ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]]). Names only enter
  the spec (studio rule G2).
- [[concepts/branching-structure]]: [P] choose the whole-work shape before
  scenes; name the turning points every route must reach.
- [[concepts/design-vision-and-framing]]: [E] the whole is framed first
  (Cormio et al. 2024); [P] a frame built from the pitch's particulars, with
  "fix the frame, flex the means" for revisions.
- [[concepts/compile-vs-correctness]]: [E] build pass and correctness can move
  in opposite directions, so a planning fold may lower first-pass compile
  rate while raising every later rung.

## Prediction

**Prerequisites** (without these, the fold cannot fail honestly):
1. `d1` is built with the C2 brief fields as a bare list (pattern named, no
   craft manner), so this fold's effect is attributable to the fold.
2. The graph reader scores **distance to each pattern**, not first match
   (`graph.js` currently tests cycle-plus-hub first).
3. At least one dev pitch whose natural shape is not spatial (a drama that
   wants Branch-and-Bottleneck, or a Gauntlet). All three current dev pitches
   are wayfinding premises (open decision J7). Adding a *dev* pitch is fine;
   the held-out set stays untouched.

**Instruments and direction.**
- **Graph gate (primary, G2, $0).** (a) Hard failures per game on the first
  pass, before any repair round: down against `d1`-bare. (b) Advisory
  distance between the declared and the built pattern: down.
- **Between-pitch structure spread** (graph gate, per-pattern distance):
  across dev pitches with different declared patterns, the built classes
  differ. For d0 they were one class.
- **Exhaustive explorer:** every ending the brief declares is reachable; the
  share of walks that finish inside the state bound rises (smaller maps).
- **Stop-rule instrument (G4/G6):** pairwise vs baseline up. No regression on
  false-choice rate or house quit depth.
- **Pre-registered cost:** first-pass compile rate may fall (the MAGE
  trade). That is expected and does not count as failure.

**Failure** (any one):
- (a) and (b) both inside the noise floor;
- built structure class the same across dev pitches whose declared patterns
  differ (the declaration had no effect);
- a regression beyond the floor on false-choice rate, house quit depth or
  pairwise.

## Risks

- **Anchoring.** Writing down the first shape could fix attention on it. The
  change requires two named alternatives to counter this; watch whether
  declared patterns still vary across pitches.
- **A contrarian house style.** The designer could learn to pick an unusual
  pattern regardless of pitch. A wayfinding pitch may rightly get Open Map;
  the test is that the shape moves *with* the pitch.
- **Measurement artefacts.** The first-match classifier and the all-wayfinding
  dev set could hide a real effect or fake one (see prerequisites).
- **Stale map.** The Level Design Book warns that plans go stale; the
  map-first revision clause is the guard. Watch for revisions that change the
  prose and leave the map behind.
- **Regressions.** A longer brief raises designer spend (rule 29 floors
  apply). A pen held tightly to the map may flatten variation inside units;
  watch the per-choice rubric at G3.
- **Wall check.** The change names no instrument, threshold or unwanted
  behaviour, and uses Ashwell's pattern names only.

## Outcome

