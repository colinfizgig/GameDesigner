---
title: "WHAT-IF: Exploring Branching Narratives by Meta-Prompting Large Language Models"
type: web-pointer
authors: [Runsheng "Anson" Huang, Lara J. Martin, Chris Callison-Burch]
year: 2025
venue: "Wordplay: When Language Meets Games Workshop @ EMNLP 2025 (per arXiv comments). arXiv:2412.10582 (v1 13 Dec 2024 … v3 20 Oct 2025)."
url: https://arxiv.org/abs/2412.10582
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: WHAT-IF (Huang, Martin & Callison-Burch, 2025)

Pointer note only. Page numbers refer to the arXiv v3 PDF (21 pp incl. appendices).

## Our notes
- Turns a linear story into branching IF: branches at the protagonist's key decisions by giving them a new sub-goal; GPT-4 throughout (pp. 1, 3).
- Pipeline: initialise plot tree → extract key events → generate *meta-prompts* (the model writes its own story-specific guiding questions) → branch and merge into an external graph → narrate (p. 3).
- Uses three-act structure: extract Inciting Incident, Crisis, Climax, and require alternates to pass through structural equivalents (p. 4).
- Observed failure without structure: alternate storylines either drift too far from the source or sink into detail and stall; the plain prompt hyper-focuses on the changed decision so the rest becomes tiny steps of one plan (pp. 4, 6).
- External graph keeps track of the story for later prompts (state held outside the model) (p. 1).
- Evaluation is a qualitative case comparison, no user study. Limits named: time (about a minute per branch, so whole tree pre-generated) and cost (p. 7).
