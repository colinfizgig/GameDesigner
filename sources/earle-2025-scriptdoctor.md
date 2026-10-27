---
title: "Earle et al. (2025): ScriptDoctor, PuzzleScript games via LLMs and tree search"
type: source
status: draft
domains: [mechanics, evaluation, process, llm-authorship, playtesting]
evidence: empirical
tags: [puzzlescript, compile-repair, solver-playtest, few-shot]
sources: []
citation: "Earle, S., Khalifa, A., Nasir, M. U., Jiang, Z., Todd, G., Banburski-Fahey, A., & Togelius, J. (2025). ScriptDoctor: Automatic generation of PuzzleScript games via large language models and tree search. IEEE Conference on Games (short paper). arXiv:2506.06524"
url: https://arxiv.org/abs/2506.06524
doi: 10.48550/arXiv.2506.06524
raw_artifact: raw/web/earle-2025-scriptdoctor.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Earle et al. (2025): ScriptDoctor

## Summary
ScriptDoctor has an LLM write complete PuzzleScript games and iterates on them with two kinds of feedback: the engine's compiler errors and a breadth-first-search player that tries to solve each level. Human-authored example games in the prompt, grammar-based repair and a brainstorming agent support it. The striking result is the gap between compiling and being playable: in the best GPT-4o setting most games compile, about half have at least one solvable level, and very few have every level solvable. It is the closest published analogue to the studio's ink pipeline (compile gate + exhaustive walker), in a different medium.

## Key claims
1. [E] The pipeline returns compiler errors and warnings to the LLM, then tests each level with BFS up to 1M nodes, returning solvability, search effort and solution length (p. 2).
2. [E] Without few-shot examples GPT-4o compiled 30% of games and produced no solvable level; with few-shot + CoT, 80% compiled, 55% had at least one solvable level, 5% had all levels solvable (Table I, p. 3).
3. [E] Including human-authored games as examples is the strongest lever on functionality (pp. 3-4).
4. [E] Returns from more example context flatten after about 30K tokens (pp. 3-4).
5. [E] Reasoning models outperformed non-reasoning models at producing compilable, playable games (p. 4).
6. [S] The authors propose wrapping the pipeline in a novelty-seeking evolutionary loop using its automatic quality metrics (p. 4).

## Methods and limits
Short paper, small samples (10-20 games per condition), solvability as the only playability measure, no human judgement of quality or fun. PuzzleScript's small fixed action space makes exhaustive solving tractable; ink's state space is larger (cf. G0's state-explosion notes).

## What this gives the Game Author
Write in the target language's grain: an Author that has seen working examples of the form writes far fewer broken constructs. Treat "it runs" as the start of design checking, not the end.

## Instrument implications
- Report compile rate, any-path-completable rate and all-content-reachable rate as three separate numbers; the gaps between them are the finding.
- Return walker results (dead ends, unreachable knots) to the Author as structured feedback, as ScriptDoctor returns solver results.
- Few-shot exemplars are a confound when comparing spec versions: hold them fixed (and note the exemplar wall: generated text never becomes an exemplar).

> [!studio] G1's compile-repair experiment is the same shape: all 18 local games compiled within five rounds, but 16 of 18 then failed the graph gate. ScriptDoctor's 80% compile vs 5% all-solvable is the published counterpart. The studio's next step (feeding warnings and walker failures back) is exactly ScriptDoctor's solver-feedback rung.

## Concepts
[[concepts/compile-vs-correctness]] · [[concepts/generate-and-test]] · [[concepts/llm-playtesters]] · [[lit/togelius-julian]]
