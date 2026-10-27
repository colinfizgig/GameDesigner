---
title: "Puzzle Dependency Charts"
author: Ron Gilbert (Grumpy Gamer blog)
year: 2014 (posted 2014-08-10)
url: https://grumpygamer.com/puzzle_dependency_charts
accessed: 2026-10-08
license: Not stated (author's blog). Concepts only; nothing reproduced here.
kind: practitioner blog post
---

# Pointer: Gilbert (2014), Puzzle Dependency Charts

Pointer note only.

## Our notes

- A puzzle dependency chart lists every puzzle and puzzle step in an adventure
  game as a graph: each node links to the steps it needs. It is not a flowchart
  (it records what must precede what, not the order of play). Story beats are
  left out unless they gate a puzzle.
- Gilbert designs backwards from the end of each puzzle chain (start with "the
  player must get into the basement", then decide what that needs).
- Worked example: opening a door needs it unlocked (needs a key) and its hinges
  oiled; the two branches can be worked in parallel.
- Shape reading: a linear game gives a long thin chart; a non-linear one a wide
  chart. Aim for expansion and contraction: one solve opens two or three, which
  narrow to a bottleneck, which opens a new spread.
- Acts end in bottlenecks: gives completion, lets players file knowledge away,
  clears inventory.
- History: the charts arose around Indiana Jones and the Last Crusade (with
  David Fox and Noah Falstein contributing) and matured on Monkey Island;
  Maniac Mansion had none, and Gilbert ties its dead ends and uneven flow to that.
- Tools: use auto-layout graph tools (Graphviz, OmniGraffle) rather than
  hand-placed flowcharts.
- Strong dislike of linear adventure games is stated outright.
