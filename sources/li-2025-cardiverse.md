---
title: "Li et al. (2025): Cardiverse, LLMs for novel card game prototyping"
type: source
status: draft
domains: [mechanics, systems, evaluation, llm-authorship]
evidence: empirical
tags: [card-games, novelty, mechanics-graph, gameplay-records, homogenisation]
sources: []
citation: "Li, D., Zhang, S., Sohn, S. S., Hu, K., Usman, M., & Kapadia, M. (2025). Cardiverse: Harnessing LLMs for novel card game prototyping. Proceedings of EMNLP 2025. arXiv:2502.07128"
url: https://arxiv.org/abs/2502.07128
doi: 10.48550/arXiv.2502.07128
raw_artifact: raw/web/li-2025-cardiverse.md
license: CC BY-NC-ND 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Li et al. (2025): Cardiverse

## Summary
Cardiverse prototypes card games end to end. It builds a graph of game mechanics from a database, clusters related mechanics, and creates variants by swapping one mechanic for a sibling, aiming for "intentional novelty": neither a copy of a known game nor a repeat of the model's own previous outputs. Generated code is checked by simulating play and having an LLM compare the play log with the written rules. Opponent AI comes from LLM-written heuristics tuned by self-play. Its novelty measurements give direct evidence that **plain repeated sampling self-repeats**, and that asking a model to "be more creative" does little.

## Key claims
1. [T] Novelty must be intentional: outputs should differ from the database *and* from each other; LLMs left alone tend to self-repeat (p. 1).
2. [E] With a fixed prompt sampled repeatedly, generated variants were the most similar to one another of all methods tested (Table 1, p. 8).
3. [E] Meta-prompts asking for more creativity (PromptBreeder) did not significantly move variants away from the database compared with the fixed prompt (p. 8).
4. [E] Mechanic-swapping via the graph index lowered similarity to the database for the most derivative variants and reduced within-set repetition (p. 8).
5. [E] A user study rated graph-index variants more strategically engaging than prior methods' (p. 8; details in appendix A.3).
6. [E] Simulated play logs, judged against the description, catch code-description mismatches; mean executability exceeded 90% with validation (pp. 8-9).
7. [P] Weaker models struggle to make code match descriptions, though other pipeline steps were less sensitive to model choice (p. 11).
8. [S] The authors suggest the same graph method could vary story beats in branching narrative (p. 11).

## Methods and limits
Card games only; small single-mechanic variations by design; novelty by text-embedding similarity, which measures wording as much as play; consistency judged by an LLM. Licence NC-ND: concepts only.

## What this gives the Game Author
Novelty is a decision, not a temperature. To make something unlike its usual output, the Author should change a named structural element on purpose (one mechanic, one structure pattern) rather than ask itself to be more original.

## Instrument implications
- Measure **within-version similarity**: many samples from one spec on one pitch, and across pitches. High within-set similarity is a house-style signal.
- Play-record consistency transfers to ink: walk the game, dump the transcript of a path, and have a judge check it against the design brief (does play enact what the brief promises?).

> [!studio] G1's "every game a hub, whatever the pitch" is the narrative analogue of Cardiverse's Vanilla self-similarity. Their finding that "be more creative" prompting doesn't help warns against a fold that simply tells the Author to vary its structures; a structural choice step (pick a pattern from a named set, justify it from the pitch) is the better-grounded move.

## Concepts
[[concepts/homogenisation-and-house-style]] · [[concepts/expressive-range]] · [[concepts/generate-and-test]] · [[concepts/compile-vs-correctness]]
