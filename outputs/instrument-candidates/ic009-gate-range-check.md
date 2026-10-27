---
title: Gate range check (does the studio's own filtering narrow the range?)
type: instrument-candidate
status: proposed
grounding: ["[[concepts/expressive-range]]", "[[concepts/homogenisation-and-house-style]]", "[[concepts/generate-and-test]]", "[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/todd-2024-gavel]]", "[[sources/jiang-2026-opengame]]"]
addresses: "D4 and the D5 ledgers act as critics on every unit; a critic can collapse a generator's range, and the spec measures each gate's pass rate but not what passing does to the spread of games"
instrument_page: "[[instruments/structure-and-expressive-range]]"
milestone: G2 onward (once the per-unit loop runs gates)
created: 2026-10-08
updated: 2026-10-08
---

# Gate range check

## The gap

The G2 loop sends every unit through gates and ledgers before banking it. A
gate that rejects dead ends may also, quietly, favour the shapes that pass most
easily (a hub with sticky choices is easy to keep dead-end-free; a Time Cave's
many endings are easy to get wrong). The house style G1 saw in bare output
could be reinforced by the studio's own critics, and nobody would see it
without plotting.

## The proposal

For every pipeline version, and for the d0 baseline on the same pitches:

- Plot the expressive-range axes ([[instruments/structure-and-expressive-range]] §2)
  for **drafts before the gates** and **banked units or games after them**.
- Report, per gate, the share of drafts it sent back **by nearest pattern** and
  by draft length. A gate whose rejection rate differs sharply by pattern is
  shaping range.
- Report **size kept** and **redraft count** per gate (the subtraction check).
- Compare the pipeline's after-gate range with d0's: the thesis is that the
  studio makes *better* games, which should not mean *more alike* ones.

## Grounding

- [E] Of a level generator's two critics, used as filters keeping about 1% of
  output, one collapsed the range and the other preserved it
  ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 6).
- [E] Quality-diversity search found new regions yet left most of the concept
  space unexplored ([[sources/todd-2024-gavel|Todd et al. 2024]], pp. 7–8).
- [T] Templates stabilise structure and fix a shape: project skeletons narrow
  the generation search space ([[sources/jiang-2026-opengame|Jiang et al. 2026]],
  p. 2).
- [T] Watch whether selection narrows range ([[concepts/generate-and-test]]).

## Cost

$0 beyond logging drafts before gating, which the loop must do anyway to
report redraft counts. Plotting needs enough games: meaningful from roughly a
dozen games per arm.

## Noise risk

Small numbers of games per version make range plots anecdotal; report them as
distributions with counts and do not claim a collapse from one version. Range
is descriptive: a narrower range of better games may be the right trade, so
this check informs and never blocks.

## What result would be informative

- **A gate rejecting one pattern far more than others** is a design question for
  the gate (or for the pen's craft in that pattern), and an early warning for
  the house-style claim.
- **Pipeline after-gate range narrower than d0's** on the same pitches would be a
  cost of the studio to set beside its quality gains in the G4 headline.
