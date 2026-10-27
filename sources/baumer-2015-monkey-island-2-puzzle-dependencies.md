---
title: "Bäumer (2015): Analyzing Monkey Island 2 puzzle dependencies and balancing"
type: source
status: draft
domains: [structure, mechanics, evaluation]
evidence: practitioner
tags: [puzzle-dependency-chart, monkey-island-2, adventure-games, parallel-chains, balancing, puzzle-types]
sources: []
citation: "Bäumer, M. (2015, March 2). Designing puzzles for adventure games: Analyzing Monkey Island 2 puzzle dependencies and balancing. Game Developer. https://www.gamedeveloper.com/design/designing-puzzles-for-adventure-games-analyzing-monkey-island-2-puzzle-dependencies-and-balancing"
url: https://www.gamedeveloper.com/design/designing-puzzles-for-adventure-games-analyzing-monkey-island-2-puzzle-dependencies-and-balancing
raw_artifact: raw/web/baumer-2015-monkey-island-2-puzzle-dependencies.md
license: Game Developer (Informa); all rights reserved (concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# Bäumer (2015): Monkey Island 2 puzzle dependencies

**Citation.** Bäumer, M. (2015). *Designing puzzles for adventure games:
Analyzing Monkey Island 2 puzzle dependencies and balancing.* Game Developer
blog.

> [!note] Locators
> Blog article, no page numbers.

## Summary

A designer reverse-engineers Part 2 of Monkey Island 2 into a puzzle dependency
chart using Gilbert's method, colours each node by puzzle kind, and counts
items, rooms and characters per chain. It is the vault's one worked example of
reading a shipped game through the chart: four parallel chains, a gentle
constrained opening, deliberate cross-links, and roughly balanced chain sizes.

## Key claims

1. **Four puzzle kinds.** Collecting items, combining items, using items on
   characters, and interacting with the environment or characters; Part 2 mixes
   them and interleaves combination with exploration and dialogue. [P]
2. **Constrained opening.** The part opens with an easy, closed situation (a
   jail escape) before the parallel chains begin. [P]
3. **Parallel chains with deliberate links.** Four map-piece chains can be
   worked at the same time; a few small dependencies tie them together on
   purpose; in one chain two independent actions converge on a later step. [P]
4. **Balanced chain sizes.** Each chain needs about 9–10 items; the part as a
   whole has about 40 items and 46 new rooms, 30 open from the start. [P]
   (counts; the article's character counts disagree with themselves)
5. **Numbers are references, not rules.** The author offers the counts as
   reference points, since story, setting and difficulty also shape them. [P]

## Methods and limits

One person's reconstruction of one section of one game, without developer
confirmation. Counting items is a proxy for difficulty, not a measure of it.

## What this gives the Game Author

- **Open each section in a small closed space** that teaches before it widens.
- **Run several chains in parallel and link them sparingly and on purpose.**
- **Keep parallel chains of similar weight** so no single route becomes the
  long pole.
- **Vary the kind of thinking** from step to step.

## Instrument implications

(Kept separate from the guidance above.)
- Per-chain counts (steps, items, spaces) from a dependency chart; flag
  chains that differ widely in length.
- Distribution of puzzle kinds along the critical path; flag long runs of one
  kind.

## Feeds

[[concepts/puzzle-dependency-charts]] · [[concepts/puzzle-design]] ·
[[sources/gilbert-2014-puzzle-dependency-charts]] · [[lit/gilbert-ron]]
