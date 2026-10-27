---
title: The Level Design Book
type: framework
status: draft
domains: [structure, process, playtesting, mechanics]
feeds: [handbook, instruments]
evidence: practitioner
tags: [level-design, pacing, beats, intensity, teach-test-twist, typology, gates, lock-and-key, critical-path, playtesting]
sources: ["[[sources/level-design-book]]", "[[sources/ashwell-2015-standard-patterns]]"]
created: 2026-10-08
updated: 2026-10-08
---

# The Level Design Book

A free, volunteer-run web book on level design for 3D games, founded by Robert
Yang, licensed CC BY-NC-SA 4.0 (used here as concepts only, no text
reproduced). Five chapters were read: **Pacing**, **Typology**, **Gates**,
**Critical path**, **Playtesting**. They supply the spatial-design side of
structure and process. Author: [[lit/yang-robert]].

## The parts

| Chapter | Core tools | IF translation (ours) |
|---|---|---|
| **Pacing** | five concerns (scope, hierarchy, causality, information, intensity); beats; beat sheets and intensity graphs; teach–test–twist; alternate intensity | beats are scenes; an intensity value per scene; a recurring choice-type introduced safely, then tested, then varied |
| **Typology** | named room and level layouts (corridor, switchback, arena, hub-and-spoke, loopback, string of pearls, time cave) | a spatial cousin of [[frameworks/ashwell-choice-patterns]] |
| **Gates** | hard, soft and hidden gates; forward and backward; lock and key; shortcuts | gates are state conditions ([[concepts/gating-and-lock-and-key]]) |
| **Critical path** | the intended main route as scoping spine | the shortest route that still carries the meaning ([[concepts/critical-path]]) |
| **Playtesting** | test early; observe silently; actions over words; trust the problem, not the proposed fix | silent observation plus ink telemetry ([[concepts/playtesting]]) |

The translation column is ours, following the source's own note that the
concepts transfer through the passage graph.

## Claims

- [P] Pacing has five concerns: scope, hierarchy, causality, information,
  intensity ([[sources/level-design-book|Level Design Book]], Pacing).
- [P] Beats are the unit; variation is the craft (pulse, accent, rest,
  motif); set pieces are costly, memorable beats
  ([[sources/level-design-book|Level Design Book]], Pacing).
- [P] Teach, test, twist: introduce an idea safely, ask for it with support,
  then vary it without prompting
  ([[sources/level-design-book|Level Design Book]], Pacing).
- [P] Alternate intensity, start quiet, and let a finale feel inevitable
  rather than maximal ([[sources/level-design-book|Level Design Book]],
  Pacing advice).
- [P] Show the lock before the key, and remind the player of the lock when
  they find the key ([[sources/level-design-book|Level Design Book]], Gates).
- [P] The critical path decides what is essential and what is optional; path
  first can feel artificial, space first is an alternative
  ([[sources/level-design-book|Level Design Book]], Critical path).
- [P] Watch rather than explain; a tester's problem is usually real even
  when their proposed fix is wrong
  ([[sources/level-design-book|Level Design Book]], Playtesting).

## What it is for

Planning and checking the order, rhythm and progression of a playable space,
and testing it with players. For the Author it supplies the pacing plan and
gating items of the design brief
([[studio/studio-mode-architecture]], C2 items 9–10).

## Known critiques and limits

> [!contradiction] The book argues against itself
> Its *Against pacing* section warns that pacing documents go stale and the
> built, playtested game must win over the plan; its *Against typology*
> section warns that named layouts feel artificial when overused. Hold its
> tools as planning aids, not as specifications. The studio's pacing ledger
> (declared intensity against banked units) is useful only if the declared
> curve is allowed to lose to play
> ([[studio/studio-mode-architecture]], Part D, D5).

- Written for 3D action, shooter and puzzle levels; every IF translation is
  ours, not the book's.
- Practitioner synthesis with industry examples; no studies.

## Concepts

[[concepts/pacing-and-intensity]] · [[concepts/gating-and-lock-and-key]] ·
[[concepts/critical-path]] · [[concepts/playtesting]] ·
[[concepts/iterative-design]] · [[concepts/branching-structure]] ·
[[frameworks/ashwell-choice-patterns]]

## Use

### Author side

- Draft a beat sheet before writing, with an intended intensity per scene;
  alternate tense and quiet; open quietly; let the last beat land.
- Introduce each recurring choice-type (trust, a resource, a skill) safely
  first, then let it bite, then twist it.
- Let the player meet each obstacle before its means, and recall the obstacle
  when the means appears.
- Know the shortest meaningful route and make every run pass its beats.
- Let the built piece overrule the plan when play shows the plan was wrong.

### Instrument side

- Plot intended intensity per passage over a run; check alternation and the
  shape of the finale.
- Check lock-before-key order in walked traces.
- Measure critical-beat coverage per run and minimal run length.
- Observe silently in playtests, log actions, and pair with ink telemetry
  (visited knots, choice frequencies).
