---
title: VR locomotion and comfort
type: concept
status: draft
domains: [mechanics, evaluation, aesthetics]
feeds: [handbook, instruments]
evidence: mixed
tags: [vr, locomotion, comfort, simulator-sickness, vection, teleport, snap-turn, vignette, tunnelling, room-scale, portals, accessibility]
sources: ["[[sources/anderton-2024-vr-locomotion-commercial-review]]", "[[sources/freitag-2014-interactive-portals]]", "[[sources/suma-2012-impossible-spaces]]", "[[sources/wobbeking-2023-tea-for-god-review]]", "[[sources/walkabout-mini-golf-design-interviews]]"]
created: 2026-10-08
updated: 2026-10-08
---

# VR locomotion and comfort

## Definition

How a VR player moves through a virtual space larger than their room, and how
to do it without simulator sickness. **Vection** is the illusion of
self-motion from visual flow; when the eyes report motion the inner ear
doesn't feel, many people get sick. Techniques fall into physical movement
(room-scale walking, redirected walking, impossible spaces), artificial
continuous movement (joystick sliding), discrete movement (teleport, blink),
grab-based movement (climbing, hand walking), and turning (smooth or snap).
Comfort aids include **vignettes** (tunnelling: narrowing the field of view
during motion).

## Origin

VR research since the 1990s; the consumer VR era (2016 onward) moved many
findings into practice.

## Claims

### What practice looks like

- [E] Room-scale movement is near universal in popular VR apps (248 of 330);
  snap turn (166) and joystick sliding (130) are common; vignettes (82)
  moderate ([[sources/anderton-2024-vr-locomotion-commercial-review|Anderton et al. 2024]],
  PDF p. 11).
- [E] Teleport is declining: 48% of 2016 releases, 18% of 2023 (PDF pp. 2,
  17). Grab locomotion rose from 3% to over 30% (PDF p. 10).
- [E] Snap turn and vignettes reflect academic sickness research in practice;
  the vignette reduces field of view during acceleration (citing Fernandes &
  Feiner 2016) (PDF p. 11).
- [E] Apps offer more techniques each year (3.9 to 5.95 per app) but rarely
  let players swap a demanding technique for an accessible one; optional
  settings are mostly vignettes and snap turn (PDF pp. 11-12, 15).

### Portals and walking

- [E] Walk-through portals can reorient a walking user with no added sickness
  and more walking than teleport, though tasks take longer
  ([[sources/freitag-2014-interactive-portals|Freitag et al. 2014]], abstract).
- [E] Overlapping architecture lets natural walking cover a larger interior
  ([[sources/suma-2012-impossible-spaces|Suma et al. 2012]], abstract).
- [P] In a commercial impossible-space game, real walking kept nausea low;
  fast moving platforms and vehicles were the exceptions
  ([[sources/wobbeking-2023-tea-for-god-review|Wöbbeking 2023]]).

### Bodies in VR

- [P] VR players react physically to objects coming at them (dodging a
  returning ball) ([[sources/walkabout-mini-golf-design-interviews|Koczy 2023]]).
- [P] Players will leave the set and look behind it; this didn't seem to harm
  the experience in *Walkabout* (Carson 2022).

## Contradictions

> [!contradiction] Teleport: standard or fading?
> Research papers often assume teleport is the industry default; the
> commercial review finds it in under a fifth of 2023 releases (Anderton et
> al. 2024, PDF pp. 3, 17). Teleport remains a common comfort *alternative*
> (PDF p. 12).

> [!question] Camera following a ball through a portal
> No source here tests what happens to comfort when a VR camera follows a
> ball's motion, or jumps through a portal. The safe inference is that a
> player-controlled cut is gentler than an automatic glide [S].

## Related

[[concepts/controls-and-input]] · [[concepts/immersion-and-presence]] ·
[[concepts/impossible-spaces]] · [[concepts/portal-mechanics-and-puzzles]] ·
[[concepts/scale-and-awe]] · [[concepts/annoyance-and-friction]]

## Use

### Author side

- Let the player walk to the ball at room scale where they can, and offer
  both a discrete move (teleport or step-through) and smooth movement for the
  rest.
- Offer snap and smooth turning and an optional vignette from the start.
- Treat stepping through a portal as the main long-distance travel: it is a
  cut the player chooses, not a glide.
- Never move the VR camera on the player's behalf: follow the ball with a
  separate view or a player-triggered jump, not a camera ride.
- Avoid fast artificial motion, vehicles and moving platforms on the main
  path.
- Use the body: let balls, doors and openings sit where the player can lean,
  crouch and peer.
- Keep desktop and VR on the same holes; design for the stricter platform
  (VR) and let desktop inherit.

### Instrument side

- Administer a short sickness checklist after VR sessions and compare
  locomotion settings.
- Log which locomotion and turning options testers choose and when they
  switch.
- Record session length and early quits in VR versus desktop on the same
  holes.
- Flag any scripted camera motion in VR builds for review.
