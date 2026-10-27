---
title: "ScriptDoctor: Automatic Generation of PuzzleScript Games via Large Language Models and Tree Search"
type: web-pointer
authors: [Sam Earle, Ahmed Khalifa, Muhammad Umair Nasir, Zehua Jiang, Graham Todd, Andrzej Banburski-Fahey, Julian Togelius]
year: 2025
venue: "IEEE Conference on Games 2025 (short paper), per arXiv comments. arXiv:2506.06524 (v1 6 Jun 2025)."
url: https://arxiv.org/abs/2506.06524
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: ScriptDoctor (Earle et al., 2025)

Pointer note only. Page numbers refer to the 5-page arXiv v1 PDF.

## Our notes
- LLM writes whole PuzzleScript games (sprites, rules, levels); loop feeds back compiler errors/warnings and a breadth-first-search solver's results (solvable? nodes expanded, solution length); up to 10 attempts (p. 2).
- Output parsed and repaired against a context-free grammar where possible; prompt augmented with docs, human-authored example games and a "brainstorming" agent's design ideas (p. 2).
- Table I (GPT-4o, 20 trials): without few-shot examples, 30% compile and 0% have any solvable level; with few-shot + CoT, 80% compile, 55% have at least one solvable level, only 5% have all levels solvable (p. 3).
- Few-shot human games help a lot, with diminishing returns past about 30K tokens of examples (pp. 3-4).
- Reasoning models (o1, o3-mini) did better than non-reasoning ones (p. 4).
- Mirrors our compile-repair loop almost exactly, one layer further: the solver is their "walker". Their numbers show the same compile ≫ playable gap as G1.
