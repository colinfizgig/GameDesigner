---
title: Gating and lock-and-key
type: concept
status: draft
domains: [structure, systems, choice]
feeds: [handbook, instruments]
evidence: practitioner
tags: [gates, lock-and-key, progression, shortcuts, qualities, hard-gate, soft-gate, hidden-gate]
sources: ["[[sources/level-design-book]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/short-emily-choice-structures]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Gating and lock-and-key

> [!note] Alias
> Studio pages link this idea as `concepts/lock-and-key-gating`. This is the
> page they mean.

## Definition

Devices that control progression: conditions that must (or usually will) be
met before content opens. In level design a gate is a door, a ledge or a
guard; in IF it is a **state condition** on a choice, a divert or a
storylet. A **lock and key** pairs an obstacle the player meets with a means
found elsewhere.

## Claims

- [P] Gates vary by strictness (hard gates must be passed; soft gates can be
  skipped but usually are not; hidden exits reward search) and by direction
  (forward gates block progress, backward gates block retreat)
  ([[sources/level-design-book|Level Design Book]], Gates).
- [P] Show the lock before the key, so finding the key feels like solving a
  problem; remind the player of the lock when they get the key
  ([[sources/level-design-book|Level Design Book]], Gates, Lock and key).
- [P] Shortcuts opened from the far side make return quick and reward it
  ([[sources/level-design-book|Level Design Book]], Gates, Shortcuts).
- [P] Qualities gate storylets: resource gates, skill gates and progress gates
  decide what is offered
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010b]];
  [[sources/short-emily-choice-structures|Short 2019]], video game section).
- [P] A quality granted at a storyline's end can lock its storylets out for
  good, a gate that keeps finished threads finished
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010b]]).
- [T] Games of the period rarely punished curiosity; they punished failure
  to progress, withholding narrative from players who did not investigate
  ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]], p. 21). That
  is gating on investigation.
- [T] [S] A weird game can invert the convention and make investigation the
  cost: knowledge leads toward the dire ending
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
  p. 284). The key opens the lock and is also the harm.

> [!contradiction] Gates reward curiosity, or punish it?
> Level design's lock-and-key treats finding the key as the reward.
> Krzywinska (2002) observes that games withhold story from the incurious;
> Haahr (2023) proposes that cosmic horror should make the curious pay. Both
> are gates on knowledge; they differ in which way the cost runs, and the
> brief should say which.

> [!studio] The lock-and-key ledger
> The brief's gating item names which beats are gated, how strictly, and by
> which key; every key must be reachable before its lock
> ([[studio/studio-mode-architecture]], C2 item 10, from the Level Design
> Book). The D5 lock-and-key ledger makes a lock with no reachable key a
> hard failure and a key with no lock a broken promise.

## Related

[[concepts/storylets-and-qbn]] · [[concepts/state-tracking]] ·
[[concepts/critical-path]] · [[concepts/branching-structure]] ·
[[concepts/pacing-and-intensity]] · [[concepts/cosmic-horror]] ·
[[concepts/held-open-ambiguity]] · [[frameworks/level-design-book]]

## Use

### Author side

- Let the player meet the obstacle (the locked door, the suspicious guard,
  the sealed letter) before the means to pass it, and recall the obstacle
  when they find the means.
- Mix gate strictness: some conditions every route must meet, some most
  players will meet, some that only the curious find.
- Reward return with a shortcut or a changed welcome.
- Close finished storylines with state so their content stays closed.
- Decide whether curiosity is rewarded or charged for in this piece, and
  gate knowledge accordingly.

### Instrument side

- In walked traces, check that each lock is met before its key is acquired.
- Classify each condition as hard, soft or hidden; flag soft gates nobody
  passes and hidden ones nobody finds.
- Flag locks with no reachable key and keys never used on any lock.
