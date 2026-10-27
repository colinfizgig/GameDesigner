---
title: "Chen et al. (2023): GameGPT, a multi-agent framework for game development"
type: source
status: draft
domains: [process, llm-authorship]
evidence: practitioner
tags: [multi-agent, agentic-pipeline, redundancy, unevaluated]
sources: []
citation: "Chen, D., Zhang, H., Wang, H., Huo, Y., Li, Y., & Wang, J. (2023). GameGPT: Multi-agent collaborative framework for game development (arXiv:2310.08067). arXiv."
url: https://arxiv.org/abs/2310.08067
doi: 10.48550/arXiv.2310.08067
raw_artifact: raw/web/chen-2023-gamegpt.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Chen et al. (2023): GameGPT

## Summary
GameGPT is an early multi-agent LLM pipeline for game development, in the MetaGPT/ChatDev mould: a manager agent plans, reviewer agents check plans and task lists, engineer agents write Lua scripts in short decoupled snippets, and a testing agent runs them and reports tracebacks. It names **redundancy** (unnecessary tasks and code) as a failure distinct from hallucination. It is frequently cited, but the paper describes a system and reports **no measured results**: no benchmark, no baseline, no player or designer study. Evidence is graded practitioner/design-proposal accordingly.

## Key claims
1. [P] LLM agents in game development produce redundant, uninformative tasks and code as well as hallucinations (pp. 1, 3).
2. [P] Pairing executor roles with reviewer roles, and LLMs with small expert models, is proposed to curb both (p. 3).
3. [P] Splitting long scripts into short snippets, with snippet-level examples in context, is proposed to reduce errors in long generations (p. 6).
4. [P] Generating several candidates per task and testing them in a virtual environment is proposed to filter failures (p. 6).
5. [P] A testing role reports execution tracebacks back into the loop (p. 7).

## Methods and limits
System description only; no evaluation section in the version read; in-house engine and data; no notion of design quality, play or players. Its value is as a named example of what agentic pipelines validate (execution, not design).

## What this gives the Game Author
Very little as craft. One transferable habit: say less. Redundant steps and filler content are a recognised failure of generated work; the Author should cut any element that does nothing for play.

## Instrument implications
- A redundancy measure for ink: knots, variables or passages that no path needs (unused or duplicate content), as GAVEL's "unused components".
- When the literature cites a pipeline as evidence, check whether it measured anything; this one did not.

> [!studio] Spec Part A: "Every GDD-generating agent we found (OpenGame, GameGPT, CrewAI pipelines …) checks structure or whether the output builds, never whether the design is good." Verified for GameGPT, and stronger: it does not report even build rates.

## Concepts
[[concepts/agentic-design-pipelines]] · [[concepts/compile-vs-correctness]] · [[concepts/generate-and-test]]
