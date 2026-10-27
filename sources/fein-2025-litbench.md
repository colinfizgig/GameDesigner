---
title: "Fein et al. (2025): LitBench, reliable evaluation of creative writing"
type: source
status: draft
domains: [evaluation, narrative, llm-authorship]
evidence: empirical
tags: [llm-as-judge, reward-models, pairwise-preference, length-bias]
sources: []
citation: "Fein, D., Russo, S., Xiang, V., Jolly, K., Rafailov, R., & Haber, N. (2025). LitBench: A benchmark and dataset for reliable evaluation of creative writing (arXiv:2507.00769). arXiv."
url: https://arxiv.org/abs/2507.00769
doi: 10.48550/arXiv.2507.00769
raw_artifact: raw/web/fein-2025-litbench.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Fein et al. (2025): LitBench

## Summary
LitBench measures how well LLM judges match human preferences on short stories, using thousands of paired stories from a writing-prompt community, carefully debiased for vote margin, exposure time and length. The best off-the-shelf judge agreed with humans on 73% of pairs; small reward models trained on the human pairs reached 78%; and asking a judge to reason step by step made it slightly *worse*. Judges are usable for coarse pairwise screening of prose, with a known ceiling and known biases (length, style over substance).

## Key claims
1. [E] The best zero-shot LLM judge (Claude-3.7-Sonnet) agreed with human pairwise preferences 73% of the time (pp. 1, 6).
2. [E] Bradley-Terry and generative reward models trained on human pairs reached 78%, beating all zero-shot judges (pp. 1, 6).
3. [E] Chain-of-thought lowered generative reward-model accuracy to 72% on narrative judgement (p. 6).
4. [E] Raw preference data was length-biased (65% of winners longer) and had to be balanced (p. 4).
5. [P] (cited) LLM judges are known to favour length and style over substance (p. 1).
6. [E] Trained judges' preferences held up in an online human study on new LLM-written stories (p. 1).

## Methods and limits
Short Reddit fiction; upvotes as preference; pairwise only; English. Not interactive or game text.

## What this gives the Game Author
Length is not quality: a longer scene or more text per knot is not better by default. Cut to what the moment needs.

## Instrument implications
- Use **pairwise** judging (spec E4's blind pairwise vs baseline is the right shape) and expect a ceiling around three in four agreement with humans at best.
- Control length in any pairwise comparison (report length difference; balance or penalise).
- Don't assume reasoning prompts improve a narrative judge; test it.
- A small trained preference model on Colin's own pairwise verdicts could beat zero-shot judges, if enough verdicts accumulate.

> [!studio] G1's d0 games vary from 5.3K to 11.6K words; a pairwise judge would favour the longer ones on length alone. Normalise or report length in every judge comparison.

## Concepts
[[concepts/judge-reliability]] · [[concepts/over-explanation]]
