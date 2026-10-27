---
title: "f002: Every piece of state has a writer, a reader and a reason; keys before locks"
type: fold
status: proposed
target: designer
grounding: ["[[concepts/state-tracking]]", "[[concepts/gating-and-lock-and-key]]", "[[concepts/branching-structure]]", "[[concepts/planning-before-prose]]", "[[concepts/consistency-and-state-errors]]", "[[sources/ashwell-2015-standard-patterns]]", "[[sources/choice-of-games-design-articles]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/level-design-book]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]"]
predicts: "State ledger: first-pass written-never-read and read-never-written counts fall; state utilisation rises. Lock-and-key ledger: no lock without a reachable key, fewer keys without a lock. Graph gate: the bottleneck-state rule passes for declared Branch-and-Bottleneck games. Stop-rule instrument expected to follow: false-choice rate (per authored choice) down."
domains: [structure, choice, systems]
tags: [fold, G2, state-model, lock-and-key, bottleneck, storylet-discipline]
created: 2026-10-08
updated: 2026-10-08
---

# f002: Every piece of state has a writer, a reader and a reason; keys before locks

## The change

*Only this section is carried into the designer spec.*

**Plan each piece of state from the moment it is set to the moment it pays
off.**

- In the state model, give each variable or quality: its kind (progress,
  trait, value, relationship, resource, knowledge); the unit and choice that
  set or change it, and how; the later unit that reads it; and what the
  player meets there because of it.
- Name who holds each piece of state and toward whom: the keeper's trust in
  the player, the player's debt to the innkeeper. Give every change an actor.
- Add a variable only when the scene that reads it is already planned. Use
  what the story already remembers (a place visited, a choice already taken)
  before inventing a new one.
- Turn every fact that later text relies on (who is gone, what is carried,
  which door stands open) into declared state, set in the unit where it
  happens.
- Make the story's central tensions into tracked values, ideally as pairs
  that pull against each other, and let each act both move them and test
  them.
- At every point where routes rejoin, list the state that must come through
  the rejoin and the unit that will read it.
- For each gate, let the player meet the obstacle first, then place the means
  of passing it in a unit they can reach before they need it, and recall the
  obstacle when the means is found. Say for each gate whether every route
  passes it, most routes will, or only the curious find a way through.
- Keep the number of variables to what the length target can pay off.

## Grounding

- [[concepts/state-tracking]]
  - [P] State is what keeps choices significant in structures that re-merge
    ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], across
    patterns).
  - [P] Stats should embody the story's core conflicts, and each chapter
    should both change and test them; opposed pairs keep any one strategy
    from winning ([[sources/choice-of-games-design-articles|Fabulich 2011a, 2011b]]).
  - [P] ink's visit counts make every knot a testable fact without an
    explicit flag ([[sources/inkle-ingold-choice-and-ink|inkle, Writing with ink]],
    Parts 1, 5).
  - [P] Treating all state as one undifferentiated kind hid distinctions
    designers kept needing
    ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]). This
    is why the change asks for a kind per variable.
  - [E] LLM narrators that keep state implicit contradict established facts
    in 40–68% of adversarial interactions; [T] the cause is re-inferring the
    world from the transcript ([[sources/ma-2026-ncp-bench|Ma et al. 2026]],
    pp. 3, 9). Compiled ink removes the runtime half; the authoring half
    (text assuming a state its path did not set) remains.
- [[concepts/gating-and-lock-and-key]]: [P] show the lock before the key and
  recall it when the key is found; gates vary in strictness
  ([[sources/level-design-book|Level Design Book]], Gates). Concepts only;
  CC BY-NC-SA text never enters the spec.
- [[concepts/branching-structure]]: [P] a bottleneck keeps earlier choices
  alive only if state survives the rejoin (Ashwell 2015, Branch and
  Bottleneck).
- [[concepts/planning-before-prose]]: [E] the plan's value lies in fixing
  what changes and what is reached (Liu & Tatar 2026, pp. 1–2).
- [[studio/integrity-rules-for-the-author]]: repo rule 9 (every predicate an
  explicit subject) is the origin of the "name who holds it" line.

## Prediction

**Measured at G2, $0** (the state ledger and state utilisation are built in
`state.js`).

- **State ledger (primary):** first-pass written-never-read and
  read-never-written counts per game, before any ledger reminder, fall
  against the previous version.
- **State utilisation** (bot walkers): share of declared variables read on a
  typical path rises.
- **Lock-and-key ledger:** zero locks with no reachable key on first pass;
  fewer keys with no lock.
- **Graph gate:** for any game declaring Branch-and-Bottleneck, the
  state-through-bottleneck rule passes on first pass.
- **Stop-rule instrument:** false-choice rate (per authored choice, once the
  G1-remainder score exists) down. No regression on house quit depth.

**Failure:** state-ledger first-pass counts inside the noise floor; or state
utilisation unchanged; or false-choice rate or house quit depth regressing
beyond the floor.

**Report alongside:** the number of declared variables and whether each
exhaustive walk finished or hit the bound. More state means more walk
states (G1: 7 of 8 walks hit the 150,000-state bound).

## Risks

- **The false-choice rate moves by construction.** By E1's definition, options
  that leave different state are not false, even if nothing ever reads that
  state. Pre-register that a fall in false-choice rate counts for this fold
  only if the state ledger's written-never-read count falls with it.
- **Token reads.** The designer could satisfy "read later" with a reading
  that changes one word. State utilisation rises and nothing is felt. Watch
  the per-choice rubric and the house at G3.
- **State growth.** More variables inflate the walker's state space and
  truncate walks. The last line of the change is the guard.
- **Gate rigidity.** "Every route passes it" gates could turn into a
  corridor. Watch the graph gate's pattern distance (f001).
- **Wall check.** The change uses no ledger or detector wording and names no
  unwanted behaviour. The example holders ("the keeper's trust") are our own
  phrasing, not generated game text.

## Outcome

