---
title: "Huang, Martin & Callison-Burch (2025): WHAT-IF, branching narratives by meta-prompting"
type: source
status: draft
domains: [narrative, structure, choice, llm-authorship]
evidence: practitioner
tags: [branching-narrative, interactive-fiction, meta-prompting, story-structure, external-state]
sources: []
citation: "Huang, R., Martin, L. J., & Callison-Burch, C. (2025). WHAT-IF: Exploring branching narratives by meta-prompting large language models. Wordplay Workshop at EMNLP 2025. arXiv:2412.10582"
url: https://arxiv.org/abs/2412.10582
doi: 10.48550/arXiv.2412.10582
raw_artifact: raw/web/huang-2025-what-if.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Huang, Martin & Callison-Burch (2025): WHAT-IF

## Summary
WHAT-IF converts a linear story into a playable branching narrative. At each key decision the protagonist could take, an LLM invents a different sub-goal and writes the alternate storyline that follows. Two techniques hold it together: the model first writes its own story-specific guiding questions (meta-prompting), anchored on three-act plot points, and the whole branching tree lives in an external graph that later prompts read from. The authors report, qualitatively, that without the structural anchor, alternates either wander off or collapse into a long chain of small steps. Evidence is a system demonstration, not a measured study.

## Key claims
1. [P] Branch points come from alternative choices the protagonist could make, generated as new sub-goals that change later plot points (p. 1).
2. [P] Without structure, GPT-4's alternate storylines either deviate too far from the source or stall in detail (p. 4).
3. [P] Plain prompting hyper-focuses on the altered decision, turning the rest of the story into small steps of one plan (p. 6).
4. [P] Anchoring alternates on three major plot points (inciting incident, crisis, climax) keeps pacing and character development on track (p. 4).
5. [P] Holding the branching tree in an external graph supports both later prompting and the final IF structure (p. 1).
6. [P] Costs: roughly a minute per branch, so trees are pre-generated (p. 7).

## Methods and limits
Qualitative demonstration on known films; GPT-4 only; no player or judge study; branching tree (time-cave-like) rather than state-driven IF; adapts an existing story rather than designing from a pitch.

## What this gives the Game Author
- Plan the spine before the branches: name the turning points every route must answer to, then let routes reach them differently. This keeps long branching work from drifting or stalling.
- Generate branches from *what the protagonist wants* at a decision, not from arbitrary alternatives: a changed want gives the branch its own direction.
- Keep the structure written down outside the prose (a map of knots, states and turning points) and consult it while writing.

## Instrument implications
- Per-route checks: does each route reach a structural equivalent of each turning point? A route that never peaks is a stall.
- A "drift" probe: summarise each route and test it against the premise.

> [!studio] The external-graph idea matches the studio's live ledgers (D5). The "hyper-focus" failure (a whole route becomes the steps of one plan) is worth watching in d0 games' longest paths.

## Concepts
[[concepts/branching-structure]] · [[concepts/planning-before-prose]] · [[concepts/consistency-and-state-errors]] · [[concepts/pacing-and-intensity]] · [[lit/martin-lara-and-callison-burch-chris]]
