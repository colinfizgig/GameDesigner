---
title: Golf game design
type: concept
status: draft
domains: [mechanics, systems, aesthetics]
feeds: [handbook, instruments]
evidence: practitioner
tags: [golf, physics, putting, stroke-input, legible-goal, one-idea-many-levels, replay, determinism, social-play, vr]
sources: ["[[sources/harris-2019-what-the-golf-qa]]", "[[sources/walkabout-mini-golf-design-interviews]]", "[[sources/chotas-kerr-1992-miniature-golf]]", "[[sources/fiedler-2010-floating-point-determinism]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Golf game design

## Definition

Designing video games around golf's structure: one object, one stroke at a
time, a cup, and a score counted in strokes. The genre spans simulations,
arcade and procedural golf (*Desert Golfing*), puzzle golf (*Kirby's Dream
Course*, *Wonderputt*), party physics (*Golf With Your Friends*), parody
(*What the Golf?*), and VR mini golf (*Walkabout*). Only *What the Golf?* and
*Walkabout* have verified sources in this vault; the others are named as
reference titles only.

## Origin

Practitioner interviews and real mini-golf history. No research literature
found on golf games as a genre.

## Claims

### The frame

- [P] Golf's goal is known to everyone, which makes it a frame that can carry
  enormous variation; *What the Golf?* built hundreds of levels on one idea
  ([[sources/harris-2019-what-the-golf-qa|Harris 2019]]; GDC 2020
  announcement).
- [P] Keep the input stable and vary everything else (Harris 2019). [S] The
  stroke (aim, power, release) is the genre's one verb; see
  [[frameworks/mechanics-as-verbs]].
- [P] Physics can be surprising but must stay easy to control (Harris 2019).
- [P] Short holes make a failed idea cheap for the player (Harris 2019).

### The social and calm side

- [P] Turn-taking turns waiting into social, looking-around time
  ([[sources/walkabout-mini-golf-design-interviews|Carson 2022]]). See
  [[concepts/social-play]].
- [P] A golf course can be a calm place to hang out in, not only a challenge
  ([[sources/walkabout-mini-golf-design-interviews|Martell 2023]]).

### Skill

- [P] Mini golf's skill ceiling is low; Putt-Putt's founder treated
  novelty-obstacle outcomes as luck
  ([[sources/chotas-kerr-1992-miniature-golf|Chotas & Kerr 1992]]).

### Physics as a system

- [P] Physics results can differ across builds and machines; replays stored
  as inputs may not play back elsewhere
  ([[sources/fiedler-2010-floating-point-determinism|Fiedler 2010]]). Shot
  verification, ghosts and shared trick shots depend on this.

## Contradictions

> [!contradiction] Mock golf or honour it?
> *What the Golf?* mocks golf yet still scores by golf's rules; the team chose
> golf because its goal is universal (Harris 2019). Putt-Putt honours putting
> skill and distrusts novelty (Chotas & Kerr 1992). A portal golf game sits
> between: the portal is a novelty, the putt must remain a skill [S].

> [!question] Stroke count or exploration?
> In an exploration game, does the stroke count matter? No source here
> addresses golf whose main reward is discovery rather than par.

## Related

[[concepts/minigolf-hole-design]] · [[concepts/core-toy-first]] ·
[[concepts/physics-puzzles-and-emergence]] · [[concepts/controls-and-input]] ·
[[concepts/feedback-and-legibility]] · [[concepts/social-play]] ·
[[concepts/mechanic-recontextualization]]

## Use

### Author side

- Keep the stroke the same everywhere; let holes vary what the stroke means.
- Make the ball's behaviour predictable enough that a good stroke usually
  gives a good result, and surprising only where the hole intends it.
- Keep holes short enough that a failed attempt costs seconds.
- Decide early what the stroke count is for (score, a soft guide, or nothing)
  and design rewards to match.
- Treat the physics build as part of the design: verify holes on the build
  players get, and leave tolerance for drift.

### Instrument side

- Measure stroke variance on a hole across repeated identical-intent shots;
  high variance on a skill hole signals unreliable physics.
- Replay recorded inputs on each target platform and compare final ball
  positions.
- Track retries per hole and time per attempt.
