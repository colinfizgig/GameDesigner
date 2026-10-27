---
title: "Holodeck: Language Guided Generation of 3D Embodied AI Environments"
author: Yue Yang, Fan-Yun Sun, Luca Weihs, Eli VanderBilt, Alvaro Herrasti, Winson Han, Jiajun Wu, Nick Haber, Ranjay Krishna, Lingjie Liu, Chris Callison-Burch, Mark Yatskar, Aniruddha Kembhavi, Christopher Clark
year: 2024
venue: IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2024); arXiv:2312.09067 (v2, 22 Apr 2024)
url: https://arxiv.org/abs/2312.09067
accessed: 2026-10-26
license: arXiv non-exclusive distribution licence 1.0
kind: academic paper (system plus human evaluation)
---

# Pointer: Yang et al. (2024), Holodeck

Pointer note only. Read the arXiv HTML version (Sec. 1-6 and Appendix A, D). Locators are
section and table numbers. No source text copied here.

## Our notes

- Goal: generate a full 3D interior (in AI2-THOR) from a prompt, for training embodied
  agents. GPT-4 supplies common sense; objects come from Objaverse.
- Modules (Sec. 3, App. A): floor and walls (rooms as rectangles, materials matched by
  CLIP); doors and windows; object selection (CLIP visual + SBERT text similarity + a size
  penalty); **constraint-based layout**.
- Layout: the LLM does **not** output coordinates. It outputs spatial relations in five
  families (global: edge, middle; distance: near, far; position: in front of, beside,
  above, on top of; alignment: centre-aligned; rotation: face to), plus an anchor
  object. A solver places objects: a grid depth-first search (default, 30 s budget, keeps
  the layout satisfying most constraints) or a MILP (App. A.5).
- Hard constraints (no collision, inside the room) are never broken: an object that
  cannot be placed is **dropped**. Soft constraints may be violated (App. A.5).
- Ablation (Sec. 4.3, Table 1; human mean reciprocal rank): constraints 0.706, edge-only
  0.645, random 0.369, **LLM absolute coordinates 0.364**: direct coordinates were no
  better than random, because of out-of-bounds and collision errors.
- Human study (Sec. 4; 680 graduate students): vs ProcTHOR on four residential types,
  Holodeck preferred for asset choice 59.8%, layout coherence 56.9%, overall 64.4%;
  on 52 diverse scene types, better on 28. Raters judged **top-down images and 360-degree
  videos**.
- **No visual check inside generation**: the loop is text plus solver. GPT-4V is used
  only offline to annotate assets (App. A.6); CLIP for retrieval.
- Limits: complex layouts (restaurants), missing assets, cultural bias from LLM and assets
  (App. D); about $0.20 and 3 minutes per room.
- One quote kept: "instead of letting LLM directly operate on numerical values, we
  propose a novel constraint-based approach" (Sec. 3).
