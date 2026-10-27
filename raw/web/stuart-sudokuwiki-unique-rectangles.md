---
title: "Unique Rectangles (SudokuWiki) and Uniqueness techniques (HoDoKu)"
author: Andrew Stuart (SudokuWiki); HoDoKu documentation (Bernhard Hobiger)
year: n.d. (pages live 2026)
url: https://www.sudokuwiki.org/Print_Unique_Rectangles
items:
  - title: "HoDoKu, Uniqueness: Unique Rectangles"
    url: https://hodoku.sourceforge.net/en/tech_ur.php
accessed: 2026-10-27
license: not stated (site copyright). Concepts only.
kind: practitioner (puzzle-solving technique documentation)
---

# Pointer: uniqueness techniques in sudoku

Pointer note only.

## Our notes
- Unique rectangles: four cells in two rows, two columns and two boxes that could hold only the same two candidates would allow the two digits to swap, giving two solutions. Because the puzzle is promised to have one solution, at least one corner must hold something else, so candidates can be eliminated. SudokuWiki describes several types and credits the original idea to a solver called MadOverLord.
- SudokuWiki states that the technique relies on published sudokus having only one solution, and warns it fails if the source does not guarantee this.
- HoDoKu: uniqueness is not part of the basic rule (each row, column and box holds 1 to 9); whether to use these techniques has been argued over heatedly (pointing to Sudopedia's "uniqueness controversy"); the program lets users switch them off, and checks puzzles for multiple solutions.
- The related BUG (binary universal grave) argument also assumes a unique solution (search summary, CWI notes and arXiv "Unicity concepts for Sudoku", not opened).
