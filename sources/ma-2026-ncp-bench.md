---
title: "Ma et al. (2026): NCP-Bench, long-horizon consistency in interactive narratives"
type: source
status: draft
domains: [narrative, evaluation, structure, llm-authorship]
evidence: empirical
tags: [consistency, state-tracking, interactive-narrative, benchmark, adversarial-player]
sources: []
citation: "Ma, Y., Yan, J., Shi, B., Kam, K. H., Wang, R., Liu, X., Chen, Y., Zhang, Y., & Wong, D. F. (2026). Can LLM agents stick to the script? A benchmark for long-horizon consistency in interactive narratives. ICML 2026. arXiv:2608.08160"
url: https://arxiv.org/abs/2608.08160
doi: 10.48550/arXiv.2608.08160
raw_artifact: raw/web/ma-2026-ncp-bench.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Ma et al. (2026): NCP-Bench

## Summary
NCP-Bench tests whether an LLM acting as narrator can keep a story's commitments (established facts, mandatory milestones, world rules) while an adversarial player tries to break them. Each of 100 environments, derived from film synopses, carries an explicit fact ledger and commitment list, and an auditor checks every narrator turn. Fluent frontier models fail fast: the best survives 20 turns in only 42% of runs, fact conflicts occur in 40-68% of interactions, and almost no run reaches every milestone within 100 turns. The authors trace this to implicit state: models re-infer the world from the transcript each turn and drift.

## Key claims
1. [E] High linguistic quality does not guarantee that narrative commitments are kept (p. 1).
2. [E] The best model (GPT-5.2) survived only 42% of runs after 20 turns, with survival falling as interaction deepens (pp. 1, 3).
3. [E] Fact conflicts are the most common failure, 40-68% of interactions across models (p. 3).
4. [E] Only isolated runs met all mandatory milestones within 100 turns (pp. 1, 3).
5. [T] Failure stems from the lack of explicit state tracking: world state is reconstructed from history each turn and errors accumulate (p. 9).
6. [P] Stated limits: LLM auditor may misjudge ambiguous text; provider nondeterminism limits exact replication (p. 9).

## Methods and limits
LLM-as-runtime narrator under adversarial play, not an authored game. Movie-derived specs; LLM auditor. Strong for the general lesson (implicit state drifts), indirect for compiled IF.

## What this gives the Game Author
Keep the world's facts explicit. Every fact that later text depends on (who is dead, what the player holds, which door is open) should exist as declared state, and later text should read that state rather than assume it. Promises made early (milestones) need a tracked path to their payoff on every route.

## Instrument implications
- A ledger audit for ink: for each declared fact or promise, check every walked path for text that contradicts the variable's value at that point (e.g., a character addressed after their death flag is set).
- Commitment coverage: share of routes that reach each promised milestone (G1's "getting home is a rare ending" is this measure).
- Adversarial persona: a house player who tries to skip or break the story is a cheap robustness probe.

> [!studio] Ink's compiled form protects the studio from the runtime half of this problem: state is explicit VARs and the text is fixed. The residual risk is *authoring-time* inconsistency (prose that assumes a state the path didn't set), which the walker can surface by flagging text reached under contradictory variable values.

## Concepts
[[concepts/consistency-and-state-errors]] · [[concepts/planning-before-prose]] · [[concepts/persona-simulation]] · [[concepts/drama-management]]
