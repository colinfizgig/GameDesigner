---
title: Judge reliability (LLM-as-judge for creative and game work)
type: concept
status: draft
domains: [evaluation, llm-authorship, narrative]
feeds: [instruments]
evidence: empirical
tags: [llm-as-judge, pairwise, positivity-bias, length-bias, leniency-offset, self-preference, order-bias, correlated-errors, calibration, rubric, goodhart]
sources: ["[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/fein-2025-litbench]]", "[[sources/li-2026-meeplelm]]", "[[sources/huang-2026-narra-gym]]", "[[sources/jiang-2026-opengame]]", "[[sources/sun-2025-drama-llama]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/panickssery-2024-llm-self-preference]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Judge reliability

## Definition

How far a language model's verdicts on stories or games agree with expert or
player judgement, how stable they are, and which biases they carry. A judge
here is any model asked to assess work: a scalar rubric scorer, a pairwise
comparer, a per-requirement checker, or a gate that decides whether a
condition has been met.

Two things are easy to conflate. **Agreement** (does the judge rank as humans
do?) and **calibration** (do its absolute scores mean what they say?). A judge
can agree on rankings while being uniformly lenient, or score sensibly on
average while missing the cases that matter.

## Origin

LLM-as-judge became standard practice in 2023–2025 across NLP. The creative-
writing evidence comes from expert-built tests (TTCW,
[[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]]) and large
preference sets (LitBench, [[sources/fein-2025-litbench|Fein et al. 2025]]); the
game evidence from board-game critique ([[sources/li-2026-meeplelm|Li et al. 2026a]])
and interactive-narrative benchmarks ([[sources/huang-2026-narra-gym|Huang et al. 2026]]).

## Claims

### Agreement with humans

- [E] LLMs applying expert writers' craft tests to short stories did **not**
  correlate positively with the experts' verdicts
  ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]], p. 1).
- [E] The experts themselves agreed only moderately on individual tests (Fleiss
  κ 0.41) and strongly on aggregate scores (r 0.69) (same, p. 2). The human
  ceiling for any single craft item is itself low.
- [E] The best zero-shot judge agreed with human pairwise story preferences on
  73% of pairs; small reward models trained on human pairs reached 78%
  ([[sources/fein-2025-litbench|Fein et al. 2025]], pp. 1, 6).
- [E] Asking a generative reward model to reason step by step lowered its
  accuracy on narrative judgement to 72% (same, p. 6). Reasoning is not a free
  improvement for taste.
- [E] Judges and human rankings of interactive-story systems agreed on the best
  systems and diverged in the middle
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], p. 10).

### Biases

- [E] Raw human preference data favoured the longer story 65% of the time and had
  to be rebalanced; judges are known to favour length and style over substance
  ([[sources/fein-2025-litbench|Fein et al. 2025]], pp. 1, 4).
- [E] **Positivity bias.** On games with polarised reception, general-model
  judges collapsed to safe high scores and failed to reproduce the negative
  reactions ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 7).
- [E] **Leniency offset.** Disagreement among three judge models was mostly a
  constant offset (one lenient, one harsh) rather than disagreement about
  relative quality ([[sources/huang-2026-narra-gym|Huang et al. 2026]], p. 26).
- [E] Humans rewarded human-tempo pacing, prose that invites continuation, and
  emotional turns that feel earned, qualities the rubric anchors captured
  poorly (same, p. 10).
- [E] **Self-preference.** GPT-4, GPT-3.5 and Llama 2 each rated their own
  summaries above others' and ranked human summaries lowest. Recognising its own
  text appears to drive the preference, and telling GPT-4 a summary was its own
  moved its verdict whether or not it was
  ([[sources/panickssery-2024-llm-self-preference|Panickssery et al. 2024]], Sec. 2.4,
  3.5). Summaries only, and human quality was not controlled, so "bias" here means
  preference for its own work, not proven over-rating (Sec. 5.2).
- [E] **Order bias.** Swapping the two options flipped GPT-4's pairwise verdict
  about a quarter of the time, and smaller models' far more often (same, Sec. 2.5).
- [E] **Correlated errors.** Models that are wrong tend to choose the same wrong
  answer; models from the same provider or architecture, and more accurate models,
  overlap most. A judge scoring others against its own answers over-credits
  weaker models, above all those of its own provider
  ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]], Sec. 3.2, 4). Measured
  on knowledge questions and resume scores, not on creative work (Sec. 6).

### Judges as gates and checkers

- [E] OpenGame's intent-alignment score is a vision-language judge's
  per-requirement verdict against a list compiled from the prompt
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 7): it checks presence
  of what was asked for, not quality.
- [E] When an LLM decided whether natural-language storylet triggers had fired,
  authors experienced the firing as stochastic
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 4). A judge used as a gate
  needs its own repeatability check.
- [E] GameFlow's original validation was one expert review of two games
  ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], pp. 11, 19, 22):
  heuristic judging by humans has been validated no more strongly.

## Contradictions

> [!contradiction] LitBench's 73% versus TTCW's null
> LitBench finds usable agreement; TTCW finds none. The gap tracks the task:
> **coarse holistic preference** between two popular stories (LitBench) versus
> **naming specific craft qualities** in literary fiction (TTCW). Judges are
> better at "which is better" than at "does this have subtext". A game judge
> that scores named craft dimensions sits on TTCW's side of the line.

> [!contradiction] Constant offset versus collapsed tail
> NARRA-Gym finds judge differences are mostly a lenient/harsh offset, which
> rank aggregation removes (p. 26). MeepleLM finds general judges compress the
> negative tail of polarised games (p. 7), which no offset correction can
> restore, because the information is missing. Ranking fixes the first problem;
> only behavioural signals or human verdicts fix the second.

> [!contradiction] The leniency offset is the easy part
> NARRA-Gym's finding that judge disagreement is mostly an offset, which rank
> aggregation removes (p. 26), is what Kahneman et al. call **level noise**
> ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]], Part II,
> via summaries). Kim et al. show the other part: errors the judges **share**,
> which no pooling removes (Sec. 3.2). Aggregating judges cancels their
> disagreements, not their common mistakes. See [[concepts/independence-of-judges]].

> [!studio] What the studio's judge design already does, and what this adds
> Spec E4 runs judges **only at version boundaries**, with a per-choice rubric,
> a whole-game rubric, and a **blind pairwise comparison against `d0`** as the
> headline ([[studio/studio-mode-architecture]], E4). The literature supports
> the pairwise shape (LitBench) and the version-boundary restriction (TTCW,
> NARRA-Gym), and adds three requirements:
> - **Control length.** G1's d0 games range from 5.3K to 11.6K words
>   ([[studio/d0-baseline-findings]], §2); a pairwise judge would favour the
>   long ones on length alone. Report and balance length in every comparison.
> - **Prefer behaviour to scores.** Positivity bias is fresh support for the
>   house's quit point as the strongest signal: behaviour resists the polite
>   collapse.
> - **Expect the middle to be noisy.** Judges separate the best from the rest;
>   borderline version comparisons belong to E5 human sessions.
>
> The witness loop found the same on its own judges
> ([[studio/lessons-from-the-witness-loop]], §4): a local judge filed 4
> favourable verdicts and 1 failure on a transcript where Opus filed 1 and 5;
> a judge who knew the reference detected pastiche every time, and its *list of
> reasons* was the useful output; starved judges zero-filled cells silently.
> **No human scoring of judge-verdict samples exists yet** (§5).

> [!warning] Wall
> Judge criteria, rubric wording and anchors live in `instruments/` only. The
> pen and designer never see them ([[studio/integrity-rules-for-the-author]];
> CLAUDE.md §2). Craft that sits near these findings (earned turns, length that
> serves the moment) is written separately on [[concepts/over-resolution]] and
> [[concepts/over-explanation]].

## Related

[[concepts/llm-playtesters]] · [[concepts/persona-simulation]] ·
[[concepts/independence-of-judges]] · [[concepts/playtesting]] · [[concepts/player-experience-measurement]] ·
[[concepts/questionnaire-validity]] · [[concepts/proxy-scoring-and-gaming-the-system]] ·
[[frameworks/ttcw]] · [[frameworks/gameflow]] · [[frameworks/play-and-hep-heuristics]]

## Use

### Author side

None. This is an instrument-only concept; its wording stays out of
`handbook/`.

### Instrument side

- **Pairwise and blind** by default; avoid 1–10 scalar scores. Several judges,
  rank-aggregated (within-group ranks, Plackett-Luce) so leniency offsets wash
  out.
- **Length reported and balanced** in every comparison.
- Require the judge to **cite the knot or choice** it is assessing, so its
  reasons are checkable.
- Use judges for checkable properties and screening; treat named-craft verdicts
  as hypotheses until validated against Colin's verdicts on a calibration set.
- Do not assume a reasoning prompt improves a narrative judge; test it.
- For judges used as gates, measure firing repeatability on identical input.
- Prefer behavioural signals (quit points, stalls) wherever a score and a
  behaviour could answer the same question.
- No judging seat assesses work made by its own model where another model is
  available; strip authorship labels from what a judge sees.
- Show every pair in both orders, and count a verdict only if it survives the swap.
- Log the model behind each judge.
- Run a noise audit: the same judge twice on the same input, to measure its
  occasion noise.
- Keep enough of Colin's pairwise verdicts that a small trained preference model
  becomes possible later (LitBench's 78%).
