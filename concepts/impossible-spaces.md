---
title: Impossible spaces
type: concept
status: draft
domains: [structure, aesthetics, weird]
feeds: [handbook, instruments]
evidence: mixed
tags: [impossible-spaces, non-euclidean, self-overlapping-architecture, world-wrapping, portals, wayfinding, vr, redirected-walking, disorientation]
sources: ["[[sources/suma-2012-impossible-spaces]]", "[[sources/wobbeking-2023-tea-for-god-review]]", "[[sources/chyr-manifold-garden-gdc-sessions]]", "[[sources/freitag-2014-interactive-portals]]", "[[sources/anderton-2024-vr-locomotion-commercial-review]]", "[[sources/valve-2007-portal-developer-commentary]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Impossible spaces

## Definition

Spaces whose parts are each locally ordinary but which cannot fit together in
ordinary geometry: rooms that overlap, corridors longer inside than out, worlds
that wrap so that falling returns you to where you began, a door in the open
desert that opens onto a motel corridor. They are built with portals,
overlapping architecture, or wrapping. In VR research the term has a narrower
meaning: **self-overlapping architecture** that lets a user walk a large
virtual interior inside a small physical room.

## Origin

Suma and colleagues (2012) named and tested impossible spaces for VR walking.
Commercial games use the idea for wonder (*Antichamber*, *Manifold Garden*),
puzzles (*Portal*), and room-scale VR (*Tea for God*). Antichamber and
Superliminal are canonical too, but no source on them was verified for this
page.

## Claims

### Perception

- [E] Users fail to notice substantial overlap: about 56% for small rooms,
  about 31% for rooms filling a 9 m workspace
  ([[sources/suma-2012-impossible-spaces|Suma et al. 2012]], abstract).
- [E] Distance judgements into overlapping rooms behave as if the space were
  uncompressed (abstract).
- [E] The illusion seemed stronger for users unaware of the manipulation
  (abstract).
- [P] In a commercial game, a reviewer stopped questioning overlapping
  corridors within minutes, even while seeing the trick
  ([[sources/wobbeking-2023-tea-for-god-review|Wöbbeking 2023]]).

### Wayfinding

- [P] Flat-world level design tools break: height no longer works as a
  landmark or gate in a wrapped world
  ([[sources/chyr-manifold-garden-gdc-sessions|Chyr 2016]], description).
- [P] What survives: avoid vast flat areas; guide with subtle repeated
  architectural elements; every element must have and show a purpose (Chyr
  2016).
- [P] Testers constantly got lost in impossible geometry; making it readable
  was a major development problem (Chyr 2020, announcement).
- [P] Portal players needed a fixed reference point before portals made sense
  ([[sources/valve-2007-portal-developer-commentary|Valve 2007]], TC00).

### In VR

- [E] Walk-through portals can redirect a walking user without added sickness
  ([[sources/freitag-2014-interactive-portals|Freitag et al. 2014]],
  abstract).
- [E] Redirected walking is almost absent from commercial VR: two titles among
  330 surveyed, one of them *Tea for God*
  ([[sources/anderton-2024-vr-locomotion-commercial-review|Anderton et al. 2024]],
  PDF p. 11).
- [P] Real walking through impossible corridors kept nausea low; fast
  artificial motion did not (Wöbbeking 2023).

## Contradictions

> [!contradiction] Hidden trick or shown wonder?
> VR research values impossible spaces the user does **not** notice (Suma et
> al. 2012). Games like Manifold Garden make the impossibility the **point**,
> and their problem is the opposite: players notice too much and get lost
> (Chyr 2020). The two traditions want different things from the same
> geometry.

> [!question] Disorientation as aesthetic
> When is getting lost the weird pleasure the game wants, and when is it a
> failure? See [[concepts/the-eerie-and-the-weird]],
> [[concepts/held-open-ambiguity]]. No source here measures it.

## Related

[[concepts/portal-mechanics-and-puzzles]] · [[concepts/vr-locomotion-and-comfort]] ·
[[concepts/scale-and-awe]] · [[concepts/the-eerie-and-the-weird]] ·
[[concepts/feedback-and-legibility]] · [[concepts/environmental-storytelling]] ·
[[frameworks/level-design-book]]

## Use

### Author side

- Keep each room locally consistent; let the impossibility live only in how
  rooms connect.
- Give the player one fixed landmark visible from many places (a moon, a
  tower, a sign) before scrambling the connections.
- Use repeated motifs to tell the player which region they're in, not height
  or distance.
- Decide per connection whether the impossibility is a reveal (show it, let
  the player notice) or a convenience (hide it behind a turn or a closed door).
- In VR, prefer impossibilities the player walks through to ones that move the
  player artificially.

### Instrument side

- Ask testers to sketch the map after a session; compare against the true
  connectivity to see where the mental model breaks.
- Log time-to-reorient after passing a connecting portal.
- Count "lost" events: backtracking loops, revisits without progress.
- Ask whether testers noticed a hidden overlap; separate noticed-and-delighted
  from noticed-and-confused.
