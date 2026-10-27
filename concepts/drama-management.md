---
title: Drama management
type: concept
status: draft
domains: [narrative, structure, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [drama-management, runtime-narration, storylets, salience, llm-narrator, commitments]
sources: ["[[sources/sun-2025-drama-llama]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/short-emily-choice-structures]]", "[[sources/winslow-yost-2022-stanley-parable-exhausting]]", "[[sources/jefferies-2018-shadows-of-doubt-devblog-10]]", "[[sources/potter-2022-shadows-of-doubt-preview]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Drama management

## Definition

A runtime component that decides what narrative content happens next, given
the current state and what the player just did. Classic versions select among
authored units; LLM versions replace coded preconditions with natural-language
conditions, or write the next scene themselves. It is the run-time cousin of
the storylet pool: the pool supplies the units, the manager chooses among
them ([[concepts/storylets-and-qbn]]).

For this vault the concept matters mainly as a **design shape** and a
**warning**, not as something the Author builds: studio mode compiles to
fixed ink, which has no runtime manager.

## Claims

- [T] Fully runtime LLM narration lowers authoring cost but tends toward
  homogeneous content and weak authorial control
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 2).
- [E] With an LLM as manager over author-written storylets, six experienced
  IF authors found stories coherent and characters believable, but three of
  six found the output clichéd ([[sources/sun-2025-drama-llama|Sun et al. 2025]],
  p. 4).
- [E] Natural-language triggers were quick to learn but felt stochastic in
  firing, and keeping them consistent absorbed authors' attention
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], pp. 4, 6).
- [E] LLM narrators under adversarial free-form play fail to keep
  commitments over long horizons: the best survived 20 turns in 42% of runs,
  and almost no run met every milestone in 100 turns
  ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], pp. 1, 3).
- [T] The failure comes from implicit state, re-inferred each turn
  ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], p. 9). See
  [[concepts/state-tracking]].
- [P] Salience-based selection (the system picks the best-fitting unit) is a
  light form of drama management: responsive and easy to grow, weak on arc and
  hard to test ([[sources/short-emily-choice-structures|Short 2016a]],
  Salience-Based Narrative).
- [P] Kennedy offers resource narrative as a design-led alternative to AI
  drama management: let resource states produce events, rather than a
  manager choosing them
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]). See
  [[concepts/resource-narrative]].
- [T] A director can answer straying in stages, so that leaving the path
  makes new content rather than failure. *The Stanley Parable*'s narrator
  notices, lures (an invented phone call), lays a guide line on the floor,
  scolds, pleads and finally gives up
  ([[sources/winslow-yost-2022-stanley-parable-exhausting|Winslow-Yost 2022]], n.p., closet passage).
- [P] Hidden fallbacks can keep a systemic case moving without a visible
  manager. In *Shadows of Doubt* a ladder of rules (signs of forced entry, a
  heard scream, then smell) draws citizens to the body so that it is always
  found ([[sources/jefferies-2018-shadows-of-doubt-devblog-10|Jefferies 2018]], n.p., discovery); when the player is stuck, more clues can be
  generated in the background, and a killer who strikes again offers a
  fresh scene ([[sources/potter-2022-shadows-of-doubt-preview|Potter 2022]], n.p.). How "stuck" is detected is not said [S].

> [!contradiction] A manager, or a design that needs none?
> Sun et al. pursue LLM managers for authorable responsiveness; Ma et al.
> show runtime narrators drifting from their commitments; Kennedy argues
> the drama can come from well-chosen resources with no manager at all. The
> sources agree that explicit state is the precondition for keeping
> promises; they disagree on whether a runtime judgement layer is worth its
> unreliability.

> [!studio] Why studio mode sidesteps it
> Compiled ink makes state explicit and text fixed, which removes the
> runtime half of the consistency problem
> ([[sources/ma-2026-ncp-bench]], studio note). What carries over is the
> shape: a pitch about accumulating pressure or relationship may suit a
> state-gated storylet structure better than a place-based hub
> ([[sources/sun-2025-drama-llama]], What this gives).

## Related

[[concepts/storylets-and-qbn]] · [[concepts/resource-narrative]] ·
[[concepts/state-tracking]] · [[concepts/consistency-and-state-errors]] ·
[[concepts/ai-as-gameplay-component]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/branching-structure]]

## Use

### Author side

- When a pitch is about pressure that builds or relationships that shift,
  consider a pool of state-gated units instead of a map of places.
- Write every condition as exact state, so the same situation always opens
  the same content.
- Let resource and relationship states produce the turns of the story where
  they can, rather than scripting each turn.

### Instrument side

- For any condition judged by a model, re-check the same state several times
  and report how often it fires.
- Per storylet, report reachability under walked play.
- For any runtime narrator, audit each turn against an explicit fact and
  commitment list.
