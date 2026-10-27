---
title: "Chakrabarty et al. (2024): Art or artifice? LLMs and the false promise of creativity"
type: source
status: draft
domains: [narrative, evaluation, aesthetics, llm-authorship]
evidence: empirical
tags: [creative-writing, expert-evaluation, llm-as-judge, subtext, ttcw]
sources: []
citation: "Chakrabarty, T., Laban, P., Agarwal, D., Muresan, S., & Wu, C.-S. (2024). Art or artifice? Large language models and the false promise of creativity. In Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI '24). ACM. arXiv:2309.14556"
url: https://arxiv.org/abs/2309.14556
doi: 10.48550/arXiv.2309.14556
raw_artifact: raw/web/chakrabarty-2024-art-or-artifice.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Chakrabarty et al. (2024): Art or artifice?

## Summary
The authors built a creativity test for short fiction (TTCW, 14 yes/no tests under the four Torrance dimensions) from interviews with working writers, then had ten expert writers apply it to professional and LLM-written stories. Professional stories passed most tests; LLM stories passed a small fraction, with the widest gaps on the craft dimensions writers care about (subtext, earned endings, scene versus exposition, complex characters). When LLMs were asked to apply the same tests, their judgements did not correlate positively with the experts'. Two lessons: model prose falls short in specific, nameable ways, and **a model cannot be trusted to grade those ways**.

## Key claims
1. [E] Professional stories passed 84.7% of TTCW tests on average; LLM stories passed 9-30% depending on model, 3-10× fewer (p. 2).
2. [E] Expert writers agree moderately on individual tests (Fleiss κ 0.41) and strongly on aggregate scores (r 0.69) (p. 2).
3. [E] LLMs used as TTCW assessors did not correlate positively with expert assessments (p. 1).
4. [P] Writers' criteria include a balance of dramatised scene and summary, endings that feel earned, operating on surface and subtext, and characters that avoid stereotype (pp. 6-8).
5. [P] Writers' named failures include unearned or abrupt resolutions, moralising conclusions and forced theme statements (p. 13).

## Methods and limits
48 stories, 10 experts; 2023-era models (GPT-3.5, GPT-4, Claude 1.3); short literary fiction prompted from New Yorker plots, not interactive. A small, high-quality expert study; the absolute gap may have narrowed since, but the judge result is the durable one.

## What this gives the Game Author
Dramatise, then trust the scene: show the moment and leave its meaning partly unsaid. End scenes and routes on what the player has earned, not on a stated lesson. Give characters a contradiction or want that cuts against type.

## Instrument implications
- LLM judges are not valid for subtle craft qualities without validation against human experts; use them for checkable properties and screening only.
- Expert agreement is itself only moderate per item: aggregate across several criteria and raters before drawing conclusions.
- Craft probes worth testing on a calibration set (with Colin's verdicts): scene/summary ratio, presence of stated morals or theme statements, endings that resolve tension raised in the same beat.

> [!studio] Supports the spec's E4 caution (judges only at version boundaries, blind pairwise vs baseline) and the E5 rule that human sessions find what batteries miss.

## Concepts
[[concepts/judge-reliability]] · [[concepts/over-explanation]] · [[concepts/homogenisation-and-house-style]] · [[concepts/over-resolution]] · [[concepts/character-and-companions]]
