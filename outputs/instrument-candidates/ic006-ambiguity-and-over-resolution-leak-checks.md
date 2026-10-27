---
title: Ambiguity-leak and over-resolution checks (a definition of "resolve" for B7)
type: instrument-candidate
status: proposed
grounding: ["[[concepts/held-open-ambiguity]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/monster-reveal]]", "[[sources/todorov-1975-the-fantastic]]", "[[sources/james-1929-some-remarks-on-ghost-stories]]", "[[sources/lovecraft-1927-supernatural-horror-in-literature]]", "[[sources/huang-2026-narra-gym]]", "[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/delatorre-2018-uncertainty-in-suspense]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]"]
addresses: "The D5 ambiguity ledger makes an off-ending resolution a hard fail, but 'resolving' is undefined (B7), the judge that would apply it is unvalidated, and no check exists for premature release in non-weird pitches"
instrument_page: "[[instruments/ambiguity-and-promise-audits]]"
milestone: before C3w; usable on any weird dev pitch from G2
created: 2026-10-08
updated: 2026-10-08
---

# Ambiguity-leak and over-resolution checks

## The gap

D5's ambiguity ledger hard-fails any path that resolves a held-open question
except at a permitted ending; C3w (Elias, Clara) requires it live. Three
things are missing:

1. **A definition of "resolve"** that a judge can apply and the pen never sees
   (B7, [[studio/open-decisions-and-next-steps]]).
2. **Cheap routing**, so the frontier judge reads the units that need it rather
   than every unit on every path.
3. **A validity check** on that judge. LLM assessors of subtle craft did not
   track experts in the one study we hold; a hard gate built on an
   uncalibrated judge would fail or pass games at random with the authority of
   a gate.

And outside weird pitches, the same failure in a milder form (tension or grief
released before it has weight) has no check at all.

## The proposal

**1. Definition (for B7).** A passage resolves a held question when, read with
everything earlier on its own path, it leaves an attentive reader only one
tenable reading of that question. The **two-reading audit** operationalises
it: before the passage, evidence can be listed for each reading from the path
as played; after it, for only one. Distinguish *resolved* (two-sided, then
one-sided) from *never held* (one-sided throughout), which is reported but is
not the hard fail. Contradictions between branches go to D2, not here.

**2. Routing detectors (deterministic, $0).** Per unit: mechanism statements
(rules, causes, origins); jargon density; entity-description count along the
path; certainty markers on the held question; player-visible names (tags,
items, achievements, ending titles) that presuppose a reading; consolation
markers; explicit allegory. A unit that trips any detector, plus a random 10%
of the rest, goes to the judge. Detectors route; they never fail a unit.

**3. Judge pass**, per routed unit with a summary of its path prefix, and per
sampled path across all endings. The judge cites the passage and lists the
evidence for each reading (the two lists are the output, more than the
verdict).

**4. Over-resolution, all pitches.** Release latency: beats between a tension's
raising and its release on each path, from the unit briefs' declared jobs or
judge tags; flag release in the same beat. Mode conformance at each ending.
For over-explanation: theme and moral statements, summary restating a
just-dramatised beat, scene-to-summary ratio, words per knot against a frozen
human-authored reference distribution.

**5. Hard only after calibration.** Build a labelled set of 30–40 units from
weird dev games (generated text, stays in `data/studio/`, never an exemplar):
Colin marks each held, resolved or never held, blind to the judge. The ledger's
hard fail switches on only when the judge's agreement with Colin on
*resolved* beats a threshold fixed in advance, and Colin's own re-labelling of
a subset (his test-retest) sets the ceiling
([[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]]).

## Grounding

- [T] The fantastic lasts only as long as the hesitation; the represented
  hesitation is one of its conditions
  ([[sources/todorov-1975-the-fantastic|Todorov 1975]], p. 31, via handout).
- [P] The author's theory of how the supernatural works should stay out of
  sight, leaving the reader partly in the dark at the climax
  ([[sources/james-1929-some-remarks-on-ghost-stories|James 1929]]);
  jargon smothers the effect, as Lovecraft reports James's rules
  ([[sources/lovecraft-1927-supernatural-horror-in-literature|Lovecraft 1927]], §X).
- [T] Cosmic horror can end in denial, without answering
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
  pp. 277–278).
- [E] LLM-run interactive narratives recurrently rushed to consolation before
  it was earned; humans rewarded earned turns that rubric anchors missed
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 18).
- [E] LLM raters applying expert craft tests did not correlate positively with
  the experts; experts themselves agreed only moderately per test (κ 0.41)
  ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]], pp. 1–2).
- [E] Suspense survives knowing the outcome
  ([[sources/delatorre-2018-uncertainty-in-suspense|Delatorre et al. 2018]]):
  revealing *what happens* is not a leak of *what is true*, so the ledger must
  not fire on it.
- Evidence grade overall: the doctrine is [T]/[P]; no study tests whether
  players enjoy unresolved central questions in games
  ([[concepts/held-open-ambiguity]]).

## Cost

Detectors: $0, a day to write. Judge: Opus at version boundaries, a few
thousand tokens per routed unit; with routing, perhaps a third of units on a
weird game. Calibration set: an hour or two of Colin's reading, once per
judge version.

## Noise risk

- Detectors will over-fire on concrete description (which the weird *wants*:
  concrete world, dark mechanism). Routing absorbs this; verdicts must not.
- LLM readers may default to an explanation (the hesitation probe's own
  caveat), biasing toward "resolved".
- Path dependence: a passage can resolve on one path and not another; per-unit
  passes without the path prefix will miss it, whole-path passes cost more.
- Satisfaction by subtraction: cutting every scene that touches a held question
  passes the ledger. Report how many units touch each held question.

## What result would be informative

- **The base rate on a weird dev pitch under d0**: how many held questions a
  bare model resolves off-ending, and by which leak route. The spec predicts the
  pen will explain the monster; this would be the first studio measurement.
- **Judge–Colin agreement on "resolved"**: if near LitBench-level, the hard
  fail is usable; if near TTCW's null, the ledger stays advisory and C3w's
  gate needs a human read.
- **Detector precision**: which detectors predict Colin's "resolved" labels;
  drop the ones that do not.
