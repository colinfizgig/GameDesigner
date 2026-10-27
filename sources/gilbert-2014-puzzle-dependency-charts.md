---
title: "Gilbert (2014): Puzzle Dependency Charts"
type: source
status: draft
domains: [structure, process, mechanics]
evidence: practitioner
tags: [puzzle-dependency-chart, adventure-games, lucasarts, monkey-island, bottleneck, non-linearity, backward-design]
sources: []
citation: "Gilbert, R. (2014, August 10). Puzzle dependency charts. Grumpy Gamer. https://grumpygamer.com/puzzle_dependency_charts"
url: https://grumpygamer.com/puzzle_dependency_charts
raw_artifact: raw/web/gilbert-2014-puzzle-dependency-charts.md
license: Not stated (author's blog; concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# Gilbert (2014): Puzzle Dependency Charts

**Citation.** Gilbert, R. (2014). *Puzzle dependency charts.* Grumpy Gamer
blog.

> [!note] Locators
> Blog post, no page numbers; claims are cited to the post.

## Summary

Ron Gilbert, co-creator of Maniac Mansion and Monkey Island, describes the tool
he calls the only way he knows to design an adventure game: a graph of every
puzzle and puzzle step, each linked to what it needs. He explains how to build
one (backwards from the end of each chain), how to read its shape (long and
thin = linear, wide = open), the rhythm he aims for (spread, then narrow to a
bottleneck, then spread again), and why Maniac Mansion, made without one,
suffered dead ends and uneven flow.

## Key claims

1. **A chart of needs, not of play order.** Each node is a puzzle or step,
   linked to the steps it depends on; it is not a flowchart, and leaves out
   story beats unless they gate a puzzle. [P]
2. **Design backwards.** Start from the end of a chain ("get into the
   basement") and ask what it needs, rather than hiding a key and finding it a
   use later. [P]
3. **Parallel needs are visible.** One door needing both a key and oiled
   hinges shows two puzzles the player can work at once. [P]
4. **Shape tells linearity.** A linear game draws long and narrow; an open one
   wide; the chart shows where a game is too linear or too cluttered with
   choice. [P]
5. **Breathe out, breathe in.** A good chart spreads (one solve opens two or
   three) and then narrows to a single solve that opens the next spread. [P]
6. **Acts end in bottlenecks.** A bottleneck gives a sense of completion, lets
   the player put away what they learned, and clears the inventory. [P]
7. **Charts prevent dead ends.** Maniac Mansion, made without charts, had dead
   ends, bottlenecks and uneven flow that Gilbert attributes to their absence;
   the tool matured on Monkey Island. [P] (retrospective testimony)
8. **Linearity is the enemy.** Gilbert states that nothing is worse than a
   linear adventure game. [P] (opinion)

## Methods and limits

One veteran's working method, written decades after the fact; adventure-game
inventory puzzles, single player, no time pressure. It says little about what
makes an individual puzzle good: it is a tool for structure. Gilbert credits
David Fox and Noah Falstein with shaping the method.

## What this gives the Game Author

- **Draw the dependency graph before building puzzles**, and keep it current.
- **Work from the goal back to its needs.**
- **Shape the graph to breathe**: widen after each gate so the player always
  has two or three live problems, then gather them to a clear act-ending solve.
- **Let a bottleneck close a chapter**: the player should feel done, and leave
  behind what no longer matters.
- **Read the chart for dead ends**: every state the player can reach must
  still lead to the goal.

## Instrument implications

(Kept separate from the guidance above.)
- Width profile: number of open (solvable now) puzzles at each step of a
  playthrough; flag stretches of width 1 that are not act-ending bottlenecks.
- Dead-end check: from every reachable state, is the goal still reachable?
- Unused-key check: items or knowledge that no node consumes.

## Feeds

[[concepts/puzzle-dependency-charts]] (primary) ·
[[concepts/gating-and-lock-and-key]] · [[concepts/critical-path]] ·
[[frameworks/nicholson-escape-room-structures]] · [[lit/gilbert-ron]]
