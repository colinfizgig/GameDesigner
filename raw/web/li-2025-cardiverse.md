---
title: "Cardiverse: Harnessing LLMs for Novel Card Game Prototyping"
type: web-pointer
authors: [Danrui Li, Sen Zhang, Sam S. Sohn, Kaidong Hu, Muhammad Usman, Mubbasir Kapadia]
year: 2025
venue: "EMNLP 2025 (per arXiv comments). arXiv:2502.07128 (v1 10 Feb 2025; v2 9 Sep 2025)."
url: https://arxiv.org/abs/2502.07128
accessed: 2026-10-08
license: CC BY-NC-ND 4.0
---

# Pointer: Cardiverse (Li et al., 2025)

Pointer note only. Page numbers refer to the arXiv v2 PDF (37 pp). NC-ND licence: concepts only, no derivatives.

## Our notes
- Three parts: (1) a graph of mechanics extracted from a card-game database, clustered, used to swap one mechanic for a sibling to make novel variants; (2) LLM code generation validated by *gameplay records* (logs of simulated play checked back against the description); (3) gameplay AI as an ensemble of LLM-written heuristic functions tuned by self-play (pp. 1-2, 5).
- Novelty measured by quantile max-embedding-similarity to the database and *within* the generated set (p. 8, Table 1).
- Key for us: plain repeated sampling with a fixed prompt ("Vanilla") gave the highest self-similarity among its own variants (upper-quartile ~0.95 vs ~0.90 for theirs). Repeated sampling self-repeats; structure-directed variation reduces it (p. 8).
- PromptBreeder-style "be more creative" meta-prompts did not differ significantly from Vanilla on distance-to-database (p. 8).
- Play-record consistency (LLM judge reads a simulated play log vs the rules) used as a check that code matches the design (pp. 8-9).
- Limitations: small controlled variants only; weaker models struggle to make code match descriptions; they suggest the mechanics graph could be applied to story beats for branching narrative (p. 11).
