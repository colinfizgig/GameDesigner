---
title: Multiple solutions and systemic design
type: concept
status: draft
domains: [systems, mechanics, structure, choice]
feeds: [handbook, instruments]
evidence: mixed
tags: [immersive-sim, play-your-way, multiple-solutions, emergence, progression, possibility-space, special-cases, exploits, consistency, deus-ex]
sources: ["[[sources/smith-2001-future-of-game-design]]", "[[sources/spector-2000-deus-ex-postmortem]]", "[[sources/juul-2002-emergence-and-progression]]", "[[sources/kim-2008-art-of-puzzles]]", "[[sources/nicholson-2016-ask-why]]", "[[sources/gilbert-2014-puzzle-dependency-charts]]", "[[sources/jefferies-2018-shadows-of-doubt-devblog-10]]", "[[sources/juul-2005-half-real]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Multiple solutions and systemic design

## Definition

Designing an obstacle so that it can be passed in more than one way, either by
**authoring** several routes (a vent, a keycard, a guard to talk past) or by
building the world from **consistent systems** (physics, materials, sound,
light) whose interactions let players invent routes the designer did not list.
The immersive-sim tradition calls the aim "play your way". The second kind
accepts solutions the designer never foresaw and treats most of them as
welcome.

## Origin

The immersive-sim designers at Looking Glass and Ion Storm: Warren Spector's
rules for Deus Ex and Harvey Smith's amendments requiring multiple solutions
([[sources/spector-2000-deus-ex-postmortem|Spector 2000]]); Smith's 2001
keynote for the systemic version
([[sources/smith-2001-future-of-game-design|Smith 2001]]). Juul supplies the
theory of emergence vs progression
([[sources/juul-2002-emergence-and-progression|Juul 2002]]).

## Claims

**Why**
- [P] Deus Ex aimed for every problem and place to be reachable several ways,
  through skills, augmentations, objects and weapons
  ([[sources/spector-2000-deus-ex-postmortem|Spector 2000]], design
  philosophy).
- [P] Its best moments came from interacting subsystems; its worst from
  scripted special cases that made players guess the designer's intent
  ([[sources/smith-2001-future-of-game-design|Smith 2001]], I).
- [P] Pre-authored branching solutions cap the possibility space;
  finer-grained systems widen it (Smith 2001, III).
- [T] Emergence sits between full designer specification and total player
  freedom ([[sources/juul-2002-emergence-and-progression|Juul 2002]],
  pp. 328–329).

**How**
- [P] Rules that hold everywhere (a property on a material, sound that carries
  the same for player and guard) give consistency and produce new solutions
  without new content (Smith 2001, III–IV).
- [P] Real-world-like behaviour lets players reason about solutions without
  tutorials (Smith 2001, III). See [[concepts/affordances-and-signposting]].
- [T] Players get better at a game by information reduction, learning to
  ignore what is irrelevant, which in many games means looking through the
  fiction to the rules
  ([[sources/juul-2005-half-real|Juul 2005]], ch. 4; book not read). Where the
  world's law *is* the puzzle, as in a systemic game, the fiction cannot be
  looked through, so such games get little tolerance for incoherence [S]. See
  [[concepts/world-consistency-and-secondary-belief]].
- [P] Tools need more than one kind of use; a power set that only harms cannot
  support other solutions (Smith 2001, IV).
- [P] Routes need real costs, or choosing among them is no decision
  (Spector 2000, what went right).
- [P] Interconnected maps with loops and several entrances carry multiple
  routes spatially (Spector 2000, design philosophy).
- [P] An a-ha shortcut beside a slower procedural route is a small-scale
  version: two ways through one puzzle
  ([[sources/nicholson-2016-ask-why|Nicholson 2016]], p. 13).
- [P] A puzzle may have more than one right answer, as long as each is clearly
  right ([[sources/kim-2008-art-of-puzzles|Kim 2008]]).
- [P] A slow lawful route can sit beside a fast transgressive one. In the
  2018 design of *Shadows of Doubt* a warrant costs paperwork and time while
  the suspect may act; breaking in is quick but only confirms a hunch, since
  what is found that way is inadmissible ([[sources/jefferies-2018-shadows-of-doubt-devblog-10|Jefferies 2018]], n.p., entry). The warrant
  route does not appear to have survived to release (source page).

**Costs**
- [P] Systems also produce exploits that break spaces (Deus Ex's
  proximity-mine wall climbing); they must be guarded against (Smith 2001,
  I, III).
- [P] Deeper systems need more readable feedback (Smith 2001, III). See
  [[concepts/feedback-and-legibility]].
- [P] In practice Deus Ex's multiple paths were shallower than planned and
  often hand-built (Spector 2000, what went wrong).
- [T] Players pursue the goal and settle on the best strategy; if that strategy
  is dull, the game is dull, however open it is (Juul 2002, p. 327).

> [!contradiction] What counts as emergence?
> Smith uses emergence for any player behaviour the designers did not predict,
> good or bad ([[sources/smith-2001-future-of-game-design|Smith 2001]]).
> Juul replies that designer surprise is a poor test, and that mine climbing
> is mere rule interaction, plainly derivable from the rules
> ([[sources/juul-2002-emergence-and-progression|Juul 2002]], pp. 325–326).
> For a designer the practical question is Smith's (was it foreseen, and is it
> welcome?); for analysis, Juul's.

> [!contradiction] Systems or authored routes?
> Smith argues systems save content work and give more freedom (Smith 2001,
> III); Spector's postmortem records that the shipped game's routes were often
> hand-built and special-cased (Spector 2000, what went wrong). Juul adds that
> meaning (story, culture) tends to ride on the authored progression parts
> (Juul 2002, p. 328). The disagreement is about cost and meaning, not about
> the aim.

> [!contradiction] Linear vs open
> Gilbert holds that nothing is worse than a linear adventure
> ([[sources/gilbert-2014-puzzle-dependency-charts|Gilbert 2014]]); yet
> sequential escape rooms are common and suit small spaces and whole-team
> tasks ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson
> 2015]], p. 17).

## Related

[[concepts/puzzle-design]] · [[concepts/emergent-dynamics]] ·
[[concepts/affordances-and-signposting]] · [[concepts/meaningful-choice]] ·
[[concepts/agency]] · [[concepts/feedback-and-legibility]] ·
[[concepts/puzzle-dependency-charts]] ·
[[concepts/world-consistency-and-secondary-belief]] · [[lit/smith-harvey]] ·
[[lit/spector-warren]] · [[lit/juul-jesper]]

## Use

### Author side

- Build each obstacle from rules that apply everywhere in the world; avoid
  one-off exceptions that only this obstacle obeys. The more the player must
  read the world for its rules, the fewer exceptions it can afford.
- Give every tool at least two kinds of use, and let tools act on each other.
- Author two or three distinct routes through each obstacle, keyed to
  different ideas, then let the systems add more.
- Give each route a real cost or risk so choosing it is a decision.
- Show the state of every hidden system with a readable sign.
- Decide in advance which unforeseen solutions are welcome (most) and which
  would break the space; guard only against the second kind.
- Check that the most effective way through is also an interesting one.
- Carry story beats on authored moments; let systems carry expression.

### Instrument side

- Route census: designed routes per obstacle vs distinct routes seen in
  playtests or found by a solver.
- Dominance: share of completions using the most common route.
- Exploit log: solutions that skip intended spaces, each tagged welcome or
  breaking.
- Special-case count: rules that apply to a single object or place.
