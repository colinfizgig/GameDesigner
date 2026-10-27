---
title: "SceneCraft: An LLM Agent for Synthesizing 3D Scenes as Blender Code"
author: Ziniu Hu, Ahmet Iscen, Aashi Jain, Thomas Kipf, Yisong Yue, David A. Ross, Cordelia Schmid, Alireza Fathi
year: 2024
venue: Proceedings of the 41st International Conference on Machine Learning (ICML 2024), PMLR 235, 19252-19282; arXiv:2403.01248
url: https://proceedings.mlr.press/v235/hu24g.html
arxiv: https://arxiv.org/abs/2403.01248
accessed: 2026-10-26
license: CC BY 4.0 (arXiv listing)
kind: academic paper (system plus evaluation)
---

# Pointer: Hu et al. (2024), SceneCraft

Pointer note only. Read the arXiv HTML version, sections 1-3 and the appendix code
listing. Locators are section and table numbers. No source text copied here.

## Our notes

- Goal: turn a text description into a Blender Python script that builds and renders a
  scene of up to about 100 assets.
- Pipeline (Sec. 2): an LLM lists assets, CLIP retrieves them (2.1); an LLM planner builds a
  **scene graph** of relations between assets (alignment, proximity, symmetry,
  parallelism, on-top-of and so on) (2.2); an LLM coder writes a scoring function per
  relation (each returns 0 to 1) and the layout is found by maximising the summed scores
  (2.3); Blender renders it.
- **Inner loop** (2.3): a vision-language model (GPT-4V) looks at the render beside the
  description, names constraints that are missing or unmet, and edits the script and the
  scoring functions (its worked example: a "parallel" check that compared position but
  not orientation was fixed to compare both). The stated reason for the loop: the agent
  often does not get the layout right first time.
- **Outer loop** (2.4): fixes that recur across many scenes are merged into a reusable
  function library, so the agent improves without fine-tuning.
- The critic sees **one rendered image**; multiple viewpoints are not described; camera
  placement is not discussed in Sec. 1-2.
- Results (Sec. 3.1, Table 1; 20 held-out synthetic queries): BlenderGPT CLIP 24.7,
  constraint score 5.6; SceneCraft 69.8 and 88.9. Ablation rows appear cumulative:
  without the library 48.3 / 64.5; without the inner visual loop too, 32.8 / 26.1;
  without the relation graph too, 19.4 / 3.2.
- Human ratings (Table 2; 22 raters, 10 pairs): SceneCraft preferred over BlenderGPT on
  text fidelity (77% vs 13%), composition (84% vs 11%) and aesthetics (75% vs 15%).
- Sintel reconstruction (Sec. 3.2): better layout similarity and video FVD, but worse
  on one CLIP-based metric.
- Limits: small benchmark (40 queries, half used to build the library); scoring
  functions for evaluation written by annotators; baseline adapted by the authors; no
  limitations section; no iteration counts stated.
