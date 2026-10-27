---
title: "Ashwell (2015): Standard Patterns in Choice-Based Games"
type: source
status: draft
domains: [narrative, choice, structure]
evidence: practitioner
tags: [branching, cyoa, structure-patterns, state-tracking, time-cave, branch-and-bottleneck, sorting-hat, loop-and-grow]
sources: []
citation: "Ashwell, S. K. (2015, January 26). Standard patterns in choice-based games. These Heterogenous Tasks. https://heterogenoustasks.wordpress.com/2015/01/26/standard-patterns-in-choice-based-games/"
url: https://heterogenoustasks.wordpress.com/2015/01/26/standard-patterns-in-choice-based-games/
raw_artifact: raw/web/ashwell-2015-standard-patterns.md
license: not stated (concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# Ashwell (2015): Standard Patterns in Choice-Based Games

**Citation.** Ashwell, S. K. (2015, January 26). *Standard patterns in choice-based games*. These Heterogenous Tasks (blog).

> [!note] Locators
> A web essay with no page numbers. Claims cite the pattern's own section heading.

## Summary

A practitioner taxonomy of eight large-scale shapes that choice-based games take, drawn from CYOA books, hypertext, Choice of Games titles and commercial narrative games. Each pattern gets a node diagram, a description of the experience it produces, its authoring cost, how much it relies on state, and examples. The essay's quiet thesis is that the classic exponential "tree" is rare in practice. Most working designs control branching by re-merging (bottlenecks, loops, hubs) or by organising content around geography, and they use tracked state so that choices still matter after paths rejoin. It has become the shared vocabulary of IF structure.

## Key claims

1. **Patterns are descriptive and mixable.** The list is not exhaustive. Real works combine patterns at different scales, and the diagrams are idealised (introduction). [P]
2. **Time cave: breadth over length.** Heavy branching with little re-merging and many endings gives a strong sense of open possibility, but each run is short and most content goes unseen. It suits replay-driven pieces (Time Cave). [P]
3. **Gauntlet: one spine, pruned side-branches.** A linear main thread with branches that end in failure or rejoin quickly. It is cheap to author and guarantees the key content, and it reads as hazardous and constrained (Gauntlet). [P]
4. **Branch and bottleneck needs state.** Paths split and then rejoin at shared events. The rejoin is what makes it affordable, and tracked variables are what stop the rejoin from erasing earlier choices. It tends to express gradual character growth, and needs length to pay off (Branch and Bottleneck). [P]
5. **Quest and open map are organised by space, not time.** Quest uses clusters of tightly linked nodes that converge on a few good endings; open map allows free, reversible travel through a static geography and leans heavily on state (Quest; Open Map). [P]
6. **Sorting hat: branch early, then run long.** Early choices route the player into one of a few largely linear major branches. This trades breadth for depth but means writing several near-complete stories (Sorting Hat). [P]
7. **Floating modules need mass.** With no central plot, encounters are made available by state. This is hard to keep coherent and needs a lot of content before it stops feeling thin or linear. It tends to push the system's mechanics into view (Floating Modules). [P]
8. **Loop and grow: repetition with unlocks.** A central loop recurs, and state opens new options on each pass. It expresses routine and needs a fictional reason for the repetition (Loop and Grow). [P]
9. **State tracking is the general answer to combinatorial explosion.** Across patterns, variables carry consequence forward while structure re-converges (summary across sections). [P]

## Methods and limits

- Practitioner synthesis from the author's reading and play of hypertext and choice-based works. No player data.
- Scope is explicit-choice, node-based works. Parser IF, simulation-driven narrative and storylet engines appear only at the edges (floating modules).
- Experience claims ("feels hazardous", "feels free") are the author's reading, not measured.

## What this gives the Game Author

- **Pick the whole-work shape deliberately, before writing scenes.** Name the dominant pattern in the brief (e.g. branch and bottleneck with a sorting-hat opening), and say why it fits the wanted experience.
- **Match pattern to feeling.** Time cave for possibility and replay; gauntlet for peril and constraint; branch and bottleneck for a character who changes; quest or open map for exploration; loop and grow for routine and slow revelation.
- **Budget the content.** Sorting hat and time cave multiply writing; bottlenecks and loops contain it. Estimate passage counts per pattern before committing.
- **Plan the state that survives each merge.** For every bottleneck, list which variables carry forward and where they will be read again.
- **Give loops a reason.** If the structure repeats, the fiction must explain the repetition.
- In ink: knots and gathers make bottlenecks cheap; read counts and LISTs carry state across merges (see [[sources/inkle-ingold-choice-and-ink]]).

## Instrument implications

(Kept separate from the guidance above.)
- **Structure recovery:** extract the passage graph from an ink file and classify it against the eight patterns (branching factor, re-merge rate, number of endings, cycles). Compare the declared pattern with the built one.
- **Merge-erasure check:** at each bottleneck, count variables set before the merge that are read after it. Zero reads suggests choices that do not survive the merge.
- **Coverage per run:** fraction of authored passages a single playthrough sees; high for gauntlet, low for time cave.

## Feeds

- [[frameworks/ashwell-choice-patterns]] (primary)
- [[concepts/branching-structure]]
- [[concepts/storylets-and-qbn]] (floating modules)
- [[concepts/meaningful-choice]], [[concepts/false-choice]]
- [[lit/ashwell-sam-kabo]]
