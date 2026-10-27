---
title: "Kim et al. (2025): Correlated errors in large language models"
type: source
status: draft
domains: [evaluation, llm-authorship]
evidence: empirical
tags: [llm-as-judge, correlated-errors, monoculture, homogenisation, judge-bias, panels, director]
sources: []
citation: "Kim, E., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. In Proceedings of the 42nd International Conference on Machine Learning (ICML 2025). https://arxiv.org/abs/2506.07962"
url: https://arxiv.org/abs/2506.07962
raw_artifact: raw/web/kim-2025-correlated-errors-llms.md
license: CC BY 4.0
created: 2026-10-26
updated: 2026-10-26
---

# Kim et al. (2025): Correlated errors in large language models

**Citation.** Kim, Garg, Peng & Garg (2025), ICML. Locators are sections of the arXiv
version.

## Summary

Across more than 350 models on two leaderboards and a resume-screening task, LLMs that
are wrong tend to be wrong **the same way**: on HELM, two models that both miss a
question pick the same wrong answer about 60% of the time, against a chance rate near
one third. Shared provider, shared architecture and similar size raise the overlap, and
the most accurate models are the most correlated even across companies. When one model
judges others against its own answers, it over-credits weaker models, especially from
its own family. For the Game Author this is the direct evidence that several seats run
on one model, or on similar strong models, share their mistakes, so their agreement
counts for less than it looks.

## Key claims

1. **Errors are correlated well above chance** for nearly every model pair (mean
   agreement-when-wrong 0.42 vs chance about 0.12 on HuggingFace; 0.60 vs about 0.33 on
   HELM) (Sec. 1, 3.2). [E]
2. **Same family, more overlap.** Same developer and same base architecture predict
   higher error agreement (Sec. 3.2, Table 1). [E]
3. **Better models converge.** More accurate models have more correlated errors, even
   across providers and architectures (Sec. 3.2). [E]
4. **Some pairs are near-copies**: two unrelated-looking models agreed on 99.9% of their
   shared misses (Sec. 3.2). [E]
5. **Judges inflate those weaker than themselves**, most of all same-provider models,
   and under-rate those stronger (Sec. 4). [E]
6. **Monoculture**: when many screeners share or resemble one model, the same people are
   excluded everywhere, and spreading applications helps less (Sec. 5). [E]
7. Leaderboards and audits should report correlation between models, not only accuracy
   (Sec. 6). [S]

## Methods and limits

- Multiple-choice knowledge items and numeric resume scores; open-ended generation, prose
  and design judgement were not measured (Sec. 6).
- All wrong answers treated alike; no use of model probabilities (Sec. 6).
- The judge experiment scores answers against the judge's own key: it shows a
  mechanism (judging by one's own beliefs), not a measured bias on creative work.

## What this gives the Game Author

- Several seats on one model are closer to one judge read several times than to a
  panel: their shared errors do not cancel.
- Swapping the model under a seat buys some independence, but less than hoped among
  strong models.
- A seat should not grade work in its own family's voice without that fact being on the
  record; a seat judging by its own idea of the answer will favour work like its own.

## Feeds

- [[concepts/independence-of-judges]] (primary)
- [[concepts/judge-reliability]], [[concepts/homogenisation-and-house-style]], [[concepts/llm-playtesters]]
- Companion: [[sources/panickssery-2024-llm-self-preference]]; human analogue: [[sources/lorenz-2011-social-influence-wisdom-of-crowds]]
