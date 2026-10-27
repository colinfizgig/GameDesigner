---
title: "LLM Evaluators Recognize and Favor Their Own Generations"
author: Arjun Panickssery, Samuel R. Bowman, Shi Feng
year: 2024
venue: Advances in Neural Information Processing Systems 37 (NeurIPS 2024, oral); arXiv:2404.13076
doi: 10.52202/079017-2197
url: https://arxiv.org/abs/2404.13076
accessed: 2026-10-26
license: CC BY 4.0 (arXiv listing)
kind: academic paper (empirical)
---

# Pointer: Panickssery, Bowman & Feng (2024), self-recognition and self-preference

Pointer note only. Read the arXiv HTML version. Locators are section numbers. No source
text copied here.

## Our notes

- Task: news summarisation (XSUM, CNN/DailyMail; 1,000 articles each). Evaluators:
  Llama-2-7b-chat, GPT-3.5, GPT-4 (Sec. 2.1).
- Two set-ups: pairwise (own summary vs another's; pick the better, or pick your own;
  order swapped and averaged) and individual (one text; yes/no "did you write this", or a
  1-5 score) (Sec. 2.2).
- Out of the box, all three recognise their own summaries above chance in pairs; GPT-4
  reaches 73.5% (Sec. 1). Recognition is much weaker one text at a time (Sec. 2.3).
- All three prefer their own summaries, and rank human-written ones lowest (Sec. 2.4).
- Ordering bias is large: swapping the two options flips the answer about 25% (GPT-4),
  58% (GPT-3.5) and 89% (Llama) of the time (Sec. 2.5).
- Fine-tuning on self-recognition raises self-preference along a straight line; controls
  (unrelated fine-tuning tasks, swapped source labels) support a causal link from
  recognising your own text to favouring it (Sec. 3.3-3.5). With labels swapped, GPT-4
  favoured whichever summary was *labelled* its own (Sec. 3.5).
- Limits (Sec. 5.2): ground-truth quality was not controlled, so the preference is not
  shown to be unwarranted; two datasets, few prompts; causality "supported, not proven".
- One quote kept: "LLMs prefer their own generations because they recognize themselves"
  is the stated hypothesis they find initial evidence for (Sec. 5.3).
