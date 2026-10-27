---
title: Calibrate the judges and the house against Colin's sessions
type: instrument-candidate
status: proposed
grounding: ["[[concepts/judge-reliability]]", "[[concepts/llm-playtesters]]", "[[concepts/questionnaire-validity]]", "[[sources/fein-2025-litbench]]", "[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/huang-2026-narra-gym]]", "[[sources/li-2026-meeplelm]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[frameworks/ttcw]]"]
addresses: "E4 judges and the E3 house will enter the F6 stop rule with no evidence that they agree with a human; the witness loop's report lists human scoring of judge samples as its cheapest missing move; E5 is specced but has no protocol that turns Colin's sessions into calibration data"
instrument_page: "[[instruments/judges]]"
milestone: set up at G3; first calibration before G4's headline
created: 2026-10-08
updated: 2026-10-08
---

# Calibrate the judges and the house against Colin's sessions

## The gap

The stop rule (F6) asks a fold to beat the noise floor on false-choice rate,
house quit depth, per-choice rubric or pairwise against baseline. Two of the
four are LLM instruments with **no human calibration**. The evidence says
holistic pairwise judging is usable (73% agreement in LitBench), named-craft
judging is not (TTCW's null), and LLM players are validated only for relative
difficulty in strategy games. The witness loop found one human session catching
five failures that nine battery runs missed, and lists human scoring of judge
verdicts as the cheapest next move it never made
([[studio/lessons-from-the-witness-loop]] §5).

## The proposal

**A. A fixed calibration set (built once per instrument version).**

- **Pairwise set:** 20 pairs at unit or path grain, drawn from d0 and early
  pipeline games across at least three pitches, **length-balanced within each
  pair** (or length recorded and banded). Include 4 pairs where the two sides
  are the same text with trivial changes, as a no-difference control.
- **Per-choice set:** 30 authored choices with their path context, spanning the
  four walker classes ([[outputs/instrument-candidates/ic005-acknowledgement-vs-branching-probe]]).
- **Ambiguity set** (weird pitches): 30–40 units labelled held, resolved or
  never held ([[outputs/instrument-candidates/ic006-ambiguity-and-over-resolution-leak-checks]]).
- All items are generated text kept in `data/studio/` under the exemplar wall;
  Colin reads them blind to source, version and judge verdict.

**B. Colin's reference verdicts.** Pairwise preference (or no preference) with
one line of reason citing the knot; per-heading yes/no on the per-choice set;
labels on the ambiguity set. **A test-retest subset** (a quarter of the
items, re-judged at least a week later, order shuffled) gives his own noise
floor: no instrument can be held to more agreement than he has with himself.

**C. Agreement, reported per heading and per instrument.**

- Pairwise: share of pairs where the judge (after the order swap) agrees with
  Colin; the no-difference controls give the judge's false-preference rate.
- Per-choice and ambiguity headings: agreement and Cohen's κ per heading, with
  the human test-retest κ beside it.
- **Leniency check:** the judge's rate of favourable verdicts against
  Colin's; a constant offset is fixable by ranking (NARRA-Gym), a missing
  negative tail is not (MeepleLM).
- **Reasoning ablation:** run each judge with and without a reasoning prompt;
  keep the better, since LitBench found reasoning lowered narrative accuracy.

**D. The house against E5.** For each version Colin plays cold: where he
stopped, or felt like stopping, and why; his ordering of versions; his
counterfactual answers on significant choices. Calibration is **rank
agreement** (does the house order versions and beats as he does?) and **quit
location agreement** (is his stopping point at or near a house hazard spike?).
Absolute agreement is not expected and not required.

**E. Decision rule, fixed before the first calibration.** A heading or an
instrument enters the F6 stop rule as a **criterion** only if its agreement
with Colin is clearly above chance and within reach of his test-retest
agreement; otherwise it is reported as a direction. Write the numbers down
before looking.

**F. Keep everything.** Every pairwise verdict Colin gives is stored with its
pair; enough of them eventually support a small trained preference model
(LitBench's reward models reached 78% against the best zero-shot judge's 73%).

## Grounding

- [E] The best zero-shot judge agreed with human pairwise story preferences on
  73% of pairs; small trained reward models reached 78%; step-by-step reasoning
  lowered a generative judge to 72%; raw human data favoured the longer story
  65% of the time ([[sources/fein-2025-litbench|Fein et al. 2025]], pp. 1, 4, 6).
- [E] LLMs applying expert craft tests did not correlate positively with
  experts; experts agreed only moderately per test (κ 0.41) and strongly in
  aggregate (r 0.69) ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]],
  pp. 1–2).
- [E] Judges and humans agreed on the best systems and diverged in the middle;
  judge disagreement was mostly a constant offset
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 26).
- [E] General judges collapsed to safe high scores on polarised games
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 7).
- [P] Use LLM testers for relative difficulty and calibrate with a small amount
  of human data ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]],
  p. 11).
- [E] Only 17 of 57 plausible self-play measures tracked human rankings
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6): the
  base rate for an uncalibrated metric.

## Cost

Colin's time is the cost: roughly 2–3 hours to judge the three sets once, and
an hour for the retest subset. Judge spend: the calibration sets through each
judge configuration (two prompts × one or two models), on the order of a few
dollars at Opus rates. House calibration adds nothing beyond E5 sessions that
are already planned, plus a structured note per session.

## Noise risk

- **N = 1 human.** Colin's taste is the reference, which is the point (the
  Author makes games for his projects), but it is not "players". State that
  scope on every calibrated number.
- **Small sets.** 20 pairs give wide intervals (at 75% agreement, roughly
  ±19 points at 95%). Report the interval; enlarge the set before any
  borderline decision.
- **Contamination.** Colin must not read judge verdicts, house reports or
  reasons before judging; any item he has discussed with the Author is
  replaced.
- **Instrument drift.** A calibration holds only for that judge version,
  prompt and model; any change means re-calibrating.

## What result would be informative

- **Pairwise at or above ~70% agreement with Colin, with few false
  preferences on the controls:** the headline instrument is usable for G4.
- **Per-choice headings split:** expect the checkable ones (consequence
  perceivable; signalled consequence delivered; someone at stake) to agree and
  the named-craft ones to fall toward chance, as TTCW predicts. Which headings
  survive is the most useful single output: it trims the rubric to what works.
- **House rank agreement with E5 on quit location but not on felt intensity**
  would license trusting the house on quits and nothing else, which is what
  the literature predicts.
- **Agreement near Colin's own test-retest ceiling** on any instrument would
  mean it is as good as a second reading by him, and the bottleneck becomes his
  time, not the instrument.
