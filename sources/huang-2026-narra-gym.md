---
title: "Huang et al. (2026): NARRA-Gym, evaluating interactive narrative agents"
type: source
status: draft
domains: [narrative, evaluation, playtesting, llm-authorship]
evidence: empirical
tags: [interactive-narrative, llm-as-judge, persona-simulation, human-study, over-resolution]
sources: []
citation: "Huang, Y., Ma, Y., Ye, J., Wang, W., Ling, Z., Hu, X., Hao, Y., Chen, Z., Xu, Z., He, Y., Yuan, Z., Zhou, Y., Guo, K., Chen, C., Li, T. J.-J., Feuerriegel, S., & Zhang, X. (2026). NARRA-Gym for evaluating interactive narrative agents (arXiv:2605.08503). arXiv."
url: https://arxiv.org/abs/2605.08503
doi: 10.48550/arXiv.2605.08503
raw_artifact: raw/web/huang-2026-narra-gym.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Huang et al. (2026): NARRA-Gym

## Summary
NARRA-Gym is an executable benchmark for LLMs acting as live interactive-story partners: from a short emotional seed the model builds and runs a whole story episode with a simulated user, managing memory, pacing and personalisation. Nine frontier models were run against eight scripted user personas and scored by three judge models, then checked against a small blind human ranking study. Fluent stories often failed on robustness and on tracking what the user resists. The most transferable findings concern **evaluation**: judges agree with humans about the best systems but not the middle, judges differ mostly by a constant leniency offset, and humans reward qualities rubrics capture poorly.

## Key claims
1. [E] Models that write fluent stories can still fail on robustness, user experience, or personalisation that respects what the user resists (p. 1).
2. [E] LLM judges and human rankings agree on the top systems but diverge in the middle; borderline systems shouldn't be chosen by judge scores alone (p. 10).
3. [E] Humans rewarded human-tempo pacing, prose that invites continuation, and emotional turns that feel earned, which rubric anchors capture poorly (p. 10).
4. [E] Judge disagreement was mostly a constant calibration offset (lenient vs harsh judge) rather than disagreement about relative quality (p. 26).
5. [E] Audit of 65 narratives: weak episodes are grammatical and consistent but stop tracking the user's resistance; a recurring collapse is "over-solutioning", rushing to consolation or uplift, converting a feeling into a task before it is earned (pp. 10, 18).
6. [E] A high mean can hide collapse cases; reliability means no persona-specific collapse (p. 9).
7. [P] Stated limit: eight personas; a broader library from empirical user studies is needed (p. 19).

## Methods and limits
Therapeutic-adjacent, single-user live narration, not designed games with fixed text. Simulated users are LLMs; human study is small (12 people). Rubric scores are 1-5 from LLM judges.

## What this gives the Game Author
Earn the turn: let tension, grief or dread sit before the story offers relief, and do not tidy a feeling into a solvable task. Track what the player is resisting or avoiding and let that shape what comes next. These are craft points the weird genre needs (withholding, unresolved ambiguity).

## Instrument implications
- Use several judges and **rank-based** aggregation (within-group ranks, Plackett-Luce) rather than raw scores; offset differences then wash out.
- Treat judge scores as screening only; human sessions decide mid-range comparisons (supports spec E5).
- Report per-persona minimum as well as mean (collapse detection).
- A "premature resolution" check: does a beat resolve a tension in the same scene that raised it?

> [!studio] Spec Part I lists NARRA-Gym as "interactive-narrative agents judged with personas". Verified. Note it evaluates the model as runtime, not as author; the studio's house plays a fixed compiled game, which is a cleaner object to measure.

## Concepts
[[concepts/judge-reliability]] · [[concepts/persona-simulation]] · [[concepts/llm-playtesters]] · [[concepts/pacing-and-intensity]] · [[concepts/dread-and-withholding]] · [[concepts/over-resolution]]
