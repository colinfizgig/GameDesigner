---
title: Ability and knowledge gates
type: concept
status: draft
domains: [structure, mechanics]
feeds: [handbook, instruments]
evidence: practitioner
tags: [metroidvania, metroidbrainia, knowledge-gate, ability-gate, learn-action, outer-wilds, the-witness, reusable-knowledge, sequence-breaking]
sources: ["[[sources/dias-2025-knowledge-games]]", "[[sources/nutt-2011-blow-designing-the-witness]]", "[[sources/level-design-book]]", "[[sources/gilbert-2014-puzzle-dependency-charts]]", "[[sources/nicholson-2016-ask-why]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Ability and knowledge gates

## Definition

Two ways to hold back part of a game world. An **ability gate** opens when the
player character gains something (a double jump, a key item, a tool): the game
state changes. A **knowledge gate** opens when the player understands
something (how a mechanism behaves, a code, a rule of the world): nothing in the
game state need change, since the key is in the player's head. Metroidvanias
are built mainly on ability gates; "knowledge games" (sometimes called
metroidbrainias, or "learn action") on knowledge gates. Most puzzle games mix
both.

## Origin

The ability-gated world is the metroidvania tradition. The knowledge-gate idea
is stated by Jonathan Blow for The Witness
([[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]) and mapped by
Bruno Dias ([[sources/dias-2025-knowledge-games|Dias 2025]]). General gate
types are in [[concepts/gating-and-lock-and-key]].

## Claims

- [P] The Witness recasts the lock-and-key so that the solution is knowledge
  the player holds, not an item they carry
  ([[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]).
- [P] [T] In a knowledge game the player's knowledge is a central progression
  resource, and in a pure case the only one
  ([[sources/dias-2025-knowledge-games|Dias 2025]], knowledge games).
- [T] Knowledge the game supplies differs from insight the player gains by
  experimenting with a system (Dias 2025, knowledge games).
- [P] Strong knowledge gates ask for a model of how something works, reusable
  far from where it was learned; a copied password does not count
  (Dias 2025, features).
- [T] In the narrow sense, knowledge gating opens physical space as an ability
  opens a ledge (Outer Wilds, Animal Well) (Dias 2025, knowledge gating).
- [P] Deduction-style gates must resist guessing and exhaustive trial
  (wide answer spaces, batch checking) (Dias 2025, deduction games).
- [P] Gates vary in strictness (hard, soft, hidden) and direction; show the
  lock before the key ([[sources/level-design-book|Level Design Book]],
  Gates).
- [P] Act-ending bottlenecks let players file knowledge away and clear their
  inventory ([[sources/gilbert-2014-puzzle-dependency-charts|Gilbert 2014]]).
- [P] A challenge can be made meaningful by earning the player a tool, which may
  be physical or mental (an encoding scheme, a new way of seeing)
  ([[sources/nicholson-2016-ask-why|Nicholson 2016]], p. 8).

> [!contradiction] What makes a knowledge gate?
> Blow's formulation is broad: any gate whose key is understanding
> ([[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]). Dias narrows
> it: one-off facts like a password do not make a knowledge game; the
> knowledge must form a reusable model, and knowledge gating proper needs a
> physical space ([[sources/dias-2025-knowledge-games|Dias 2025]]).

> [!question] Replay and spoilers
> A knowledge gate stays open for a player who already knows, so a returning
> player can skip ahead; an ability gate resets with a new save. None of the
> vault's sources measures how knowledge-gated games fare on replay, which
> matters for a brief that wants replay rewarded.

## Related

[[concepts/gating-and-lock-and-key]] · [[concepts/aha-and-insight]] ·
[[concepts/puzzle-dependency-charts]] · [[concepts/critical-path]] ·
[[concepts/affordances-and-signposting]] · [[concepts/held-open-ambiguity]] ·
[[lit/blow-jonathan]]

## Use

### Author side

- Decide for each gate whether it opens on something the player has or on
  something the player understands, and mix the two on purpose.
- Make understanding reusable: a principle learned at one place should open
  something elsewhere, ideally far away.
- Show the understanding before it is needed, somewhere the player can see it
  work, then ask for it again in a new form.
- Where a gate could be passed by trying every option, widen the options or
  check several answers together.
- Let a player who already knows move faster, and make the second pass
  rewarding in its own right.
- Close each chapter with a clear solve so the player can set its knowledge
  aside.

### Instrument side

- Knowledge ledger: for each gate, the idea it requires and where that idea is
  first demonstrated; flag gates whose idea is never shown.
- Reuse count per idea and distance from introduction.
- Brute-force check: can a gate be passed by exhaustive trial in reasonable
  time?
- Replay traces: time to completion and order of gates for returning players.
