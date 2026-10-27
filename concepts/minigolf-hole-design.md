---
title: Mini-golf hole design
type: concept
status: draft
domains: [mechanics, structure, aesthetics, narrative]
feeds: [handbook, instruments]
evidence: practitioner
tags: [minigolf, hole-design, course-pacing, obstacles, skill-vs-spectacle, theme, lost-balls, lore, putt-putt, tom-thumb, vr]
sources: ["[[sources/walkabout-mini-golf-design-interviews]]", "[[sources/chotas-kerr-1992-miniature-golf]]", "[[sources/valve-2011-portal-2-developer-commentary]]", "[[sources/harris-2019-what-the-golf-qa]]", "[[sources/level-design-book]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Mini-golf hole design

## Definition

The craft of a single putting hole and of a course of holes: tee, green,
cup, banks, obstacles, slopes and hazards, plus the theme and set dressing
around them. A hole is a small, legible physics puzzle with a universally
known goal (ball in cup, fewest strokes). A course sequences holes into a
paced journey.

## Origin

American mini golf: a 1916 Pinehurst course, Frieda Carter's themed Tom Thumb
course (1926), the 1930 craze, and Don Clayton's skill-focused Putt-Putt
(1954). In games, *Walkabout Mini Golf* (VR) is the leading reference; its
art director came from Disney Imagineering.

## Claims

### Spectacle versus skill

- [P] Mini golf began as themed spectacle: gnomes, hollow logs, a fairy-tale
  garden ([[sources/chotas-kerr-1992-miniature-golf|Chotas & Kerr 1992]]).
- [P] Putt-Putt's counter-tradition stripped novelty for pure putting skill;
  Clayton saw novelty obstacles as luck (Chotas & Kerr 1992).
- [P] The skill ceiling is low: easy to get fairly good, pointless to get very
  good (Margolies, reported in Chotas & Kerr 1992).

### A course as a paced place

- [P] Pace a course like a story: easy opener, building variations, a
  release, a climax at 9, a reset at 10, a high point at 18
  ([[sources/walkabout-mini-golf-design-interviews|Koczy 2023]]).
- [P] Make some holes deliberately simple so players feel good at golf;
  alternate large and small spaces for a sense of arrival
  ([[sources/walkabout-mini-golf-design-interviews|Carson 2022]]).
- [P] Meet the visitor's expectation, then play with it; lead with
  breadcrumbs (Carson 2022).
- [P] Rest spaces between dense puzzles and staged shifts in scale help pace
  a run of puzzles ([[sources/valve-2011-portal-2-developer-commentary|Valve 2011]],
  The Ascent). See [[concepts/pacing-and-intensity]].

### Mechanic and theme

- [P] Choose a course mechanic that fits the theme (wind, inverted gravity);
  the gravity mechanic was proven on one hole before a course was built on it
  (Carson 2022; Koczy 2023).
- [P] A hole can surprise the body in VR: a ball rolling back at the
  player's head makes them dodge (Koczy 2023).

### Lore and secrets

- [P] Lore lives in set dressing and optional hunts: scavenger hunts tie the
  course story together; hidden "lost balls" reward exploration and have been
  made harder over time (Koczy 2023).
- [P] Small environmental details let players invent and share stories
  (Carson 2022). See [[concepts/environmental-storytelling]].
- [P] Risky, eerie or hard ideas go in optional variants (hard/night modes),
  which fewer players see; the base course stays pleasant to linger in
  ([[sources/walkabout-mini-golf-design-interviews|Martell 2023]]).

## Contradictions

> [!contradiction] Obstacle as luck, or obstacle as delight?
> Clayton (Putt-Putt) held that novelty obstacles turn skill into luck
> (Chotas & Kerr 1992). The Tom Thumb and Walkabout traditions make novelty
> the draw. A portal hole is a novelty obstacle by Clayton's lights unless its
> outcome is predictable from the shot; reliability is what turns spectacle
> back into skill [S].

> [!contradiction] Calm place or eerie place?
> Walkabout keeps its base courses calm and puts the eerie in optional night
> modes (Martell 2023). A project whose core aesthetic is lonely and strange
> has to decide how much of that to put on the main path. See
> [[concepts/dread-and-withholding]].

## Related

[[concepts/golf-game-design]] · [[concepts/portal-mechanics-and-puzzles]] ·
[[concepts/physics-puzzles-and-emergence]] · [[concepts/scale-and-awe]] ·
[[concepts/environmental-storytelling]] · [[concepts/pacing-and-intensity]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/competence-and-mastery]] ·
[[frameworks/level-design-book]]

## Use

### Author side

- Read every hole from the tee: the player should see the cup, or see where
  the route to it begins.
- Decide per hole whether it is a skill hole (predictable, rewards a good
  stroke) or a spectacle hole (a show the ball rides through), and make the
  spectacle reliable.
- Sequence a course with an easy opener, rising variations, a breather, a
  midpoint peak and a finale; include a few holes the player will ace.
- Prove each new mechanic on one hole before building a course around it.
- Carry lore in set dressing, hidden balls and optional hunts, not text.
- Put the strangest and hardest ideas in optional routes or variants.
- Use the genre's own Americana (themed obstacles, roadside courses) as
  setting.

### Instrument side

- Per hole: strokes distribution, share of holes-in-one, and share of
  maximum-stroke outs; flag holes with no aces and holes with only aces.
- Measure time-to-first-shot (reading time) per hole.
- Count lost-ball and lore finds per session to see whether optional content
  is discovered.
- Ask testers to rank holes by fun; compare against strokes and reading time.
