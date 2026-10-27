---
title: Consistency and state errors in generated narrative
type: concept
status: draft
domains: [llm-authorship, narrative, structure, evaluation]
feeds: [handbook, instruments]
evidence: empirical
tags: [continuity, fact-ledger, commitments, cross-reference, explicit-state, adversarial-player]
sources: ["[[sources/ma-2026-ncp-bench]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/jiang-2026-opengame]]", "[[sources/huang-2025-what-if]]", "[[sources/sun-2025-drama-llama]]", "[[sources/weissenberger-2004-postal-2-review]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Consistency and state errors

## Definition

Contradictions between what the text says and what the story has
established or promised: a character speaking after their death, an item used
that was never taken, a door described as open on a route where it stayed
shut, a promised milestone that some routes can never reach. Two kinds differ
in where they arise:

- **Runtime** errors, when a model narrates live and loses track of the world
  as play goes on.
- **Authoring-time** errors, when fixed text is written assuming a state that
  some path to it never sets, or when one part of a build refers to another by
  the wrong name.

This page is the generated-work failure; the craft of keeping state is
[[concepts/state-tracking]].

## Origin

Long-horizon consistency became a named benchmark problem for LLM narrators in
2025–2026 ([[sources/ma-2026-ncp-bench|Ma et al. 2026]]); cross-file
inconsistency is the main failure reported for generated multi-file games
([[sources/jiang-2026-opengame|Jiang et al. 2026]]).

## Claims

- [E] Under an adversarial player, the best frontier narrator survived 20 turns
  in only 42% of runs; fact conflicts occurred in 40–68% of interactions across
  models; almost no run met every mandatory milestone within 100 turns
  ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], pp. 1, 3).
- [E] High linguistic quality does not guarantee that commitments are kept
  (same, p. 1).
- [T] The cause is implicit state: the world is reconstructed from the transcript
  each turn, so errors accumulate (same, p. 9).
- [T] Supplying the current environment state reduces hallucination in LLM-run
  narration ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 4).
- [E] Generated multi-file games fail mainly through cross-file inconsistency,
  broken scene wiring and logical incoherence
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], pp. 1–2).
- [P] Holding a branching tree in an external graph that later prompts read kept
  later generation consistent ([[sources/huang-2025-what-if|Huang et al. 2025]], p. 1).
- [E] Experienced authors using natural-language storylet triggers spent much of
  their attention keeping triggers consistent with one another
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 4).
- [P] Fixed, authored narration can contradict the player's record: in
  *Postal 2* a cutscene credited the protagonist with a killing the critic
  had avoided by fleeing ([[sources/weissenberger-2004-postal-2-review|Weissenberger 2004]], n.p.). One critic's report of the
  authoring-time kind in a shipped game, not a measurement.

## Contradictions

> [!contradiction] Runtime narrators versus compiled games
> Nearly all the measured evidence is from LLMs narrating live (NCP-Bench,
> NARRA-Gym). A compiled game has fixed text and declared state, which removes
> the runtime half of the problem. The authoring-time half remains and is less
> studied: no paper we found measures assumed-state errors in fixed branching
> text.

> [!studio] Where the studio stands ([[studio/studio-mode-architecture]]; [[studio/d0-baseline-findings]])
> - Ink's compiled form gives the studio a structural advantage over the
>   runtime systems in this literature: state is declared `VAR`s, text is
>   fixed, and a walker can visit every state.
> - The authoring-time kind has already appeared. A rescued Gemma game diverts
>   to a misnamed start knot and strands 11 knots (d0 §4): a cross-reference
>   error of OpenGame's kind. Qwen produced duplicate `VAR`s (§5).
> - The spec's defences are the D2 continuity gate (names, variables and facts
>   checked against the brief and banked units) and the D5 state ledger, which
>   flags *written-never-read* (a choice that silently does not matter) and
>   *read-never-written* (unreachable content).

## Related

[[concepts/state-tracking]] · [[concepts/planning-before-prose]] ·
[[concepts/compile-vs-correctness]] · [[concepts/branching-structure]] ·
[[concepts/gating-and-lock-and-key]] · [[concepts/drama-management]] ·
[[concepts/persona-simulation]]

## Use

### Author side

- Turn every fact that later text depends on (who is alive, what the player
  holds, which door is open, what the player has learned) into declared state,
  set it at the moment it happens, and have later text read it rather than
  assume it.
- Keep a written list of promises the story makes and, for each, where it pays
  off on every route.
- Refer to places and people by one name throughout; when renaming, rename
  everywhere at once.
- When a passage can be reached from several directions, read it once as if
  arriving by each.

### Instrument side

- Walker audit: flag text reached under variable values that contradict it
  (for example, a character addressed after their death flag is set).
- Per-promise route coverage: the share of routes that reach each promised
  milestone.
- Cross-reference check: every divert target exists and every name in the
  brief's cast list is used consistently.
- Adversarial house persona that tries to skip or break the story, as a cheap
  robustness probe.
