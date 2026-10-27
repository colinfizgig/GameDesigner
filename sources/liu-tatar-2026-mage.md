---
title: "Liu & Tatar (2026): MAGE, multi-axis evaluation beyond compile-pass rate"
type: source
status: draft
domains: [evaluation, llm-authorship, mechanics]
evidence: empirical
tags: [compile-vs-correctness, intermediate-representation, unity, benchmark]
sources: []
citation: "Liu, H. X., & Tatar, K. (2026). Mage: Multi-axis evaluation of LLM-generated executable game scenes beyond compile-pass rate (arXiv:2605.07342). arXiv."
url: https://arxiv.org/abs/2605.07342
doi: 10.48550/arXiv.2605.07342
raw_artifact: raw/web/liu-tatar-2026-mage.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Liu & Tatar (2026): MAGE

## Summary
MAGE asks open-weight LLMs to write Unity C# that builds a small playable scene for one of 26 hand-designed gameplay patterns, and scores each attempt on four axes: compiles, runs, has the right structure, and actually implements the mechanism. Writing straight from a natural-language description gave the best compile and runtime rates but scenes that implement almost none of the intended mechanism. Conditioning on a structured intermediate representation cut the runtime rate sharply but restored the mechanism. The paper's headline is that **compile rate is anti-correlated with functional correctness** here, so any single build-pass number misleads.

## Key claims
1. [E] Direct NL→C# reached the highest runtime pass rate (43% mean; up to 80% for the strongest model) but mechanism F1 ≈ 0.12, no better than a no-trace baseline (pp. 1-2).
2. [E] Conditioning on a behaviour-level structural IR lowered the runtime pass rate to 14% while raising mechanism F1 to 0.82-1.00 (p. 2).
3. [E] Behaviour-only and full-scene IR were statistically indistinguishable on every axis (McNemar p = 1.0): adding input detail had saturated (pp. 1-2).
4. [E] Unconditioned models emit small, locally consistent, behaviourally empty programs (empty initialisers, one-object scenes) that satisfy the compiler (p. 8).
5. [T] Compile pass rate measures conformance to language and API surface, not functional correctness; mechanism adherence must be a first-class metric (pp. 8-9).
6. [P] Runtime success did not test whether a player can reach the win condition (stated limitation, p. 9).

## Methods and limits
Small open models (7B-30B) only; one engine; hand-made patterns; mechanism F1 partly shaped by a scoring convention for empty win paths (p. 7), so the 0.12 floor is not a pure measurement. Preprint, not peer reviewed at time of reading.

## What this gives the Game Author
Decide the structure before writing the prose. An Author that first commits to an explicit structural plan (what states exist, what each choice changes, how each ending is reached) and then writes to it produces games that do what they promise; writing straight from a pitch produces games that merely run.

## Instrument implications
- Never report "compiles" or "gate pass" alone; pair it with a mechanism-adherence measure (for ink: does each promised mechanic or state variable actually gate something on some path?).
- Expect a trade: a structural-plan step may *lower* compile rate while raising design correctness. Pre-register that a compile-rate drop is not by itself a fold failure.
- Test whether more detailed briefs keep helping; MAGE saw saturation.

> [!studio] Spec Part A already cites MAGE for "build pass rate is anti-correlated with mechanism correctness". G1 fits: compile repair took local games from 0/9 to 9/9 compiling while gate pass stayed at 1/9. G1 also suggests a route MAGE supports: have the local model emit a **structured representation that code renders to ink** (G1's open question for G2).

## Concepts
[[concepts/compile-vs-correctness]] · [[concepts/generate-and-test]] · [[concepts/planning-before-prose]]
