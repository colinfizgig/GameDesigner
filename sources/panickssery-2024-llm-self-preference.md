---
title: "Panickssery, Bowman & Feng (2024): LLM evaluators recognize and favor their own generations"
type: source
status: draft
domains: [evaluation, llm-authorship]
evidence: empirical
tags: [llm-as-judge, self-preference, self-recognition, ordering-bias, critic, director]
sources: []
citation: "Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. In Advances in Neural Information Processing Systems 37 (NeurIPS 2024). https://doi.org/10.52202/079017-2197"
doi: 10.52202/079017-2197
url: https://arxiv.org/abs/2404.13076
raw_artifact: raw/web/panickssery-2024-llm-self-preference.md
license: CC BY 4.0
created: 2026-10-26
updated: 2026-10-26
---

# Panickssery, Bowman & Feng (2024): self-recognition and self-preference

**Citation.** Panickssery, Bowman & Feng (2024), NeurIPS. Locators are sections of the
arXiv version.

## Summary

Three LLMs judging news summaries preferred their own summaries over other models' and
humans', and could tell their own text apart from others' above chance (GPT-4 at 73.5%
in pairs). Fine-tuning a model to recognise itself better made it favour itself more,
in a straight line, and controls suggest the recognition drives the favour. Swapping
the "who wrote this" labels moved the preference with the label. For the Game Author it
supports keeping the critic, and any seat that judges, off the model that wrote the work,
and keeping authorship labels out of what a judge sees.

## Key claims

1. **Self-recognition** out of the box: all three models beat chance at picking their own
   summary from a pair; GPT-4 reaches 73.5% (Sec. 1, 2.3). [E]
2. **Self-preference**: each evaluator rates its own summaries above others', and all rank
   human summaries lowest (Sec. 2.4). [E]
3. **Order bias is large**: swapping two options flips the verdict about 25% of the time for
   GPT-4 and far more for smaller models (Sec. 2.5). [E]
4. **Recognition drives preference**: fine-tuning on self-recognition raises
   self-preference linearly; unrelated fine-tuning tasks fall on the same line
   (Sec. 3.3–3.4). [E]
5. **Labels alone steer it**: told a summary was its own, GPT-4 favoured it whether or not
   it was (Sec. 3.5). [E]
6. Whether the preference is unwarranted is open: human quality was not controlled
   (Sec. 5.2). [S]

## Methods and limits

- Summarisation only, two datasets, few prompts; 2023-era models.
- No human quality ratings, so "bias" means preference for own work, not proven
  over-rating.
- Causal claim is "supported, not proven" by the authors' own account.

## What this gives the Game Author

- The critic and judging seats should run on a different model from the author seat
  where one is available; where not, the Director reads their approval of the author's
  work as the weakest kind of agreement.
- Strip authorship from what a judge sees: no "this is the lead designer's draft".
- Present options in both orders, or blind and shuffled, when a seat compares two takes.

## Feeds

- [[concepts/independence-of-judges]]
- [[concepts/judge-reliability]] (primary)
- Companion: [[sources/kim-2025-correlated-errors-llms]]
