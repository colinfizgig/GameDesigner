---
title: Puzzle dependency charts
type: concept
status: draft
domains: [structure, process]
feeds: [handbook, instruments]
evidence: practitioner
tags: [puzzle-dependency-chart, dependency-graph, bottleneck, width, backward-design, dead-ends, adventure-games, meta-puzzle]
sources: ["[[sources/gilbert-2014-puzzle-dependency-charts]]", "[[sources/baumer-2015-monkey-island-2-puzzle-dependencies]]", "[[sources/nicholson-2015-peeking-behind-the-locked-door]]", "[[sources/level-design-book]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Puzzle dependency charts

## Definition

A graph of every puzzle and puzzle step in a game, in which each node is linked
to the steps it needs. It records **what must come before what**, not the
order the player happens to play in, so it shows at a glance which problems
are open at any moment, where play narrows to a single bottleneck, and where a
player could get stuck for good. Escape-room puzzle maps and meta-puzzle
pyramids are the same object drawn for physical rooms.

## Origin

Lucasfilm Games in the late 1980s: Ron Gilbert dates it to around Indiana
Jones and the Last Crusade, shaped with David Fox and Noah Falstein, and mature
on Monkey Island
([[sources/gilbert-2014-puzzle-dependency-charts|Gilbert 2014]]). Bäumer
reverse-engineers one from Monkey Island 2
([[sources/baumer-2015-monkey-island-2-puzzle-dependencies|Bäumer 2015]]).

## Claims

- [P] The chart lists needs, not play order; it is not a flowchart, and omits
  story beats unless they gate a puzzle
  ([[sources/gilbert-2014-puzzle-dependency-charts|Gilbert 2014]]).
- [P] Build it backwards from the end of each chain: start from the goal and
  ask what it needs (Gilbert 2014).
- [P] Parallel needs appear as sibling branches (a door that needs both a key
  and oiled hinges), showing work the player can do at once (Gilbert 2014).
- [P] Shape reads linearity: long and narrow is linear, wide is open; a good
  chart spreads after each solve, then gathers to a bottleneck that opens the
  next spread (Gilbert 2014).
- [P] Act-ending bottlenecks give completion, let the player set knowledge
  aside, and clear the inventory (Gilbert 2014).
- [P] Designing without a chart risks dead ends and uneven flow (Gilbert on
  Maniac Mansion; Gilbert 2014).
- [P] A shipped example: four parallel chains of similar size, a constrained
  easy opening, deliberate cross-links, and a mix of puzzle kinds
  ([[sources/baumer-2015-monkey-island-2-puzzle-dependencies|Bäumer 2015]]).
- [E] [P] Escape rooms use the same shapes: sequences, parallel paths into a
  meta-puzzle, open spreads, pyramids; real rooms' maps are tangled graphs
  with several starting points
  ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
  pp. 16–18). See [[frameworks/nicholson-escape-room-structures]].
- [P] The chart is a partner to lock-and-key ordering: show the lock before the
  key ([[sources/level-design-book|Level Design Book]], Gates). See
  [[concepts/gating-and-lock-and-key]].

> [!contradiction] Is a narrow chart a fault?
> Gilbert treats linearity as the worst failing of an adventure
> ([[sources/gilbert-2014-puzzle-dependency-charts|Gilbert 2014]]);
> Nicholson reports that sequential rooms are the second most common form and
> suit small spaces and whole-team tasks, while open spreads make a rising
> difficulty hard to build
> ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
> p. 17). Width buys freedom and costs control of difficulty.

> [!question] Charts for systemic solutions
> A dependency chart assumes each step has a known prerequisite. When a hole
> can be solved by systems in ways the designer did not list
> ([[concepts/multiple-solutions-and-systemic-design]]), the chart shows only
> the authored routes. A solver that searches the real rules can draw the
> rest; the chart then becomes a check of intent against the solver's graph.

## Related

[[concepts/gating-and-lock-and-key]] · [[concepts/critical-path]] ·
[[frameworks/nicholson-escape-room-structures]] ·
[[concepts/ability-and-knowledge-gates]] · [[concepts/branching-structure]] ·
[[concepts/state-tracking]] · [[lit/gilbert-ron]]

## Use

### Author side

- Draw the dependency graph of every hole or room before building it, and keep
  it current as the design changes.
- Start each chain from its goal and work back to what it needs.
- Shape the graph to breathe: after each solve, open two or three live
  problems; gather them to a clear solve that closes the chapter.
- Keep parallel chains of similar weight and link them only on purpose.
- Open each section with a small, closed stretch that teaches before it widens.
- Read the finished graph for dead ends: from every state the player can reach,
  the goal must still be reachable.

### Instrument side

- Width profile: number of solvable-now puzzles at each step of a trace; flag
  long stretches of width one that are not chapter ends.
- Dead-end search: from each reachable state, is the goal reachable?
- Orphans: keys, items or ideas that no node consumes; nodes no key opens.
- Chain balance: steps per parallel chain.
- Compare the authored chart with the graph a solver or bot actually finds.
