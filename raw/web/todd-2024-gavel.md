---
title: "GAVEL: Generating Games Via Evolution and Language Models"
type: web-pointer
authors: [Graham Todd, Alexander Padula, Matthew Stephenson, Éric Piette, Dennis J.N.J. Soemers, Julian Togelius]
year: 2024
venue: "arXiv:2407.09388 (cs.AI; v1 12 Jul 2024, v2 3 Dec 2024). No venue stated on the abstract page; not checked further."
url: https://arxiv.org/abs/2407.09388
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: GAVEL (Todd et al., 2024)

Pointer note only. Page numbers refer to the arXiv v2 PDF (21 pp).

## Our notes
- Board-game generation in the Ludii game description language (1000+ encoded games). A code LLM trained with fill-in-the-middle acts as the mutation operator inside MAP-Elites (quality-diversity search) (pp. 1-2, 5).
- Evaluation cascade (p. 6): not compilable → −3; not playable → −2; random-play filter on balance and agency (fewer than half of states with >1 legal move fails) → −1; otherwise MCTS playouts score balance, decisiveness, completion, agency, coverage, plus strategic depth (MCTS vs random), combined by a **harmonic mean** so that one failing metric drags the whole score down, with a 0.01 floor.
- Novelty measured by Ludii's semantic "concepts" mapped to archive cells, i.e. behavioural characteristics, not text similarity (p. 5).
- One run: 185 novel variations in 500 generations, 130 playable and above the minimum; 62 in cells no Ludii game occupies, 29 of those above the minimum (p. 7).
- Experts playtested promising outputs; metrics alone are "far from sufficient" for interestingness, the authors say (p. 9).
- Named failure: generated rules that are never used in play (e.g. dice added to equipment but no rule uses them) (p. 9). This is the board-game twin of the ink "declared VAR never read".
- Studio already uses: agency metric, harmonic mean (spec E2).
