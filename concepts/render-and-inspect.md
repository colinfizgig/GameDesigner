---
title: Render and inspect (checking a built 3D scene by eye)
type: concept
status: draft
domains: [evaluation, llm-authorship, process]
feeds: [handbook, instruments]
evidence: empirical
tags: [3d, greybox, blender, vlm-critic, spatial-constraints, layout-solver, player-camera, technical-designer, scene-graph]
sources: ["[[sources/hu-2024-scenecraft]]", "[[sources/yang-2024-holodeck]]", "[[sources/jiang-2026-opengame]]"]
created: 2026-10-26
updated: 2026-10-26
---

# Render and inspect

## Definition

After a model builds a 3D scene from code, it renders the scene and **looks at the
picture** to check it against the intent, then revises. Two kinds of check meet here:

- **Geometric checks** that code can prove: no overlaps, everything inside bounds,
  floors under feet, paths reachable, every requested object present.
- **Reading checks** that only a look can judge: does the place read as what it was
  meant to be, is the thing that matters visible and legible, does the composition hold.

For a game the look has a particular vantage: **the player's camera**, at the
player's height and from the places the player will actually stand and approach.

## Origin

Language-to-3D research of 2023–2024. Holodeck
([[sources/yang-2024-holodeck|Yang et al. 2024]]) showed that LLM coordinates fail and
that relations plus a solver work; SceneCraft
([[sources/hu-2024-scenecraft|Hu et al. 2024]]) added a vision-language critic that
looks at the render and revises. Game-generation benchmarks use VLM judges on
screenshots to check visual usability and requested features
([[sources/jiang-2026-opengame|Jiang et al. 2026]]). The player-camera vantage is ours.

## Claims

### Language models place things badly by number

- [E] LLM-written coordinates ranked level with random placement in human rankings of
  room layouts ([[sources/yang-2024-holodeck|Yang et al. 2024]], Sec. 4.3, Table 1).
- [E] Stating relations (near, against the wall, facing, on top of) and solving for
  positions ranked best (same).
- [E] An agent's first layout is usually wrong even with a relation graph
  ([[sources/hu-2024-scenecraft|Hu et al. 2024]], Sec. 2.3).

### Looking fixes what the checks miss

- [E] A VLM comparing the render with the description and revising the code raised
  constraint satisfaction sharply; removing the loop was the largest single drop (88.9 full, 64.5
  without the library, 26.1 without the loop as well, 5.6 baseline)
  ([[sources/hu-2024-scenecraft|Hu et al. 2024]], Table 1, ablations read as cumulative).
- [E] The look also corrects the checks themselves (a "parallel" test that ignored
  orientation) (same, Sec. 2.3, one example).
- [E] Recurring fixes kept in a library improve later scenes (same, Sec. 2.4).
- [E] VLM judges can score visual usability and per-requirement presence from
  screenshots, which checks what is visible and requested, not quality
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 7).

### Code guards geometry, and can hide gaps

- [E] A solver with hard constraints never allows collision or out-of-bounds placement
  ([[sources/yang-2024-holodeck|Yang et al. 2024]], App. A.5).
- [E] It does so by **dropping** objects that do not fit (same): the scene passes the
  geometric check because something is missing.

### The vantage

- [E] Published critics and raters look from one composed render, from above, or in a
  360-degree sweep ([[sources/hu-2024-scenecraft|Hu et al. 2024]], Sec. 2.3;
  [[sources/yang-2024-holodeck|Yang et al. 2024]], Sec. 4). None looks from a walking
  player's eye.
- [S] What a player can see, read and reach is decided at eye height along the routes
  they take; an overview can show a correct scene that reads wrong from the path.
  See [[concepts/affordances-and-signposting]], [[frameworks/level-design-book]].

## Variants and contradictions

> [!contradiction] Look or prove?
> Holodeck guarantees geometry by construction and never looks; SceneCraft looks and
> lets the look rewrite the checks. Neither alone suffices for a game space: proof
> cannot tell whether a place reads, and a look from one angle misses an overlap behind
> a wall. Use both, and make each catch the other's blind spot.

> [!contradiction] A VLM critic is a judge
> The visual critic inherits judge problems ([[concepts/judge-reliability]],
> [[concepts/independence-of-judges]]): if the model that built the scene also judges
> its render, expect it to favour its own work. Prefer a separate seat or model for
> the look, and a fixed list of what to look for.

> [!question] Does a VLM see what a player sees?
> No study we found validates VLM readings of game screenshots against players'
> wayfinding or noticing. Treat the critic's look as a cheap first screen and Colin's
> walk-through as the test.

## Related

[[concepts/compile-vs-correctness]] · [[concepts/generate-and-test]] ·
[[concepts/agentic-design-pipelines]] · [[concepts/affordances-and-signposting]] ·
[[concepts/feedback-and-legibility]] · [[concepts/environmental-storytelling]] ·
[[concepts/scale-and-awe]] · [[frameworks/level-design-book]]

## Use

### Author side

For a technical designer building a greybox:

- Write placements as relations first (beside, facing, against, on, between), and let
  code turn them into positions.
- Run the geometric checks in code: overlaps, bounds, ground contact, reachable paths,
  and a count of everything the scene asked for against what was placed.
- Then render from the player's camera: at the spawn point, on the approach to each
  key place, and at each decision point. Look at each frame against what the place is
  meant to tell the player.
- Fix the scene, and also fix the check that let the error through.
- Keep a short running list of fixes that recur, and apply it at the start of the next
  build.

### Instrument side

- **Placed vs requested** count per build (catches silent omission).
- **Geometric pass rate** before any look: overlaps, out-of-bounds, floating objects,
  unreachable targets.
- **Player-camera frame set** saved per build at fixed vantages, so versions can be
  compared and a separate seat (not the builder) can review them blind.
- **Critic findings per frame**, tagged as fixed or open, and how many were found
  later by Colin's walk-through (the critic's miss rate).
