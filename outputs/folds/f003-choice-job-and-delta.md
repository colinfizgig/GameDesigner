---
title: "f003: Every authored choice declares its job (kernel or satellite) and its state delta"
type: fold
status: proposed
target: designer
grounding: ["[[concepts/kernels-and-satellites]]", "[[concepts/meaningful-choice]]", "[[concepts/choice-idioms-small-scale]]", "[[concepts/false-choice]]", "[[concepts/branching-structure]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/choice-of-games-design-articles]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/inkle-ingold-choice-and-ink]]"]
predicts: "Choice ledger: share of authored choices with a declared, non-empty state delta that a later unit reads rises. Exhaustive explorer: distinct kernel sequences reachable at least match the declared kernel choices. Stop-rule instruments: false-choice rate (per authored choice) down; per-choice rubric up at G3."
domains: [choice, structure, narrative]
tags: [fold, G2, choice-ledger, kernels, satellites, unit-brief]
created: 2026-10-08
updated: 2026-10-08
---

# f003: Every authored choice declares its job (kernel or satellite) and its state delta

## The change

*Only this section is carried into the designer spec.*

**Give every choice a job before it is written.**

- In each unit brief, mark each choice as one of two kinds:
  - a **kernel choice** changes which story happens: which turning points,
    routes or endings stay open;
  - a **satellite choice** changes how this story is told: what later lines,
    beats or callbacks the player meets, and who the protagonist shows
    themselves to be.
- For each option, write the state it sets or changes, in the state model's
  names, and the later unit where that state is read. Where an option sets
  nothing, say what the scene itself does with it.
- Keep kernel choices few, deliberate and named in the design brief. Spend
  them where the player will most want to know what the other path held.
- Let most choices be satellites that write state the later text reads back.
  This is how the story re-converges and still remembers.
- When a kernel event has to land, narrow the options for that beat to
  satellite choices, say so in the unit brief, and open them again
  afterwards.
- In the design brief, state the intended balance of kernel and satellite
  choices for this piece, and why it suits the pitch.

## Grounding

- [[concepts/kernels-and-satellites]]
  - [T] Kernels make a story recognisably itself; satellites change the
    telling and can be swapped without changing the story's identity
    ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3,
    after Chatman).
  - [T] A work that lets the player choose kernels but not satellites is
    nonlinear story; a work moves toward a game when satellites respond to
    accumulated state (Aarseth 2012, p. 4).
  - [T] High-agency games briefly constrict events so authored narration
    lands, then hand control back (Aarseth 2012, p. 4).
- [[concepts/meaningful-choice]]
  - [E] Choices offering visibly different paths drew more felt agency;
    "two means to the same end" drew less
    ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], p. 10,
    exploratory).
  - [P] Real forks should be few and clearly intended; establishing and
    flavour choices carry most of a piece
    ([[sources/choice-of-games-design-articles|Hill 2017a]]).
  - [S, our synthesis] The camps disagree on the *ratio* of expressive to
    consequential choices; the vault's recommendation is to declare the ratio
    per project, which is the last line of the change.
- [[concepts/choice-idioms-small-scale]]: [P] know each choice's job before
  writing it; Choice of Games' choice functions map onto the kernel/satellite
  split (our mapping, [S]).
- [[concepts/branching-structure]]: [P] delayed branching: choices write
  state now, the story diverges later when it is read
  ([[sources/choice-of-games-design-articles|Fabulich 2011a]]).
- [[sources/inkle-ingold-choice-and-ink]]: [P] scenes with one way in and one
  way out, the variation living inside (Ingold, via Gross 2021).

## Prediction

**Dependency.** The per-authored-choice score owed from G1 (re-walk, $0)
should exist first. Without it, read the choice ledger only.

- **Choice ledger (primary, G2):** share of authored choices whose state
  delta is non-empty *and* read by a later unit rises against the previous
  version.
- **Exhaustive explorer:** the number of distinct kernel sequences
  (turning-point and ending sequences) reachable is at least the number the
  brief's kernel choices imply. Kernel choices that change no reachable
  turning point or ending are counted as unhonoured.
- **Random walker:** ending distribution spreads (less mass on one
  careless ending), read against the brief's "what earns each ending".
- **Stop-rule instruments:** false-choice rate (per authored choice) down;
  per-choice rubric up at G3. No regression on house quit depth.

**Failure:** false-choice rate inside the noise floor; or unhonoured kernel
choices no fewer than before; or house quit depth regressing beyond the
floor.

## Risks

- **Labels without effect.** The designer may mark choices "kernel" that the
  pen writes as converging. The explorer check above catches it; it is the
  main reason to apply this fold after f001 (the map gives kernels somewhere
  to go).
- **State inflation.** Every satellite writing state compounds f002's walk
  cost. Report variable counts and walk truncation.
- **Too many kernels.** Pushing toward forks multiplies content and token
  spend (G1 already needed 128K for one pitch). The "few and deliberate"
  line is the guard; watch knots per game.
- **Interaction with f004.** If f004 is applied first, acknowledgement could
  stand in for declared satellites and blur this fold's signal. Apply f003
  first.
- **Wall check.** "Kernel" and "satellite" are Aarseth's and Chatman's
  names, used as concepts. The change carries no detector definition and no
  rubric criterion.

## Outcome

