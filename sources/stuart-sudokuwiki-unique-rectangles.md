---
title: "Stuart (SudokuWiki) and HoDoKu: uniqueness techniques in sudoku"
type: source
status: draft
domains: [mechanics, systems]
feeds: [handbook]
evidence: practitioner
tags: [sudoku, uniqueness, unique-rectangle, bug, setters-promise, meta-rule, logic-puzzles]
sources: []
citation: "Stuart, A. (n.d.). Unique rectangles. SudokuWiki.org. https://www.sudokuwiki.org/Print_Unique_Rectangles ; Hobiger, B. (n.d.). Uniqueness: Unique rectangles. HoDoKu documentation. https://hodoku.sourceforge.net/en/tech_ur.php"
url: https://www.sudokuwiki.org/Print_Unique_Rectangles
raw_artifact: raw/web/stuart-sudokuwiki-unique-rectangles.md
license: "Not stated (site copyright). Concepts only."
created: 2026-10-27
updated: 2026-10-27
---

# Uniqueness techniques: solving from the setter's promise

**Read:** both technique pages, in full. Web pages without page numbers (n.p.).

## Summary

Published sudokus promise one solution. Solvers turn that promise into a
technique. If four cells could only hold the same two digits in a rectangle,
the digits could swap and the puzzle would have two solutions; since it has
one, at least one of those cells must hold something else, and candidates can
be struck. The technique uses no rule of sudoku, only the setter's promise. It
is controversial for exactly that reason, and it fails on puzzles whose source
does not keep the promise.

## Key claims

1. [P] Unique-rectangle eliminations rely on published sudokus having only one
   solution (Stuart, n.p.).
2. [P] The technique fails if the puzzle's source does not guarantee uniqueness
   (Stuart, n.p.).
3. [P] Uniqueness is not part of the basic rule; whether to use these techniques
   has been argued over heatedly, and is left to taste (HoDoKu, n.p.).
4. [P] Nearly every published sudoku has one solution, so solvers treat
   multi-solution puzzles as invalid; solving software can check and warn
   (HoDoKu, n.p.).
5. [P] A related parity argument (BUG) also assumes a unique solution (HoDoKu,
   n.p.).

## Methods and limits

- Technique documentation by expert solvers and tool-makers, not research.
  It shows that solvers do reason from the promise; it does not show how many.

## What this gives the Game Author

- **A stated promise becomes a tool.** Once players trust a guarantee (one
  answer, no guessing, nothing random), they reason from it. Decide which
  promises you make, state them, and keep them absolutely; one broken promise
  makes every technique built on it unsafe.
- **Promises can be content.** A late technique that only works because of the
  promise is a rung of mastery in its own right.

## Feeds

- [[concepts/the-makers-contract]] (main)
- [[concepts/meta-prediction]] (level 3 in puzzles)
