---
title: Proxy scoring and gaming the system
type: concept
status: draft
domains: [mechanics, gamification, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [goodhart, proxy, score, exploits, gaming-the-system, emergent-strategies, reward-design, ludonarrative, studio-measurement]
sources: ["[[sources/knaving-bjork-designing-for-fun]]", "[[sources/mda-framework]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/li-2026-meeplelm]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Proxy scoring and gaming the system

## Definition

Any score, stat or tally in a game is a simplified model of what the design
values. Players optimise what is counted, and sometimes the counted thing and
the valued thing come apart. This is Goodhart's hazard inside a game: when a
measure becomes a target, it stops measuring what it was meant to. "Gaming
the system" is the player's side of it: finding and using the gap between
the rule and its purpose.

## Origin

Knaving & Björk name the hazard for gamification
([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]],
pp. 132–133). MDA treats the same phenomenon as emergent strategy
([[sources/mda-framework|Hunicke et al. 2004]], p. 4). The vault's own
Goodhart wall (CLAUDE.md §2.1) is the same idea applied to measuring the
Game Author.

## Claims

- [S] Any measurement model of compliance is simpler than reality, and that
  simplification can steer users toward less effective behaviour: a diet
  scheme that scores "a muffin" whatever its size invites oversized muffins
  while users still follow the rules
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 132).
  A hypothetical.
- [S] A developer's anecdote: bus drivers penalised for braking stopped by
  running into the curb, so the reward layer overshadowed the skill it was
  meant to build (p. 132). An anecdote, not data.
- [T] Gaming the system is not necessarily malicious: exploiting a rule
  system can itself be an intrinsic pleasure of play (p. 133).
- [T] Flaws in any model can lead to unwanted behaviour, intended or not;
  no gamification model is perfect (p. 133).
- [P] Mechanics give rise to strategies nobody wrote down (camping and
  sniping from spawn points; bluffing from betting), which tuning must then
  address ([[sources/mda-framework|Hunicke et al. 2004]], p. 4). See
  [[concepts/emergent-dynamics]].
- [T] When a moral choice's options pay out about the same, players treat it
  as resource management, and the reward structure, not the story, decides
  what the choice is about
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]], "A
  man chooses, a slave obeys").
- [P] Good narrative resources run with the grain of the story, so that
  optimising them and playing the story point the same way
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]). See
  [[concepts/resource-narrative]].
- [S] Designing for known player types may make those types dominant: the
  typology becomes the target
  ([[sources/hamari-tuunanen-2014-player-types|Hamari & Tuunanen 2014]],
  pp. 48–49).
- [E] General-model judges cluster on safe high scores and fail to reproduce
  strong negative reactions
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 7): the measuring
  instrument has its own optimum, which a system tuned to it would learn.

## Contradictions

> [!contradiction] Exploit: harm or pleasure?
> Knaving & Björk hold both that a gameable model distorts the target
> behaviour (p. 132) and that gaming a rule system is an intrinsic pleasure of
> play (p. 133). MDA treats emergent strategies as dynamics to be steered by
> tuning, good or bad only relative to the target experience (p. 4). The
> resolution is per exploit: does it serve the piece's aims or undercut them?

> [!studio] The same hazard, one level up
> The studio measures the Game Author with walkers, ledgers, a house and
> judges, and the Author never sees the instruments' wording
> ([[studio/studio-mode-architecture]], Part G rule 3). The workshop's record
> shows the hazard in practice: gates passed vacuously on empty drafts, the
> pen cut content to appease a gate, and a director satisfied the promise
> ledger by striking promises ([[studio/lessons-from-the-witness-loop]] §6).
> Every studio score is a proxy, and the Author is a player who will find the
> muffin. The wall is necessary, not sufficient; watch for the Author meeting
> a ledger by subtraction.

## Related

[[concepts/emergent-dynamics]] · [[concepts/rewards-and-reinforcement]] ·
[[concepts/ludonarrative-fit]] · [[concepts/resource-narrative]] ·
[[concepts/feedback-and-legibility]] · [[concepts/meta-games-and-achievements]] ·
[[concepts/gamification]] · [[concepts/judge-reliability]] ·
[[concepts/player-types-and-personas]]

## Use

### Author side

- For every score, stat or tally, ask what play maximises it, and whether
  that play is what the piece wants.
- Align what is counted with what the story values. Where they diverge,
  either fix the count or make the divergence a deliberate, discoverable
  irony.
- When a loophole turns up, decide on purpose whether to close it, keep it as
  a secret, or make it a named strategy.
- Choose tracked resources whose scarcity is the theme, so that playing well
  and playing the story are the same act.

### Instrument side

- Compute the score-optimal path (by search or an optimising walker) and
  compare it with the intended path; the divergence is the measure.
- Keep an exploit census from playtests, recording whether players called each
  one fun or game-breaking.
- For the studio's own metrics, report size kept alongside every gate result,
  and watch ledgers for satisfaction by deletion.
- Rotate or vary house personas so the Author cannot fit to a fixed set.
