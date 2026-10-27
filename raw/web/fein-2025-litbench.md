---
title: "LitBench: A Benchmark and Dataset for Reliable Evaluation of Creative Writing"
type: web-pointer
authors: [Daniel Fein, Sebastian Russo, Violet Xiang, Kabir Jolly, Rafael Rafailov, Nick Haber]
year: 2025
venue: "arXiv:2507.00769 (cs.CL; v1 1 Jul 2025). Venue not confirmed (search results showed an ACL Anthology listing, not opened)."
url: https://arxiv.org/abs/2507.00769
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: LitBench (Fein et al., 2025)

Pointer note only. Page numbers refer to the arXiv v1 PDF.

## Our notes
- 2,480 debiased human-labelled story pairs (test) + 43,827 pairs (train) from r/WritingPrompts upvotes (pp. 1-2).
- Debiasing: drop near-ties (<25% upvote difference), require later-posted winner to cancel exposure time, and prune to remove a length bias (65% of raw winners were longer) (p. 4).
- Best zero-shot judge Claude-3.7-Sonnet: 73% agreement with human preference; trained Bradley-Terry and generative reward models: 78% (pp. 1, 6).
- Adding chain-of-thought to generative reward models *lowered* accuracy to 72%: reasoning added noise for narrative judgement (p. 6).
- Cites prior work: LLM judges favour longer text and stylistic choices over substance (p. 1).
- Online human study confirmed trained models align with humans on new LLM stories (p. 1).
- Limit: Reddit upvotes as a proxy for preference (p. 9).
