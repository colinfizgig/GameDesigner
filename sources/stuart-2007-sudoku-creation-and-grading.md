---
title: "Stuart (2007/2023): Sudoku creation and grading"
type: source
status: draft
domains: [mechanics, structure, evaluation]
evidence: practitioner
tags: [sudoku, logic-puzzles, technique-ladder, grading, difficulty, uniqueness, no-guessing, bottleneck, difficulty-creep]
sources: []
citation: "Stuart, A. C. (2007, updated 2012, 2023). Sudoku creation and grading [Essay]. SudokuWiki.org. https://www.sudokuwiki.org/Sudoku_Creation_and_Grading.pdf"
url: https://www.sudokuwiki.org/Sudoku_Creation_and_Grading.pdf
raw_artifact: raw/web/stuart-2007-sudoku-creation-and-grading.md
license: Copyright A. Stuart; personal use only
created: 2026-10-27
updated: 2026-10-27
---

# Stuart (2007/2023): how a setter grades sudoku

**Read:** full text of the essay (the paper's own page numbers, 1–10). The
companion page *Strategy Families* (SudokuWiki, 2008, revised 2025) was read
through a fetch-and-summarise tool.

## Summary

Andrew Stuart, who runs SudokuWiki and supplies puzzles to publishers,
explains how he makes and grades sudoku by machine. A good puzzle has one
solution, needs no guessing, plays to its grade for most of the solve, and has
the minimum clues. Clue count is kept around 27 whatever the grade, so
difficulty does not come from how much is given. It comes from two things: how
many openings the solver has at each stage (bottlenecks make a puzzle harder)
and which strategies are needed to find them. Strategies are ranked by how hard
they are to spot, how often they are needed and how much they eliminate, and a
weighted tally over the solve route gives the score. Grades are calibrated
against solvers' reported times. Over the years, puzzles have got harder as new
strategies were discovered and regular solvers came to expect more.

## Key claims

1. [P] Standards for a good puzzle: one solution; no guessing; correct grade;
   plays to its grade through most of the solve; minimal clues (pp. 1–2).
2. [P] A puzzle that is trivial apart from one very hard bottleneck is
   rejected: it could score high but would not satisfy (p. 2; p. 5).
3. [P] Difficulty is not clue count: clues average about 27 across all grades,
   and even 17-clue puzzles span the full range (p. 2).
4. [P] Difficulty = how few openings there are at each stage plus which
   strategy is needed to find one; strategies are weighted by difficulty of
   spotting, frequency and power (p. 4).
5. [P] Grades are defined by the hardest kind of reasoning needed: the easiest
   needs no notes, the next only singles, the next pairs and triples, the
   higher ones more advanced patterns (p. 5).
6. [P] Strategies have a rough order of complexity, though the order between
   any two is subjective and two strategies can often do the same job (p. 6).
7. [E] (informal, practitioner data) Solver times from a daily competition
   (2,000–3,000 per puzzle) separate the grades; about 10% of solvers struggle
   with the easiest and 10% find the hardest easy (pp. 7–8).
8. [P] Difficulty creep: puzzles grew harder as solvers and setters found new
   strategies and regulars expected more challenge (p. 10).
9. [P] Later strategies generalise earlier ones: in the chaining family, earlier
   strategies become special cases of a more general theory (Strategy
   Families page).
10. [P] Guessing is excluded from grading; puzzles reported as mis-graded have
    often been solved by hunch, skipping logic (p. 7).

## Methods and limits

- One setter's commercial practice, described without the algorithm; the
  weights are admittedly partly subjective (p. 4).
- The solver-time data are self-reported time bands from competition entrants,
  a self-selected group.
- Sudoku only; the essay does not discuss why solvers enjoy the ladder, only
  how it is measured.

## What this gives the Game Author

- Difficulty is which technique a stretch demands, not how big it is.
- Keep the demand even through a stretch: no long easy run ending in a single
  wall.
- Rank techniques by how hard they are to see, not only how powerful they are.
- Expect the audience's ladder to grow: regulars outgrow the rungs, and new
  techniques open new rungs.
- Guarantee a logical path, so that a solver who is stuck knows a technique
  exists rather than a coin flip.

## Feeds

- [[concepts/rule-ladders]] (primary)
- [[concepts/learning-progress]], [[concepts/competence-and-mastery]],
  [[concepts/puzzle-design]]
