---
title: GAVEL evaluation metrics
type: framework
status: draft
domains: [evaluation, mechanics, systems, llm-authorship]
feeds: [instruments]
evidence: empirical
tags: [gavel, ludii, fitness-cascade, playout-metrics, harmonic-mean, agency, quality-diversity]
sources: ["[[sources/todd-2024-gavel]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/nielsen-2015-rapp]]"]
created: 2026-10-08
updated: 2026-10-08
---

# GAVEL evaluation metrics

**What it is.** The automatic fitness used by GAVEL (Todd et al., 2024) to
score LLM-generated board games written in the Ludii game description language,
inside a quality-diversity search
([[sources/todd-2024-gavel|Todd et al. 2024]]; [[lit/togelius-julian]]). It
is the studio's source for its agency metric and its planned G7 playout
metrics.

## Parts

1. **A cascade in cost order** ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6):
   does it compile; is it playable; does it pass cheap random-play filters
   (balance, agency); only then, expensive MCTS playouts. Each failed rung gets
   its own graded penalty, so "doesn't compile" and "compiles but unplayable"
   are distinguished.
2. **Playout metrics** (same, pp. 5–6):
   - *balance* between sides; *decisiveness* (games reach a result);
     *completion* (games end);
   - *agency*: the share of turns on which the mover has more than one legal
     move; under half fails the filter;
   - *coverage*: the share of board sites play actually uses;
   - *strategic depth*: how much a stronger (MCTS) player beats a random one.
3. **Aggregation by harmonic mean** (same, p. 6), chosen because one badly
   failed axis drags the whole score down instead of hiding behind good
   averages. The studio's spec records it as a floored harmonic mean
   ([[studio/studio-mode-architecture]], E2).
4. **Novelty by archive cell**: MAP-Elites keeps a diverse archive keyed on
   Ludii's semantic game concepts, so novelty is behavioural, not textual
   (same, summary; pp. 7–8).

## What it is for

Automatic fitness for generated board games inside an evolutionary search,
cheap enough to run thousands of times. It descends from LUDI's self-play
aesthetic measures and playability filters
([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7) and
sits beside RAPP's skill-differentiation idea
([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 2), which strategic
depth echoes.

## Critiques

- [P] The authors say passing the metrics is far from enough to show a game is
  interesting; expert playtesters filtered the high-fitness outputs
  ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9).
- [E] Much of concept space stayed unexplored even after search (same, p. 8).
- [E] A frequent failure the metrics had to catch: rules or components play
  never uses (same, p. 9).
- [T] It needs a formal, executable game language; nothing equivalent exists
  for narrative quality (methods note on the source page).
- [E] Base rate for such measures: only 17 of LUDI's 57 aesthetic measures
  tracked human rankings ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6).
- [T] Skill-gap metrics assume skill should matter; a mood-driven game may want
  a small gap (our reading; see [[concepts/generate-and-test]]).

> [!studio] How the studio uses it ([[studio/studio-mode-architecture]], E1, E2)
> - **E1, built.** GAVEL's agency definition carried into ink: the share of
>   choice points with more than one option. G0's fixture scored 0.805
>   ([[studio/d0-baseline-findings]], §1).
> - **E2, not built.** The full set (balance, decisiveness, completion,
>   agency, coverage, strategic depth, floored harmonic mean) plus Browne's
>   drama and lead change and RAPP's skill gap, for optional G7 mechanical
>   games.
> - **Transfers to ink now:** the cascade order (already the studio's gate
>   order), the unused-component check (declared `VAR`s, items or knots never
>   read or reached on any walk), and harmonic-mean aggregation for any
>   whole-game score.

## Concepts

[[concepts/generate-and-test]] · [[concepts/compile-vs-correctness]] ·
[[concepts/expressive-range]] · [[concepts/agency]] ·
[[concepts/meaningful-choice]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/feedback-loops]]

## Use

### Author side

None as metrics. The design facts underneath are craft and live on their
concept pages: every rule and component should be used by play
([[concepts/compile-vs-correctness]]); a choice point with one real option is
not a choice ([[concepts/meaningful-choice]]).

### Instrument side

- Keep the gate cascade in cost order and penalise each rung separately.
- Aggregate whole-game scores by harmonic mean so one broken axis shows.
- Unused-component and coverage checks on ink.
- Calibrate any new playout metric against human or house verdicts before
  trusting it.
