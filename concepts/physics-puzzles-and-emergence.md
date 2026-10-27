---
title: Physics puzzles and emergence
type: concept
status: draft
domains: [mechanics, systems, playtesting]
feeds: [handbook, instruments]
evidence: practitioner
tags: [physics, puzzles, emergent-solutions, exploits, determinism, replay, controllability, multiple-solutions, momentum]
sources: ["[[sources/valve-2007-portal-developer-commentary]]", "[[sources/valve-2011-portal-2-developer-commentary]]", "[[sources/harris-2019-what-the-golf-qa]]", "[[sources/fiedler-2010-floating-point-determinism]]", "[[sources/cote-2023-will-wright-toys]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Physics puzzles and emergence

## Definition

Puzzles solved by acting on a physical simulation (rolling, bouncing,
momentum, gravity) rather than by choosing from discrete moves. Because the
simulation is continuous, players find solutions the designer didn't plan:
**emergent solutions**. The designer's tasks are to make the physics
predictable enough to reason with, to decide which unplanned solutions to
keep, and to make the simulation reproducible.

This page is the physics-specific case of [[concepts/emergent-dynamics]].

## Origin

Practitioner record from Valve's *Portal* games and physics comedy
(*What the Golf?*); engine practice on deterministic simulation.

## Claims

### Controllability

- [P] Physics should be surprising but easy to control
  ([[sources/harris-2019-what-the-golf-qa|Harris 2019]]).
- [P] Bending physics slightly toward the intended outcome (funnelling into
  portals, bouncing back to the drop height) makes intended moves reliable
  ([[sources/valve-2011-portal-2-developer-commentary|Valve 2011]],
  Propulsion Flings; Repulsion Intro).
- [P] Show predicted trajectories where outcomes depend on launch physics
  (Valve 2011, Faith Plate).

### Emergent solutions

- [P] Testers find routes around puzzles; Valve sometimes closed them (a
  glass barrier) and sometimes kept them as clever alternatives
  ([[sources/valve-2007-portal-developer-commentary|Valve 2007]], TC04,
  TC14).
- [P] An escape sequence was deliberately solvable the "wrong" way to make
  the player feel they were cheating the system (Valve 2007, Escape, Lovejoy).
- [P] Physics edge cases at portals (objects straddling the plane,
  ceiling-to-ceiling portals) were hard to implement and were kept general so
  custom maps could exploit them (Valve 2007, TC08, Escape Part 2).
- [T] Toy-based design gives players several goals and creative ways to fail
  ([[sources/cote-2023-will-wright-toys|Cote 2023]], p. 2).

### Reproducibility

- [P] The same inputs can produce different physics on different builds,
  compilers or CPUs; determinism on one machine and build is achievable, across
  machines it is hard
  ([[sources/fiedler-2010-floating-point-determinism|Fiedler 2010]]).
- [P] Replays stored as inputs may not play back on another architecture
  (Fiedler 2010, contributor).

## Contradictions

> [!contradiction] Close the exploit or keep it?
> Valve did both (TC04 closed, TC14 kept), with no stated rule. A brief that
> wants many solutions per hole should lean toward keeping, but every kept
> exploit is a route the hole must still survive [S].

> [!contradiction] Real physics or helpful physics?
> Valve bends physics toward success (Valve 2011). A project whose pillar is
> "real golf physics" has to decide where helping is allowed: inside portals
> and at cups, perhaps, but not on the turf the player reads [S].

## Related

[[concepts/emergent-dynamics]] · [[concepts/portal-mechanics-and-puzzles]] ·
[[concepts/core-toy-first]] · [[concepts/golf-game-design]] ·
[[concepts/minigolf-hole-design]] · [[concepts/feedback-and-legibility]] ·
[[concepts/playtesting]]

## Use

### Author side

- Make the physics the player reads (turf, slopes, banks) honest and
  consistent; if anything helps the ball, hide the help inside portals or near
  the cup.
- For every hole, list the intended solutions, then hand it to testers and
  record the ones you didn't intend; keep those that feel clever.
- Give each hole a tolerance band: a range of strokes that succeed, wide enough
  to survive small simulation drift.
- When a shot's outcome depends on momentum through a portal, make the
  relation between speed in and speed out readable.
- Design misses to be entertaining or informative, not just failed.

### Instrument side

- Run a shot solver over a grid of aim and power and map the success region;
  report its size and shape per hole.
- Replay the solver's winning shots on each target build and count
  divergences.
- Log tester solutions and classify them as intended, kept-emergent or
  unwanted.
