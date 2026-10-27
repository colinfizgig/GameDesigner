---
title: Torrance Test of Creative Writing (TTCW)
type: framework
status: stub
domains: [evaluation, narrative, llm-authorship]
feeds: [instruments]
evidence: empirical
tags: [ttcw, creativity-test, expert-evaluation, short-fiction, judge-criteria, instrument-only]
sources: ["[[sources/chakrabarty-2024-art-or-artifice]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Torrance Test of Creative Writing (TTCW)

> [!warning] Instrument side only
> TTCW's categories are candidate **judge** criteria. They never enter
> `handbook/` or the Author's or pen's context (Goodhart wall, CLAUDE.md §2;
> studio Part G rule 3). Any use rewrites them in our own words, in
> `instruments/`.

**What it is.** A test of creativity in short fiction built by Chakrabarty et
al. (2024; [[lit/chakrabarty-et-al]]) from interviews with working writers, organised under the four
dimensions of the Torrance tests of creative thinking: **fluency,
flexibility, originality and elaboration**. It has **14 binary (yes/no)
tests** ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]],
pp. 1, 5–8). Single source: hence `stub`.

## Parts

- Four Torrance dimensions, each holding several yes/no tests (pp. 5–8).
- The tests concern craft qualities writers named, among them the balance of
  dramatised scene and summary, endings that feel earned, working on surface
  and subtext at once, and characters that avoid stereotype (pp. 6–8). Test
  wording is not reproduced here.
- Applied per story by expert raters; scores aggregate across tests.

## What it is for

Expert evaluation of creativity in short literary fiction, and a benchmark for
comparing LLM and professional stories.

## Findings that matter here

- [E] Professional stories passed 84.7% of tests on average; LLM stories 9–30%,
  3–10× fewer (p. 2).
- [E] Expert raters agreed only moderately per test (Fleiss κ 0.41) and strongly
  on aggregate scores (r 0.69) (p. 2).
- [E] LLMs used as TTCW raters did not correlate positively with the experts
  (p. 1). See [[concepts/judge-reliability]].

## Critiques

- Per-test human agreement is only moderate, so single-test verdicts are noisy
  even from experts.
- Models cannot apply it reliably, which limits it as an automatic judge.
- Built for short literary fiction prompted from New Yorker plots and tested on
  2023-era models; no interactive or game text.

> [!studio] Studio use
> Categories only, rewritten in our words, as candidate judge criteria for
> E4's whole-game rubric ([[studio/studio-mode-architecture]], E4), with two
> conditions from the source itself: aggregate across several criteria and
> raters before concluding anything, and validate any model judge against
> Colin's verdicts before trusting it on these qualities.

## Concepts

[[concepts/judge-reliability]] · [[concepts/over-explanation]] ·
[[concepts/over-resolution]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/character-and-companions]]

## Use

### Author side

None. The craft the writers described is written separately, in craft terms
and from the writers' testimony rather than the test items, on
[[concepts/over-explanation]] and [[concepts/over-resolution]].

### Instrument side

- Use dimension and category names only, reworded, as a judge's coding frame.
- Aggregate; never act on a single test's verdict.
- Calibrate against human (Colin's) verdicts on a fixed set before use.
