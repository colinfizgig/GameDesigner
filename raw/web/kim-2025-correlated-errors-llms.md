---
title: "Correlated Errors in Large Language Models"
author: Elliot Kim, Avi Garg, Kenny Peng, Nikhil Garg
year: 2025
venue: ICML 2025 (accepted, per arXiv comments); arXiv:2506.07962
url: https://arxiv.org/abs/2506.07962
accessed: 2026-10-26
license: CC BY 4.0 (arXiv listing)
kind: academic paper (empirical, large-scale model comparison)
---

# Pointer: Kim et al. (2025), correlated errors in LLMs

Pointer note only. Read the arXiv HTML version (sections 1-6). Locators are section
numbers. No source text copied here.

## Our notes

- Question: does variety in training data, architecture and provider give LLMs
  different errors? Data: HuggingFace Open LLM Leaderboard (349 models, 12,032 MMLU
  items), HELM (71 models, 14,042 items), and a resume-screening task (20 LLMs, 1,800
  resume-job pairs, 450 hand-labelled) (Sec. 3.1).
- Measure: when two models are both wrong on a multiple-choice item, how often they pick
  the *same* wrong answer; for resumes, the correlation of residuals from the human label
  (Sec. 3.1).
- Results: mean agreement-when-wrong 0.42 (HuggingFace, chance about 0.12) and 0.60
  (HELM, chance about 0.33); nearly every pair is above chance (Sec. 1, 3.2).
- Same developer, same base architecture and similar size predict higher error
  correlation; **more accurate models have more correlated errors**, even across
  providers and architectures (Sec. 3.2, Table 1). Features explain 34-62% of variance.
- LLM-as-judge (Sec. 4): a judge that scores others against its own answers inflates the
  accuracy of models less accurate than itself, most of all same-provider models, and
  under-rates more accurate ones.
- Hiring (Sec. 5): shared or similar screeners exclude the same applicants
  (algorithmic monoculture); applying to more firms helps less.
- Limits (Sec. 6): multiple choice and numeric scores only; open-ended generation not
  measured; all wrong answers treated alike.
- One quote kept: "each judge systematically inflates the accuracy of models that are
  less accurate than itself" (Sec. 4).
